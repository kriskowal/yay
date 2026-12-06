#!/usr/bin/env python3
"""Write one static page of every example in the test corpus.

Usage: scripts/examples-page/gen-examples-page.py <output-dir> [--commit <sha>]
           [--observed <dir>]

The page shows each case's input (YAY, NAY or MEH) beside each port's
expected value, or the error each port gives, with the format conversions
behind a toggle. It marks cases where a port has no expected file, and
cases where ports disagree: the JavaScript and Python fixtures, which can be
evaluated here, and, given --observed (the readings of
scripts/examples-page/observe/run.sh), what each port that ran actually
read or refused. It writes index.html and examples.js into the output
directory, and prints the counts.
"""

import ast
import html
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
TEST = os.path.join(ROOT, "test")

PORTS = [
    ("c", "C"),
    ("go", "Go"),
    ("java", "Java"),
    ("js", "JavaScript"),
    ("py", "Python"),
    ("rs", "Rust"),
    ("scm", "Scheme"),
]

KINDS = [
    ("scalars", "Scalars", ("null", "boolean", "number", "integer", "bigint", "not")),
    ("strings", "Strings", ("string", "character", "unicode")),
    ("bytes", "Bytes", ("bytearray", "bytes")),
    ("arrays", "Arrays", ("array", "list", "inline")),
    ("objects", "Objects", ("object", "duplicate", "mixed", "nesting")),
    ("symbols", "Symbols", ("symbol",)),
    ("undefined", "Undefined", ("undefined",)),
    ("tagged", "Tagged values", ("tagged", "untagged")),
    ("references", "References", ("reference",)),
    ("document", "Documents, comments and whitespace", ()),
]


def kind_of(name):
    head = re.split(r"[-.]", name, maxsplit=1)[0]
    for key, _, heads in KINDS:
        if head in heads:
            return key
    return "document"


def read_bytes(*parts):
    with open(os.path.join(*parts), "rb") as f:
        return f.read()


def listing(directory):
    path = os.path.join(TEST, directory)
    return sorted(os.listdir(path)) if os.path.isdir(path) else []


def show(raw):
    """Render file bytes as HTML, making invisible characters visible."""
    text = raw.decode("utf-8", errors="backslashreplace")
    out = []
    for line in text.split("\n"):
        stripped = line.rstrip(" ")
        trail = len(line) - len(stripped)
        parts = []
        for ch in stripped:
            code = ord(ch)
            if ch == "\t":
                parts.append('<span class="ws" title="tab">→\t</span>')
            elif ch == "\r":
                parts.append('<span class="ws" title="carriage return">␍</span>')
            elif ch == "﻿":
                parts.append('<span class="ws" title="byte order mark">[BOM]</span>')
            elif code < 0x20 or code == 0x7F:
                parts.append(
                    '<span class="ws" title="U+%04X">%s</span>'
                    % (code, chr(0x2400 + code) if code < 0x20 else "␡")
                )
            elif 0xD800 <= code <= 0xDFFF or code in (0x200B, 0x00A0, 0x2028, 0x2029):
                parts.append('<span class="ws" title="U+%04X">[U+%04X]</span>' % (code, code))
            else:
                parts.append(html.escape(ch, quote=False))
        if trail:
            parts.append('<span class="ws" title="trailing space">%s</span>' % ("·" * trail))
        out.append("".join(parts))
    if text.endswith("\n"):
        out.pop()
        final = ""
    else:
        final = '<span class="ws" title="no final newline">∅</span>'
    return "\n".join(out) + final


def pre(raw, cls=""):
    """An input or error, with invisible characters drawn."""
    return '<pre class="%s">%s</pre>' % (cls, show(raw))


def plain(raw):
    """A port's expected value, as written: its tabs are its formatter's."""
    return "<pre>%s</pre>" % html.escape(raw.decode("utf-8", errors="backslashreplace"), quote=False).rstrip("\n")


# Canonical values, for comparing the JavaScript and Python fixtures.

def py_canon(node):
    if isinstance(node, ast.Name) and node.id == "UNDEFINED":
        return ["undefined"]
    if isinstance(node, ast.Call):
        func = ast.unparse(node.func)
        args = node.args
        if func == "Tagged" and len(args) == 2:
            return ["tag", ast.literal_eval(args[0]), py_canon(args[1])]
        if func == "Reference" and len(args) == 1:
            return ["ref", ast.literal_eval(args[0])]
        if func == "Symbol" and len(args) == 1:
            return ["symbol", ast.literal_eval(args[0])]
        if func == "bytes.fromhex" and len(args) == 1:
            return ["bytes", bytes.fromhex(ast.literal_eval(args[0])).hex()]
        if func == "float" and len(args) == 1:
            return ["float", ast.literal_eval(args[0])]
        raise ValueError("unexpected call " + ast.unparse(node))
    if isinstance(node, ast.List):
        return ["array", [py_canon(item) for item in node.elts]]
    if isinstance(node, ast.Dict):
        pairs = [(ast.literal_eval(k), py_canon(v)) for k, v in zip(node.keys, node.values)]
        return ["object", [[k, v] for k, v in sorted(pairs, key=lambda p: p[0])]]
    value = ast.literal_eval(node)
    if value is None:
        return ["null"]
    if isinstance(value, bool):
        return ["bool", value]
    if isinstance(value, int):
        return ["int", str(value)]
    if isinstance(value, float):
        return ["float", repr(value)]
    if isinstance(value, str):
        return ["str", value]
    if isinstance(value, bytes):
        return ["bytes", value.hex()]
    raise ValueError("unexpected literal " + ast.unparse(node))


def same(a, b):
    if a[0] != b[0]:
        return False
    if a[0] == "float":
        x, y = float(a[1]), float(b[1])
        if math.isnan(x) or math.isnan(y):
            return math.isnan(x) and math.isnan(y)
        return x == y and math.copysign(1, x) == math.copysign(1, y)
    if a[0] == "array":
        return len(a[1]) == len(b[1]) and all(same(x, y) for x, y in zip(a[1], b[1]))
    if a[0] == "object":
        return len(a[1]) == len(b[1]) and all(
            x[0] == y[0] and same(x[1], y[1]) for x, y in zip(a[1], b[1])
        )
    if a[0] == "tag":
        return a[1] == b[1] and same(a[2], b[2])
    return a == b


def js_values():
    node = shutil.which("node")
    if not node:
        return None
    result = subprocess.run(
        [node, os.path.join(HERE, "canon-js.mjs"), os.path.join(TEST, "js")],
        check=True,
        capture_output=True,
    )
    return json.loads(result.stdout)


def disagreement(name, js):
    """Return a note if the JavaScript and Python fixtures disagree."""
    if js is None or name not in js:
        return None
    py_path = os.path.join(TEST, "py", name + ".py")
    if not os.path.exists(py_path):
        return None
    entry = js[name]
    if "error" in entry:
        return "the JavaScript fixture does not evaluate: " + entry["error"]
    try:
        with open(py_path, encoding="utf-8") as f:
            py = py_canon(ast.parse(f.read().strip(), mode="eval").body)
    except (ValueError, SyntaxError) as error:
        return "the Python fixture does not evaluate: %s" % error
    if not same(entry["value"], py):
        return "the JavaScript and Python fixtures give different values"
    return None


# Readings: what each port actually read or refused (observe/run.sh).

def load_observed(directory):
    """Return ({port: {case: entry}}, {port: reason it was not run})."""
    if directory is None:
        return {}, {ext: "not observed" for ext, _ in PORTS}
    ran, skipped = {}, {}
    for ext, _ in PORTS:
        path = os.path.join(directory, ext + ".jsonl")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                ran[ext] = {e["case"]: e for e in map(json.loads, f)}
        elif os.path.exists(os.path.join(directory, ext + ".skipped")):
            with open(os.path.join(directory, ext + ".skipped"), encoding="utf-8") as f:
                skipped[ext] = f.read().strip()
        else:
            skipped[ext] = "not observed"
    return ran, skipped


def normal(v):
    """A reading with object members in one order, for comparing."""
    if v[0] == "array":
        return ["array", [normal(x) for x in v[1]]]
    if v[0] == "object":
        return ["object", sorted([k, normal(x)] for k, x in v[1])]
    if v[0] == "tag":
        return ["tag", v[1], normal(v[2])]
    return v


def fixture_reading(v):
    """A fixture's canonical value (canon-js.mjs, py_canon) in the readings' form."""
    hexed = lambda s: s.encode("utf-8", "surrogatepass").hex()
    t = v[0]
    if t == "str":
        return ["str", hexed(v[1])]
    if t == "ref":
        return ["ref", hexed(v[1])]
    if t == "symbol":
        return ["symbol", hexed(v[1])]
    if t == "float":
        x = float(v[1])
        return ["float", "nan" if math.isnan(x) else struct.pack(">d", x).hex()]
    if t == "array":
        return ["array", [fixture_reading(x) for x in v[1]]]
    if t == "object":
        return ["object", [[hexed(k), fixture_reading(x)] for k, x in v[1]]]
    if t == "tag":
        return ["tag", hexed(v[1]), fixture_reading(v[2])]
    return v


def outcome(entry):
    if entry is None:
        return ("missing", "no reading for this case")
    if "value" in entry:
        return ("value", json.dumps(normal(entry["value"])))
    if "error" in entry:
        return ("error", entry["error"])
    return ("crash", entry.get("crash", "?"))


def python_form(message, filename):
    """The .error message in the Python port's form, as test_yay.py makes it."""
    file = re.escape("<%s>" % filename)
    message = re.sub(r" at (\d+):(\d+) of %s$" % file, r" (line \1, col \2)", message)
    return re.sub(r" %s$" % file, "", message)


def label_of(ext):
    return dict(PORTS)[ext]


def port_names(exts):
    return ", ".join(label_of(e) for e in exts)


def value_readings(name, ran, fixture_values):
    """Per port, a note on its reading, and a disagreement note or None."""
    groups = {}
    for ext in ran:
        groups.setdefault(outcome(ran[ext].get("yay/" + name)), []).append(ext)
    notes = {}
    problems = []
    if len(groups) > 1:
        parts = []
        seen_value = False
        for (kind, text), exts in sorted(groups.items(), key=lambda g: -len(g[1])):
            if kind == "value":
                parts.append("%s read %s value" % (port_names(exts), "another" if seen_value else "one"))
                seen_value = True
            else:
                parts.append("%s: %s %s" % (port_names(exts), kind, text))
        problems.append("the ports read it differently: " + "; ".join(parts))
    for (kind, text), exts in groups.items():
        for ext in exts:
            if kind == "value":
                notes[ext] = "Read here: the same value as %s." % (
                    "every other port run" if len(groups) == 1 and len(ran) > 1 else "the ports beside it")
                if len(groups) > 1:
                    notes[ext] = "Read here: a value (see the note above)."
            else:
                notes[ext] = "Read here: %s: %s" % (kind, text)
    for ext, fixture in fixture_values.items():
        if ext not in ran or fixture is None:
            continue
        kind, text = outcome(ran[ext].get("yay/" + name))
        if kind == "value" and text != json.dumps(normal(fixture_reading(fixture))):
            problems.append("the %s port reads a value other than its own fixture" % label_of(ext))
            notes[ext] = "Read here: a value other than this fixture."
    return notes, problems


def error_readings(name, expected, ran):
    """Per port, its message and how it compares with the .error file."""
    filename = name + ".nay"
    cells = {}
    differ = []
    for ext in ran:
        kind, text = outcome(ran[ext].get("nay/" + name))
        if kind == "error" and text == expected:
            status = ("same", "Gives the .error exactly.")
        elif kind == "error" and ext == "py" and text == python_form(expected, filename):
            status = ("same", "Gives the .error in Python's location form, as test_yay.py expects.")
        elif kind == "error":
            status = ("differs", "Differs from the .error.")
            differ.append(ext)
        elif kind == "value":
            status = ("differs", "No error: the port reads a value.")
            differ.append(ext)
        else:
            status = ("differs", "Not an error: %s." % kind)
            differ.append(ext)
        cells[ext] = (kind, text, status)
    return cells, differ


# Cards.

def anchor(prefix, name):
    return prefix + "-" + re.sub(r"[^A-Za-z0-9_-]", "_", name)


def card(ident, title, input_label, input_html, outputs_html, notes, conversions=""):
    badges = "".join('<span class="badge %s">%s</span>' % (c, html.escape(t)) for c, t in notes)
    return (
        '<section class="case" id="%s"><h3><a href="#%s">%s</a>%s</h3>'
        '<div class="pair"><div class="in"><div class="label">%s</div>%s</div>'
        '<div class="out">%s</div></div>%s</section>\n'
        % (ident, ident, html.escape(title), badges, input_label, input_html, outputs_html, conversions)
    )


def port_outputs(name, counts, readings, skipped):
    cells = []
    missing = []
    for ext, label in PORTS:
        path = os.path.join(TEST, ext, name + "." + ext)
        if os.path.exists(path):
            body = plain(read_bytes(path))
        else:
            body = '<p class="gap">No expected file <code>test/%s/%s.%s</code>.</p>' % (ext, html.escape(name), ext)
            missing.append(label)
        if ext in readings:
            cls = "note" if readings[ext].startswith("Read here: the same") else "disagree-note"
            body += '<p class="%s">%s</p>' % (cls, html.escape(readings[ext]))
        elif ext in skipped:
            body += '<p class="note">Not run here: %s.</p>' % html.escape(skipped[ext])
        cells.append('<div class="port p-%s"><div class="label">%s</div>%s</div>' % (ext, label, body))
    if missing:
        counts["gaps"] += len(missing)
    return "".join(cells), missing


def conversions_for(name):
    rows = []
    for directory, ext, label in (
        ("json", "json", "JSON"),
        ("cbor", "diag", "CBOR (diagnostic)"),
        ("yaml", "yaml", "YAML"),
        ("toml", "toml", "TOML"),
        ("toml", "error", "TOML (refused)"),
    ):
        path = os.path.join(TEST, directory, name + "." + ext)
        if os.path.exists(path):
            cls = "err" if ext == "error" else ""
            rows.append(
                '<div class="conv-item"><div class="label">%s <code>test/%s/%s.%s</code></div>%s</div>'
                % (label, directory, html.escape(name), ext, pre(read_bytes(path), cls) if cls else plain(read_bytes(path)))
            )
    if not rows:
        return ""
    return '<div class="conv">%s</div>' % "".join(rows)


def grouped(items, prefix, kinds_seen):
    """items: list of (name, html). Returns HTML grouped by kind, with an index."""
    by_kind = {}
    for name, body in items:
        by_kind.setdefault(kind_of(name), []).append((name, body))
    parts = []
    for key, label, _ in KINDS:
        if key not in by_kind:
            continue
        kid = prefix + "-kind-" + key
        kinds_seen.append((kid, label, len(by_kind[key])))
        parts.append('<h2 class="kind" id="%s">%s <span class="n">%d</span></h2>' % (kid, label, len(by_kind[key])))
        parts.extend(body for _, body in by_kind[key])
    return "".join(parts)


def index_list(kinds_seen, items_by_section):
    out = []
    for kid, label, n in kinds_seen:
        out.append('<li><a href="#%s">%s</a> <span class="n">%d</span></li>' % (kid, html.escape(label), n))
    return "<ul>%s</ul>" % "".join(out)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    outdir = args[0]
    commit = args[args.index("--commit") + 1] if "--commit" in args else "unknown"
    os.makedirs(outdir, exist_ok=True)

    counts = {"gaps": 0}
    gap_list = []
    disagreements = []
    js = js_values()
    observed = args[args.index("--observed") + 1] if "--observed" in args else None
    ran, skipped = load_observed(observed)

    # YAY cases.
    yay_names = [f[:-4] for f in listing("yay") if f.endswith(".yay")]
    yay_items = []
    for name in yay_names:
        fixtures = {"js": None, "py": None}
        if js is not None and "value" in js.get(name, {}):
            fixtures["js"] = js[name]["value"]
        try:
            with open(os.path.join(TEST, "py", name + ".py"), encoding="utf-8") as f:
                fixtures["py"] = py_canon(ast.parse(f.read().strip(), mode="eval").body)
        except (OSError, ValueError, SyntaxError):
            pass
        readings, problems = value_readings(name, ran, fixtures)
        outputs, missing = port_outputs(name, counts, readings, skipped)
        notes = [("gap", "no " + m) for m in missing]
        for m in missing:
            gap_list.append(("yay", name, "no %s expected file" % m))
        note = disagreement(name, js)
        if note:
            problems.insert(0, note)
        if problems:
            note = "; ".join(problems)
            notes.append(("disagree", "ports disagree"))
            disagreements.append(("yay", name, note))
            outputs = '<p class="disagree-note">%s</p>' % html.escape(note) + outputs
        ident = anchor("yay", name)
        yay_items.append(
            (name, card(ident, name, "YAY <code>test/yay/%s.yay</code>" % html.escape(name),
                        pre(read_bytes(TEST, "yay", name + ".yay")), outputs, notes,
                        conversions_for(name)))
        )

    # Expected files with no YAY input.
    orphans = []
    for ext, label in PORTS:
        for f in listing(ext):
            if f.endswith("." + ext) and f[: -len(ext) - 1] not in yay_names:
                orphans.append((label, "test/%s/%s" % (ext, f)))
                gap_list.append((ext, f, "%s expected file with no YAY input" % label))

    # NAY cases.
    nay_names = [f[:-4] for f in listing("nay") if f.endswith(".nay")]
    nay_items = []
    for name in nay_names:
        error_path = os.path.join(TEST, "nay", name + ".error")
        notes = []
        if os.path.exists(error_path):
            outputs = ('<div class="expect"><div class="label">Expected error <code>test/nay/%s.error</code></div>%s</div>'
                       % (html.escape(name), pre(read_bytes(error_path), "err")))
            expected = read_bytes(error_path).decode("utf-8").strip()
            cells, differ = error_readings(name, expected, ran)
            if differ:
                note = "%s %s the .error" % (port_names(differ), "gives a message other than" if len(differ) == 1 else "give messages other than")
                notes.append(("disagree", "ports disagree"))
                disagreements.append(("nay", name, note))
                outputs = '<p class="disagree-note">%s</p>' % html.escape(note) + outputs
            for ext, label in PORTS:
                if ext in cells:
                    kind, text, (cls, says) = cells[ext]
                    body = '%s<p class="%s">%s</p>' % (
                        pre((text + "\n").encode("utf-8"), "err" if kind == "error" else ""),
                        "note" if cls == "same" else "disagree-note", html.escape(says))
                else:
                    body = '<p class="note">Not run here: %s.</p>' % html.escape(skipped.get(ext, "not observed"))
                outputs += '<div class="port p-%s"><div class="label">%s</div>%s</div>' % (ext, label, body)
        else:
            outputs = '<p class="gap">No <code>.error</code> file.</p>'
            notes.append(("gap", "no error"))
            gap_list.append(("nay", name, "no .error file"))
            counts["gaps"] += 1
        ident = anchor("nay", name)
        nay_items.append((name, card(ident, name, "NAY <code>test/nay/%s.nay</code>" % html.escape(name),
                                     pre(read_bytes(TEST, "nay", name + ".nay")), outputs, notes)))

    # MEH cases.
    meh_files = listing("meh")
    meh_items = []
    for f in [f for f in meh_files if f.endswith(".meh")]:
        stem = f[:-4]
        test = stem[: stem.rindex(".")] if "." in stem else stem
        notes = []
        if test + ".yay" in meh_files:
            outputs = ('<div class="label">Normalized YAY <code>test/meh/%s.yay</code></div>%s'
                       % (html.escape(test), pre(read_bytes(TEST, "meh", test + ".yay"))))
        elif test + ".error" in meh_files:
            outputs = ('<div class="label">Error <code>test/meh/%s.error</code></div>%s'
                       % (html.escape(test), pre(read_bytes(TEST, "meh", test + ".error"), "err")))
        else:
            outputs = '<p class="gap">Neither <code>%s.yay</code> nor <code>%s.error</code>.</p>' % (html.escape(test), html.escape(test))
            notes.append(("gap", "no expectation"))
            gap_list.append(("meh", f, "no .yay or .error"))
            counts["gaps"] += 1
        ident = anchor("meh", stem)
        meh_items.append((test, card(ident, f, "MEH <code>test/meh/%s</code>" % html.escape(f),
                                     pre(read_bytes(TEST, "meh", f)), outputs, notes)))

    # Format corpora: an input and its output or error.
    corpora = [
        ("from-cbor", "cbor", "diag", "From CBOR", "CBOR (diagnostic)", "yay", "YAY"),
        ("from-md", "md", None, "From Markdown", "Markdown", "yay", "YAY"),
        ("from-toml", "toml", None, "From TOML", "TOML", "yay", "YAY"),
        ("from-yaml", "yaml", None, "From YAML", "YAML", "yay", "YAY"),
        ("to-md", "yay", None, "To Markdown", "YAY", "md", "Markdown"),
    ]
    format_sections = []
    format_index = []
    format_count = 0
    for directory, in_ext, show_ext, title, in_label, out_ext, out_label in corpora:
        files = listing(directory)
        names = sorted({f[: -len(in_ext) - 1] for f in files if f.endswith("." + in_ext)})
        cards = []
        for name in names:
            shown = show_ext if show_ext and name + "." + show_ext in files else in_ext
            inp = pre(read_bytes(TEST, directory, name + "." + shown))
            if name + "." + out_ext in files:
                outputs = '<div class="label">%s <code>test/%s/%s.%s</code></div>%s' % (
                    out_label, directory, html.escape(name), out_ext, pre(read_bytes(TEST, directory, name + "." + out_ext)))
            elif name + ".error" in files:
                outputs = '<div class="label">Error <code>test/%s/%s.error</code></div>%s' % (
                    directory, html.escape(name), pre(read_bytes(TEST, directory, name + ".error"), "err"))
            else:
                outputs = '<p class="gap">No output or error file.</p>'
            ident = anchor(directory, name)
            cards.append(card(ident, name, "%s <code>test/%s/%s.%s</code>" % (in_label, directory, html.escape(name), shown), inp, outputs, []))
        sid = "fmt-" + directory
        format_index.append('<li><a href="#%s">%s</a> <span class="n">%d</span></li>' % (sid, title, len(names)))
        format_sections.append('<h2 class="kind" id="%s">%s <span class="n">%d</span></h2>%s' % (sid, title, len(names), "".join(cards)))
        format_count += len(names)

    # Markdown normalization (test/md: <name>.<variant>.md → <name>.md) and
    # the no-front-matter cases (test/nmd).
    for directory, title in (("md", "Markdown normalization"), ("nmd", "Markdown without front matter")):
        files = [f for f in listing(directory) if f.endswith(".md")]
        cards = []
        for f in files:
            stem = f[:-3]
            base = stem.split(".", 1)[0] if "." in stem else None
            if directory == "nmd":
                outputs = ('<div class="label">Error</div><pre class="err">Refused by Yaydown '
                           '(<code>yay -f yd --check</code>); Mehdown (<code>-f md</code>) reads '
                           'some of these leniently.</pre>')
            elif base and base + ".md" in files:
                outputs = '<div class="label">Normalized <code>test/%s/%s.md</code></div>%s' % (
                    directory, html.escape(base), pre(read_bytes(TEST, directory, base + ".md")))
            else:
                outputs = '<p class="note">Canonical form: a strict fixed point, written back byte for byte.</p>'
            cards.append(card(anchor(directory, stem), f, "Markdown <code>test/%s/%s</code>" % (directory, html.escape(f)),
                              pre(read_bytes(TEST, directory, f)), outputs, []))
        sid = "fmt-" + directory
        format_index.append('<li><a href="#%s">%s</a> <span class="n">%d</span></li>' % (sid, title, len(files)))
        format_sections.append('<h2 class="kind" id="%s">%s <span class="n">%d</span></h2>%s' % (sid, title, len(files), "".join(cards)))
        format_count += len(files)

    yay_kinds, nay_kinds, meh_kinds = [], [], []
    yay_html = grouped(yay_items, "yay", yay_kinds)
    nay_html = grouped(nay_items, "nay", nay_kinds)
    meh_html = grouped(meh_items, "meh", meh_kinds)

    total = len(yay_items) + len(nay_items) + len(meh_items) + format_count
    summary_rows = "".join(
        "<li><code>%s</code> %s: %s</li>" % (html.escape(where), html.escape(name), html.escape(what))
        for where, name, what in gap_list
    ) or "<li>None.</li>"
    disagree_rows = "".join(
        '<li><a href="#%s">%s</a>: %s</li>' % (anchor(k, n), html.escape(n), html.escape(t))
        for k, n, t in disagreements
    ) or "<li>None.</li>"
    compared = "not compared (no node)" if js is None else "compared for every case"
    run_list = port_names(ran) or "none"
    skip_list = "".join(
        "<li>%s: %s</li>" % (label_of(e), html.escape(r)) for e, r in skipped.items()
    ) or "<li>None.</li>"

    switch = "".join(
        '<button type="button" data-lang="%s">%s</button>' % (ext, label) for ext, label in PORTS
    ) + '<button type="button" data-lang="all">All</button>'

    page = TEMPLATE.format(
        commit=html.escape(commit),
        short=html.escape(commit[:7]),
        total=total,
        n_yay=len(yay_items),
        n_nay=len(nay_items),
        n_meh=len(meh_items),
        n_fmt=format_count,
        n_ports=len(PORTS),
        n_gaps=len(gap_list),
        n_disagree=len(disagreements),
        compared=compared,
        run_list=html.escape(run_list),
        n_run=len(ran),
        skip_list=skip_list,
        gaps=summary_rows,
        disagreements=disagree_rows,
        yay_index=index_list(yay_kinds, None),
        nay_index=index_list(nay_kinds, None),
        meh_index=index_list(meh_kinds, None),
        fmt_index="<ul>%s</ul>" % "".join(format_index),
        switch=switch,
        yay=yay_html,
        nay=nay_html,
        meh=meh_html,
        formats="".join(format_sections),
        style=STYLE,
    )
    with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    shutil.copyfile(os.path.join(HERE, "examples.js"), os.path.join(outdir, "examples.js"))
    print(json.dumps({
        "commit": commit,
        "cases": total,
        "yay": len(yay_items),
        "nay": len(nay_items),
        "meh": len(meh_items),
        "formats": format_count,
        "languages": len(PORTS),
        "gaps": [list(g) for g in gap_list],
        "disagreements": [list(d) for d in disagreements],
        "compared": compared,
    }, indent=2))


STYLE = """
:root { color-scheme: light dark; --bg: #fff; --fg: #1d1d1f; --muted: #6e6e73;
  --line: #d8d8de; --code: #f5f5f7; --err: #b3261e; --errbg: #fdecea;
  --gap: #8a5a00; --gapbg: #fff4d6; --accent: #0b57d0; }
@media (prefers-color-scheme: dark) { :root { --bg: #161618; --fg: #ececf0;
  --muted: #a0a0a8; --line: #3a3a40; --code: #222226; --err: #ff8a80;
  --errbg: #3a1c1a; --gap: #ffcf66; --gapbg: #3a2e10; --accent: #8ab4f8; } }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg);
  font: 15px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
main { max-width: 1400px; margin: 0 auto; padding: 0 16px 64px; }
a { color: var(--accent); }
code, pre { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; font-size: 13px; }
pre { background: var(--code); border: 1px solid var(--line); border-radius: 6px;
  padding: 8px 10px; margin: 0; overflow-x: auto; white-space: pre; tab-size: 4; }
pre.err { background: var(--errbg); color: var(--err); white-space: pre-wrap; }
.ws { color: var(--muted); opacity: .8; }
header.top { position: sticky; top: 0; z-index: 2; background: var(--bg);
  border-bottom: 1px solid var(--line); padding: 8px 16px; display: flex;
  flex-wrap: wrap; gap: 8px; align-items: center; }
header.top strong { margin-right: 8px; }
.switch { display: flex; flex-wrap: wrap; gap: 4px; }
.switch button, .toggle { font: inherit; font-size: 13px; padding: 3px 9px;
  border: 1px solid var(--line); border-radius: 14px; background: var(--bg); color: var(--fg); cursor: pointer; }
.switch button[aria-pressed="true"] { background: var(--accent); color: var(--bg); border-color: var(--accent); }
.toggle[aria-pressed="true"] { border-color: var(--accent); color: var(--accent); }
h1 { font-size: 24px; margin: 20px 0 4px; }
h2.part { font-size: 21px; margin: 40px 0 8px; border-bottom: 2px solid var(--line); }
h2.kind { font-size: 17px; margin: 28px 0 8px; color: var(--muted); }
.n { color: var(--muted); font-weight: normal; font-size: 13px; }
.case, h2 { scroll-margin-top: 56px; }\n.case { border-top: 1px solid var(--line); padding: 12px 0; }
.case h3 { font-size: 15px; margin: 0 0 8px; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-weight: 600; }
.case h3 a { color: inherit; text-decoration: none; }
.pair { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 12px; }
.label { font-size: 12px; color: var(--muted); margin: 0 0 3px; }
.port + .port { margin-top: 8px; }
body:not(.lang-all) .port { display: none; }
body.lang-c .p-c, body.lang-go .p-go, body.lang-java .p-java, body.lang-js .p-js,
body.lang-py .p-py, body.lang-rs .p-rs, body.lang-scm .p-scm { display: block; }
body.lang-all .pair { grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); }
body.lang-all .case .out { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 8px; align-content: start; }
body.lang-all .port + .port { margin-top: 0; }
body.lang-all .disagree-note, body.lang-all .expect { grid-column: 1 / -1; }
.conv { display: none; margin-top: 8px; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 8px; }
body.show-conv .conv { display: grid; }
.badge { font: 12px system-ui, sans-serif; margin-left: 8px; padding: 1px 7px; border-radius: 10px; }
.badge.gap, .gap { color: var(--gap); background: var(--gapbg); }
.badge.disagree, .disagree-note { color: var(--err); background: var(--errbg); }
p.gap, p.disagree-note, p.note { margin: 0 0 6px; padding: 4px 8px; border-radius: 6px; font-size: 13px; }
p.note { color: var(--muted); }
.index { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 4px 24px; }
.index h3 { font-size: 14px; margin: 8px 0 2px; }
.index ul { margin: 0; padding-left: 18px; }
.summary li { margin: 2px 0; }
@media (max-width: 760px) {
  .pair, body.lang-all .pair { grid-template-columns: minmax(0, 1fr); }
  body.lang-all .case .out { grid-template-columns: minmax(0, 1fr); }
  main { padding: 0 10px 48px; }\n  .case, h2 { scroll-margin-top: 130px; }
}
"""

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>YAY 3.0.0: every example, every port</title>
<style>{style}</style>
<script src="examples.js" defer></script>
</head>
<body class="lang-js">
<header class="top"><strong>YAY 3.0.0 examples</strong>
<div class="switch" role="group" aria-label="Port">{switch}</div>
<button type="button" class="toggle" id="conv-toggle" aria-pressed="false">Format conversions</button>
</header>
<main>
<h1>YAY 3.0.0: every example in every port</h1>
<p>Every case in the test corpus of
<a href="https://github.com/kriskowal/yay">kriskowal/yay</a> at commit <code>{commit}</code>
(the 3.0.0 pull request branch), with its input beside each port's expected value,
or the error each port gives. Choose a port above, or <em>All</em> for
every port at once; <em>Format conversions</em> shows each case's JSON, CBOR, YAML and TOML.
Invisible characters are drawn: <span class="ws">→</span> tab, <span class="ws">·</span> trailing space,
<span class="ws">∅</span> no final newline, <span class="ws">[BOM]</span>, and control
characters as their symbols.</p>

<p><strong>{total}</strong> cases: {n_yay} YAY with {n_ports} ports each, {n_nay} errors (NAY),
{n_meh} MEH and {n_fmt} format conversions. <strong>{n_gaps}</strong> gaps,
<strong>{n_disagree}</strong> disagreements.</p>

<div class="summary">
<h3>Gaps</h3><ul>{gaps}</ul>
<h3>Disagreements</h3>
<p>Every case in <code>test/yay</code> and <code>test/nay</code> was read by each port
that could be built here ({n_run}: {run_list}), with
<code>scripts/examples-page/observe/run.sh</code>. A disagreement is a YAY case the ports
read as different values (types, integer or float, the bits of each float, NaN, signed zero,
bytes, tags and references), or a NAY case where a port's whole message, line and column
included, is not the <code>.error</code> file's (Python's in its own location form, as its
suite expects it). Each port's cell says what it read here. The JavaScript and Python fixtures
are also evaluated and {compared}, against each other and against what their ports read;
each port's own suite checks its fixture against its parser.</p>
<p>Not run here:</p><ul>{skip_list}</ul>
<p>MEH and the format conversions are shown as the corpus gives them; they were not read by
the ports for this page.</p>
<ul>{disagreements}</ul>
</div>

<nav class="index">
<div><h3><a href="#part-yay">YAY values</a></h3>{yay_index}</div>
<div><h3><a href="#part-nay">Errors (NAY)</a></h3>{nay_index}</div>
<div><h3><a href="#part-meh">MEH</a></h3>{meh_index}</div>
<div><h3><a href="#part-formats">Formats</a></h3>{fmt_index}</div>
</nav>

<h2 class="part" id="part-yay">YAY values <span class="n">{n_yay}</span></h2>
{yay}
<h2 class="part" id="part-nay">Errors (NAY) <span class="n">{n_nay}</span></h2>
<p>Each port's suite reads the same <code>.error</code> file. The JavaScript, Rust and Scheme
suites expect exactly that message, line and column included, and Python's suite expects it in
Python's location form; the C, Go and Java suites only check that the port's message contains it.
Each port's cell shows the whole message that port gave here.</p>
{nay}
<h2 class="part" id="part-meh">MEH <span class="n">{n_meh}</span></h2>
<p>Each <code>&lt;name&gt;.&lt;variant&gt;.meh</code> reads as MEH to <code>&lt;name&gt;.yay</code>, or is refused with <code>&lt;name&gt;.error</code>.</p>
{meh}
<h2 class="part" id="part-formats">Format conversions <span class="n">{n_fmt}</span></h2>
{formats}
<p class="n">Generated by <code>scripts/examples-page/gen-examples-page.py</code> from commit <code>{short}</code>.</p>
</main>
</body></html>
"""

if __name__ == "__main__":
    main()
