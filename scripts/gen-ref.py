#!/usr/bin/env python3
"""Generate the YAY reference (yay/3.0.0/ref/) from the test corpus.

Usage:
    scripts/gen-ref.py --out DIR [--yay-bin PATH]   write the reference into DIR
    scripts/gen-ref.py --check DIR                  check corpus citations and links

Every example block comes from a file under test/, and every command-line
example is captured by running the built binyay (`--yay-bin`, default
rust/target/release/yay) from the repository root. Run it twice and the
output does not change. The kriskowal.com site serves DIR as /yay/3.0.0/ref/.
"""

import argparse
import html
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEST = os.path.join(ROOT, "test")
VERSION = "3.0.0"
SOURCE_URL = "https://github.com/kriskowal/yay/blob/main/"
OMIT_FILE = os.path.join(ROOT, "scripts", "gen-ref-omit.txt")

PORTS = [
    # key, name, expected-output directory, file extension, highlight label
    ("js", "JavaScript", "js", "js"),
    ("python", "Python", "py", "py"),
    ("rust", "Rust", "rs", "rs"),
    ("go", "Go", "go", "go"),
    ("c", "C", "c", "c"),
    ("java", "Java", "java", "java"),
    ("scheme", "Scheme", "scm", "scm"),
]

# The language sections: (anchor, title, test-name prefixes, GRAMMAR.md headings, lead).
SECTIONS = [
    ("documents", "Documents and lines",
     ["document", "blank", "whitespace", "indent", "comment", "character", "illegal", "unicode", "not"],
     ["Source Encoding", "Allowed Characters", "Lines", "Document", "Comments", "Whitespace Summary"],
     "A YAY document is UTF-8 text holding exactly one value. Lines are "
     "indented with spaces, never tabs, and whitespace is significant: the "
     "cases below show where a single space makes the difference between a "
     "value and an error."),
    ("null", "Null", ["null"], ["Null"],
     "There is one null, spelled <code>null</code>."),
    ("booleans", "Booleans", ["boolean"], ["Booleans"],
     "There are two booleans, <code>true</code> and <code>false</code>, and no other spellings."),
    ("numbers", "Integers and floats", ["integer", "bigint", "number"], ["Integers", "Floats"],
     "Integers and floats are distinct types. An integer has no decimal point "
     "and has arbitrary precision; a float has a decimal point or exponent and "
     "is an IEEE 754 binary64. Spaces may group digits."),
    ("strings", "Strings", ["string"],
     ["Strings", "Double-Quoted Strings", "Single-Quoted Strings", "Block Strings", "Concatenated Strings"],
     "Strings are double-quoted (with escapes), single-quoted (without), "
     "block strings introduced by a backtick, or concatenations of quoted "
     "strings on following lines."),
    ("bytes", "Byte arrays", ["bytearray"], ["Byte Arrays", "Inline Byte Arrays", "Block Byte Arrays"],
     "Byte arrays are hexadecimal between angle brackets, or a block "
     "introduced by <code>&gt;</code>."),
    ("arrays", "Arrays", ["array", "list"], ["Arrays", "Inline Arrays", "Block Arrays"],
     "Arrays are inline, between square brackets, or a block of items "
     "each introduced by <code>- </code>."),
    ("objects", "Objects and keys", ["object"], ["Objects", "Inline Objects", "Block Objects", "Keys"],
     "Objects map string keys to values, inline between braces or as a "
     "block of <code>key: value</code> lines."),
    ("nesting", "Nesting and inline values", ["nesting", "mixed", "inline", "at"], ["Inline Values"],
     "Blocks nest by indentation; inline values nest by brackets and stay on "
     "one line. YAY limits nesting depth, and the corpus shows where."),
    ("tagged", "Tagged values", ["tagged", "untagged"], ["Tagged Values"],
     "A tagged value pairs a tag, written in parentheses, <code>(name)</code>, with one payload."),
    ("references", "References", ["reference"], ["References"],
     "A reference holds a URI or IRI as written. It designates; nothing "
     "dereferences it."),
    ("symbols", "Symbols", ["symbol"], ["Tagged Values"],
     "A symbol is a name distinguished from a string by type, written in "
     "parentheses wherever there is no payload for them to tag."),
    ("undefined", "Undefined", ["undefined"], ["Undefined"],
     "The keyword <code>undefined</code> is absence distinct from null."),
    ("equality", "Equality and ordering", ["duplicate"], ["Data Model"],
     "The data model below says when two values are equal. Equality matters "
     "in the language itself in one place: an object may not repeat a key."),
]

TRANSCODES = [
    ("meh", "MEH", "meh",
     "MEH, short for &ldquo;Meh, close enough to YAY&rdquo;, is the lenient reading the command-line tool "
     "uses by default. Each <code>name.variant.meh</code> file is a loose spelling, and "
     "<code>name.yay</code> is the formatted YAY it becomes; <code>.error</code> files are "
     "what even MEH refuses."),
    ("cbor", "CBOR, from YAY", "cbor",
     "Each corpus value written as CBOR, RFC 8949: the bytes, and the same bytes in "
     "diagnostic notation."),
    ("from-cbor", "CBOR, to YAY", "from-cbor",
     "CBOR read back as YAY, and the CBOR that has no YAY value."),
    ("json", "JSON", "json",
     "Corpus values that have a JSON form written as JSON. Read back with <code>-f json</code>, "
     "every JSON number becomes a YAY float; use YSON (<code>-f yson</code>, <code>-t yson</code>) "
     "to preserve integers, byte arrays, and YAY extensions."),
    ("yaml", "YAML, from YAY", "yaml",
     "Each corpus value written as YAML."),
    ("from-yaml", "YAML, to YAY", "from-yaml",
     "YAML read as YAY, and the YAML that has no YAY value."),
    ("toml", "TOML, from YAY", "toml",
     "Each corpus value written as TOML, or the error when TOML cannot hold it. "
     "TOML has no null, and its top level must be a table."),
    ("from-toml", "TOML, to YAY", "from-toml",
     "TOML read as YAY, and the TOML that has no YAY value."),
    ("to-md", "Markdown, from YAY", "to-md",
     "An object written as Markdown with YAY front matter: its <code>content</code> "
     "property becomes the body."),
    ("from-md", "Markdown, to YAY", "from-md",
     "Markdown with front matter read as an object: Mehdown, <code>-f md</code>."),
    ("md", "Markdown, loose spellings", "md",
     "Front matter spelled loosely, and the formatted document it becomes."),
    ("nmd", "Markdown that is not Yaydown", "nmd",
     "Markdown that strict Yaydown (<code>-f yd</code>) refuses."),
]

CSS = """
@font-face { font-family: 'Comic Mono'; src: url('/yay/ComicMono.woff2') format('woff2'); font-weight: 400; font-display: swap; }
@font-face { font-family: 'Comic Mono'; src: url('/yay/ComicMono-Bold.woff2') format('woff2'); font-weight: 700; font-display: swap; }
:root { --fg: #2e3440; --fg-dim: #7b8394; --accent: #d946ef; --green: #16a34a; --red: #e11d48;
  --border: #e5e7eb; --bg-page: #ffffff; --code-bg: #f4f4f5; --surface: #ffffff; }
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  background: var(--bg-page); color: var(--fg); font-size: 1.05rem; line-height: 1.6; }
.container { max-width: 56rem; margin: 0 auto; padding: 1.5rem 1rem 4rem; }
nav.top { display: flex; flex-wrap: wrap; gap: 0.25rem 1rem; padding: 0.75rem 0; border-bottom: 1px solid var(--border); margin-bottom: 1.5rem; }
nav.top a.here { color: var(--fg); text-decoration: underline; }
h1 { font-size: 2.2rem; line-height: 1.2; margin: 0.5rem 0 1rem; }
h2 { font-size: 1.6rem; margin: 2.5rem 0 0.75rem; border-bottom: 2px solid var(--accent); padding-bottom: 0.2rem; }
h3 { font-size: 1.2rem; margin: 1.75rem 0 0.5rem; }
h4 { font-size: 1.05rem; margin: 1.25rem 0 0.4rem; }
a { color: var(--accent); text-decoration: none; font-weight: 500; }
a:hover { text-decoration: underline; }
code, pre { font-family: 'Comic Mono', ui-monospace, monospace; font-size: 0.9rem; }
code { background: var(--code-bg); padding: 0.05rem 0.3rem; border-radius: 4px; }
pre { background: var(--code-bg); padding: 0.6rem 0.8rem; border-radius: 8px; overflow-x: auto; margin: 0.3rem 0 0.8rem; line-height: 1.4; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; margin: 0.5rem 0 1rem; display: block; overflow-x: auto; }
th, td { border: 1px solid var(--border); padding: 0.3rem 0.6rem; text-align: left; vertical-align: top; }
.case { border: 1px solid var(--border); border-radius: 10px; padding: 0.5rem 0.8rem; margin: 0.8rem 0; }
.case .name { font-weight: 600; font-size: 0.95rem; }
.case .label { color: var(--fg-dim); font-size: 0.85rem; margin-top: 0.3rem; }
.case.nay { border-left: 4px solid var(--red); }
.case.yay { border-left: 4px solid var(--green); }
.pair { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 0 0.8rem; }
.case, .pair > div { min-width: 0; }
.label { overflow-wrap: anywhere; }
@media (max-width: 40rem) { .pair { grid-template-columns: minmax(0, 1fr); } h1 { font-size: 1.7rem; } }
details { margin: 0.5rem 0; }
summary { cursor: pointer; font-weight: 600; }
.stub { border: 2px dashed var(--accent); border-radius: 10px; padding: 0.8rem; }
.dim { color: var(--fg-dim); }
.grammar { border-left: 3px solid var(--border); padding-left: 0.8rem; }
ul.toc { columns: 2 14rem; }
"""


def esc(s):
    return html.escape(s, quote=True)


def read(path):
    with open(path, "rb") as f:
        data = f.read()
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def hexdump(path):
    with open(path, "rb") as f:
        data = f.read()
    lines = []
    for i in range(0, len(data), 16):
        chunk = data[i:i + 16]
        lines.append(" ".join(f"{b:02x}" for b in chunk))
    return "\n".join(lines)


def show_file(rel):
    """A <pre> block of test/<rel>, as text or, for binary files, as hex."""
    text = read(os.path.join(TEST, rel))
    if text is None:
        text = hexdump(os.path.join(TEST, rel))
    return f"<pre><code>{esc(text)}</code></pre>"


def file_link(rel):
    return (f'<a class="src" href="{SOURCE_URL}test/{esc(rel)}" '
            f'data-case="test/{esc(rel)}">test/{esc(rel)}</a>')


def listdir(sub):
    d = os.path.join(TEST, sub)
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


def stem(name):
    return name.split(".", 1)[0]


# --- a small Markdown renderer for sections of GRAMMAR.md -----------------

def inline_md(s):
    out = []
    for i, part in enumerate(re.split(r"(`[^`]*`)", s)):
        if i % 2:
            out.append(f"<code>{esc(part[1:-1])}</code>")
        else:
            part = esc(part)
            part = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", part)
            part = re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", part)
            part = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', part)
            part = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", part)
            out.append(part)
    return "".join(out)


def render_md(text):
    out, para, lines = [], [], text.split("\n")
    i = 0

    def flush():
        if para:
            out.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            flush()
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + esc("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
            continue
        if line.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            t = ["<table>"]
            for n, r in enumerate(rows):
                tag = "th" if n == 0 else "td"
                t.append("<tr>" + "".join(f"<{tag}>{inline_md(c)}</{tag}>" for c in r) + "</tr>")
            t.append("</table>")
            out.append("".join(t))
            continue
        m = re.match(r"^(\s*)[-*] (.*)", line)
        if m:
            flush()
            items = []
            while i < len(lines) and (re.match(r"^\s*[-*] ", lines[i]) or (items and lines[i].startswith("  ") and lines[i].strip())):
                mm = re.match(r"^\s*[-*] (.*)", lines[i])
                if mm:
                    items.append(mm.group(1))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline_md(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^#{1,6} ", line):
            flush()
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h4>{inline_md(line[level:].strip())}</h4>")
            i += 1
            continue
        if not line.strip():
            flush()
        else:
            para.append(line.strip())
        i += 1
    flush()
    return "\n".join(out)


def grammar_section(heading):
    """The text of one GRAMMAR.md section, up to its first subsection."""
    lines = read(os.path.join(ROOT, "GRAMMAR.md")).split("\n")
    for n, line in enumerate(lines):
        m = re.match(r"^(#+) (.*)$", line)
        if m and m.group(2).strip() == heading:
            body = []
            fence = False
            for line2 in lines[n + 1:]:
                if line2.startswith("```"):
                    fence = not fence
                if not fence and re.match(r"^#+ ", line2):
                    break
                body.append(line2)
            return "\n".join(body).strip()
    raise SystemExit(f"GRAMMAR.md has no section {heading!r}")


# --- pages -----------------------------------------------------------------

def nav(depth, here):
    up = "../" * depth
    links = [("Language", "", "ref"), ("Transcodes", "transcodes/", "transcodes"),
             ("Libraries", "lib/", "lib"), ("Command line", "bin/", "bin")]
    parts = [f'<a href="/yay/">YAY</a>']
    for title, path, key in links:
        cls = ' class="here"' if key == here else ""
        parts.append(f'<a{cls} href="{up}{path}">{title}</a>')
    return '<nav class="top">' + "".join(parts) + "</nav>"


def page(title, depth, here, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · YAY {VERSION} reference</title>
<style>{CSS}</style>
</head>
<body>
<div class="container">
{nav(depth, here)}
{body}
<p class="dim">Generated by <code>scripts/gen-ref.py</code> from the YAY test corpus. Every example is a file under <code>test/</code>, linked beside it.</p>
</div>
</body>
</html>
"""


def yay_case(name, value_dir="js", value_ext="js", value_label="JavaScript value"):
    """A valid case: test/yay/<name>.yay and its value."""
    rel = f"yay/{name}.yay"
    vrel = f"{value_dir}/{name}.{value_ext}"
    parts = [f'<div class="case yay" id="yay-{esc(name)}"><div class="name">{esc(name)}</div>',
             '<div class="pair"><div>', f'<div class="label">{file_link(rel)}</div>', show_file(rel),
             '</div><div>']
    if os.path.exists(os.path.join(TEST, vrel)):
        parts += [f'<div class="label">{value_label}: {file_link(vrel)}</div>', show_file(vrel)]
    parts.append("</div></div></div>")
    return "".join(parts)


def nay_case(name):
    rel, erel = f"nay/{name}.nay", f"nay/{name}.error"
    return "".join([
        f'<div class="case nay" id="nay-{esc(name)}"><div class="name">{esc(name)}</div>',
        '<div class="pair"><div>', f'<div class="label">{file_link(rel)}</div>', show_file(rel),
        '</div><div>', f'<div class="label">error: {file_link(erel)}</div>', show_file(erel),
        "</div></div></div>"])


def section_of(name):
    prefix = name.split("-", 1)[0]
    for anchor, _t, prefixes, _g, _l in SECTIONS:
        if prefix in prefixes:
            return anchor
    return "other"


def gen_language(out):
    yays = sorted(stem(n) for n in listdir("yay") if n.endswith(".yay"))
    nays = sorted(stem(n) for n in listdir("nay") if n.endswith(".nay"))
    by = {}
    for n in yays:
        by.setdefault(section_of(n), ([], []))[0].append(n)
    for n in nays:
        by.setdefault(section_of(n), ([], []))[1].append(n)
    toc = "".join(f'<li><a href="#{a}">{esc(t)}</a></li>' for a, t, *_ in SECTIONS)
    toc += '<li><a href="#errors">Errors</a></li>'
    if "other" in by:
        toc += '<li><a href="#other">Other cases</a></li>'
    body = [f"<h1>YAY {VERSION}: the language</h1>",
            "<p>I explain YAY here by its test cases. Each section gives the "
            "rule from the grammar, then every corpus case that exercises it: the "
            "document and its value as the JavaScript port reads it, or the document "
            "and the error every port reports. The value of a case in the other "
            "ports is on each <a href=\"lib/\">library</a> page.</p>",
            '<p>Start with the whole language at a glance:</p>',
            yay_case("at-a-glance"),
            f'<ul class="toc">{toc}</ul>']
    for anchor, title, _p, headings, lead in SECTIONS:
        good, bad = by.get(anchor, ([], []))
        good = [n for n in good if n != "at-a-glance"]
        body.append(f'<h2 id="{anchor}">{esc(title)}</h2><p>{lead}</p>')
        body.append('<details><summary>The grammar</summary><div class="grammar">')
        for h in headings:
            body.append(f"<h4>{esc(h)}</h4>" + render_md(grammar_section(h)))
        body.append("</div></details>")
        if good:
            body.append(f"<h3>Valid ({len(good)})</h3>")
            body += [yay_case(n) for n in good]
        if bad:
            body.append(f"<h3>Invalid ({len(bad)})</h3>")
            body += [nay_case(n) for n in bad]
    body.append('<h2 id="errors">Errors</h2>'
                "<p>Every port reports the same message for an invalid document: what "
                "is wrong, then <code>at LINE:COLUMN of &lt;FILE&gt;</code>, counting both "
                "from 1. The ports agree on the text, which the "
                "<code>.error</code> file beside each <code>.nay</code> case holds; "
                "each section above lists its invalid cases. The exception "
                "types are on the <a href=\"lib/\">library</a> pages.</p>")
    if "other" in by:
        good, bad = by["other"]
        body.append('<h2 id="other">Other cases</h2>')
        body += [yay_case(n) for n in good] + [nay_case(n) for n in bad]
    write(out, "index.html", page("The language", 0, "ref", "\n".join(body)))


def gen_transcodes(out):
    toc = "".join(f'<li><a href="#{k}">{esc(t)}</a></li>' for k, t, *_ in TRANSCODES)
    body = [f"<h1>YAY {VERSION}: transcodes</h1>",
            "<p>The <code>yay</code> command reads and writes YAY as other formats. YSON and "
            "the language targets are on the <a href=\"../bin/rust/\">command-line page</a>; "
            "each group below is a corpus directory, case by case.</p>",
            f'<ul class="toc">{toc}</ul>']
    for key, title, sub, lead in TRANSCODES:
        files = listdir(sub)
        groups = {}
        for f in files:
            groups.setdefault(stem(f), []).append(f)
        body.append(f'<h2 id="{key}">{esc(title)}</h2><p>{lead}</p>'
                    f'<p class="dim">{len(groups)} cases in <code>test/{sub}/</code>.</p>')
        for g in sorted(groups):
            err = any(f.endswith(".error") for f in groups[g]) and not any(
                f.endswith((".yay", ".diag")) for f in groups[g])
            cls = "nay" if err else "yay"
            body.append(f'<div class="case {cls}" id="{key}-{esc(g)}"><div class="name">{esc(g)}</div>')
            for f in sorted(groups[g], key=lambda f: (f.endswith(".yay"), f)):
                body.append(f'<div class="label">{file_link(sub + "/" + f)}</div>' + show_file(sub + "/" + f))
            body.append("</div>")
    write(out, "transcodes/index.html", page("Transcodes", 1, "transcodes", "\n".join(body)))


# --- the API, read from the source ------------------------------------------

def decls(path, pattern, doc_prefixes, after_doc=False, block=None):
    """Declarations matching pattern in a source file, each with its doc comment.

    A declaration matching block (a type) is shown whole, to its closing brace."""
    lines = read(os.path.join(ROOT, path)).split("\n")
    found = []
    for n, line in enumerate(lines):
        if re.search(pattern, line):
            doc = []
            if after_doc:
                j = n + 1
                if j < len(lines) and '"""' in lines[j]:
                    while j < len(lines):
                        doc.append(lines[j])
                        if lines[j].count('"""') == 2 or (j > n + 1 and '"""' in lines[j]):
                            break
                        j += 1
            else:
                j = n - 1
                while j >= 0 and lines[j].strip().startswith(doc_prefixes):
                    doc.insert(0, lines[j])
                    j -= 1
            sig = [line]
            k = n
            if block and re.search(block, line):
                while k + 1 < len(lines) and not re.match(r"^\}", lines[k]):
                    k += 1
                    sig.append(lines[k])
                found.append((n + 1, "\n".join(doc + sig)))
                continue
            while not re.search(r"[{;:)]\s*$|=>|\)\s*\{|^\s*\(", lines[k]) and k + 1 < len(lines) and k < n + 6:
                k += 1
                sig.append(lines[k])
            parts = sig + doc if after_doc else doc + sig
            found.append((n + 1, "\n".join(parts).rstrip(" {")))
    return found


def js_exports():
    src = read(os.path.join(ROOT, "js/libyay/yay.js"))
    names = re.search(r"^export \{([^}]*)\}", src, re.M).group(1)
    return [n.strip() for n in names.split(",") if n.strip()]


API = {
    "js": ("js/libyay/yay.js", "npm install libyay",
           lambda: decls("js/libyay/yay.js",
                         r"^(function|class|const) (" + "|".join(js_exports()) + r")\b",
                         ("*", "/**", "*/"))),
    "python": ("python/libyay/", "pip install libyay",
               lambda: decls("python/libyay/parser.py", r"^def (loads|load)\(", ("#",), True)
               + decls("python/libyay/dumper.py", r"^def (dumps|dump)\(", ("#",), True)
               + decls("python/libyay/errors.py", r"^class ", ("#",), True)
               + decls("python/libyay/tagged.py", r"^class ", ("#",), True)
               + decls("python/libyay/reference.py", r"^class ", ("#",), True)),
    "rust": ("rust/libyay/src/", "cargo add libyay",
             lambda: decls("rust/libyay/src/lib.rs", r"^pub (fn|use|mod) ", ("///", "//!"))
             + decls("rust/libyay/src/value.rs", r"^pub enum Value", ("///",), block=r"\{$")
             + decls("rust/libyay/src/error.rs", r"^pub (struct|enum|type) ", ("///",), block=r"\{$")
             + decls("rust/libyay/src/encode.rs", r"^pub (fn|enum) ", ("///",), block=r"^pub enum .*\{$")),
    "go": ("go/yay.go", "go get github.com/kriskowal/yay/go",
           lambda: decls("go/yay.go", r"^(func|type) [A-Z]", ("//",), block=r"^type .*\{$")),
    "c": ("c/yay.h", "c/yay.c and c/yay.h, compiled into your program",
          lambda: decls("c/yay.h", r"^(typedef |[a-z_]+[ *]+yay_[a-z_]+\()", ("/*", "*", "//"),
                        block=r"^typedef (enum|struct)\s*(\w+\s*)?\{?$")),
    "java": ("java/src/main/java/com/kriskowal/yay/", "com.kriskowal:yay (Maven)",
             lambda: decls("java/src/main/java/com/kriskowal/yay/Yay.java", r"^ {0,4}public ", ("*", "/**", "//"))
             + decls("java/src/main/java/com/kriskowal/yay/Tagged.java", r"^    public |^public ", ("*", "/**", "//"))
             + decls("java/src/main/java/com/kriskowal/yay/Reference.java", r"^    public |^public ", ("*", "/**", "//"))
             + decls("java/src/main/java/com/kriskowal/yay/Symbol.java", r"^    public |^public ", ("*", "/**", "//"))
             + decls("java/src/main/java/com/kriskowal/yay/Undefined.java", r"^    public |^public ", ("*", "/**", "//"))),
    "scheme": ("scm/yay-parser.scm", "scm/yay-parser.scm, loaded in Guile 3",
               lambda: decls("scm/yay-parser.scm",
                             r"^\(define \(?(parse-yay|yay->scheme-string|yay-equal\?|yay-null\??|yay-undefined\??)[ )]"
                             r"|^\(define-record-type (tagged|reference)$", (";",))),
}


def gen_lib(out):
    rows = "".join(f'<tr><td><a href="{k}/">{n}</a></td><td><code>{esc(API[k][0])}</code></td>'
                   f'<td>{esc(API[k][1])}</td></tr>' for k, n, *_ in PORTS)
    body = [f"<h1>YAY {VERSION}: libraries</h1>",
            "<p>Seven ports read YAY. Each page lists the port's public API as its source "
            "declares it, then the value every corpus case reads as in that port, from the "
            "port's expected outputs under <code>test/</code>.</p>",
            f"<table><tr><th>Port</th><th>Source</th><th>Install</th></tr>{rows}</table>"]
    write(out, "lib/index.html", page("Libraries", 1, "lib", "\n".join(body)))
    yays = sorted(stem(n) for n in listdir("yay") if n.endswith(".yay"))
    nays = sorted(stem(n) for n in listdir("nay") if n.endswith(".nay"))
    for key, name, d, ext in PORTS:
        src, install, get = API[key]
        body = [f"<h1>YAY {VERSION} in {name}</h1>",
                f"<p>Source: <a href=\"{SOURCE_URL}{esc(src)}\"><code>{esc(src)}</code></a>. "
                f"Install: {esc(install)}.</p>",
                readme_lead(key),
                "<h2 id=\"api\">The API</h2><p>Each declaration as the source has it, with its "
                "doc comment.</p>"]
        for line, text in get():
            body.append(f"<pre><code>{esc(text)}</code></pre>")
        body.append(f'<h2 id="values">Values</h2><p>How each valid corpus case reads in {name}, '
                    f'from <code>test/{d}/</code>. The cases are grouped as in the '
                    f'<a href="../../#documents">language</a> reference.</p>')
        for anchor, title, *_ in SECTIONS + [("other", "Other cases", None, None, None)]:
            names = [n for n in yays if section_of(n) == anchor]
            if not names:
                continue
            body.append(f'<details><summary>{esc(title)} ({len(names)})</summary>')
            body += [yay_case(n, d, ext, f"{name} value") for n in names]
            body.append("</details>")
        extra = sorted(f for f in listdir(d) if stem(f) not in yays)
        if extra:
            body.append('<h3>Other expected outputs</h3>')
            for f in extra:
                body.append(f'<div class="label">{file_link(d + "/" + f)}</div>' + show_file(d + "/" + f))
        body.append('<h2 id="errors">Errors</h2><p>An invalid document raises the error the '
                    'API above declares, with the message in the <code>.error</code> file. '
                    f'All {len(nays)} invalid cases are in the <a href="../../#errors">language</a> '
                    'reference; for example:</p>')
        body += [nay_case(n) for n in nays[:3]]
        write(out, f"lib/{key}/index.html", page(f"{name} library", 2, "lib", "\n".join(body)))


README_DIRS = {"js": "js/libyay", "python": "python", "rust": "rust/libyay", "go": "go",
               "c": "c", "java": "java", "scheme": "scm"}


def readme_lead(key):
    """The port README's first paragraph, which says what the port is."""
    text = read(os.path.join(ROOT, README_DIRS[key], "README.md")) or ""
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    for p in paras:
        if not p.startswith(("#", "[", "!", "<", "```", "|")):
            return render_md(p)
    return ""


# --- the command line, captured by running it --------------------------------

CLI_RUNS = [
    ("Version", ["--version"]),
    ("Reformat loose YAY (MEH, the default reading)", ["test/meh/block-string-separator.spaced.meh"]),
    ("Strict YAY to JSON", ["-f", "yay", "-t", "json", "test/yay/string-inline-doublequote-basic.yay"]),
    ("JSON cannot hold bytes", ["-f", "yay", "-t", "json", "test/yay/bytearray-inline-even.yay"]),
    ("JSON cannot hold an integer, even 1", ["-f", "yay", "-t", "json", "test/yay/bigint-one.yay"]),
    ("Strict YAY to YSON (JSON with YAY's extra types)", ["-f", "yay", "-t", "yson", "test/yay/at-a-glance.yay"]),
    ("Tagged values in YSON", ["-f", "yay", "-t", "yson", "test/yay/tagged-inline-on-every-kind.yay"]),
    ("References in YSON", ["-f", "yay", "-t", "yson", "test/yay/reference-inline-object.yay"]),
    ("JSON to YAY", ["-f", "json", "-t", "yay", "test/json/number-float-exponent.json"]),
    ("YAY to YAML", ["-f", "yay", "-t", "yaml", "test/yay/object-multiline.yay"]),
    ("YAY to TOML", ["-f", "yay", "-t", "toml", "test/yay/object-multiline.yay"]),
    ("TOML cannot hold a top-level array", ["-f", "yay", "-t", "toml", "test/yay/array-multiline.yay"]),
    ("TOML to YAY", ["-f", "toml", "-t", "yay", "test/from-toml/arrays.toml"]),
    ("YAML to YAY", ["-f", "yaml", "-t", "yay", "test/from-yaml/anchors.yaml"]),
    ("CBOR in diagnostic notation", ["-f", "cbor", "-t", "diag", "test/from-cbor/scalars.cbor"]),
    ("YAY to diagnostic notation", ["-f", "yay", "-t", "diag", "test/yay/bytearray-inline-even.yay"]),
    ("Invalid CBOR", ["-f", "cbor", "-t", "yay", "test/from-cbor/invalid-truncated.cbor"]),
    ("Markdown with front matter to YAY", ["-f", "md", "-t", "yay", "test/from-md/front-matter.md"]),
    ("YAY to Markdown", ["-f", "yay", "-t", "md", "test/to-md/blank-lines.yay"]),
    ("YAY as JavaScript", ["-f", "yay", "-t", "js", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as Go", ["-f", "yay", "-t", "go", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as Python", ["-f", "yay", "-t", "python", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as Rust", ["-f", "yay", "-t", "rust", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as C", ["-f", "yay", "-t", "c", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as Java", ["-f", "yay", "-t", "java", "test/yay/bytearray-block-basic.yay"]),
    ("YAY as Scheme", ["-f", "yay", "-t", "scheme", "test/yay/bytearray-block-basic.yay"]),
    ("Check a valid document", ["--check", "test/yay/object-multiline.yay"]),
    ("Check an invalid document: the error and exit status 1", ["--check", "test/nay/array-as-key.nay"]),
    ("The same document is close enough for MEH", ["test/nay/array-as-key.nay"]),
    ("Check that a document is already formatted", ["--check", "-t", "yay", "test/meh/block-string-separator.spaced.meh"]),
    ("SHON: an object from arguments", ["-t", "yson", "[", "--name", "hello", "--count", "42", "]"]),
    ("SHON: bytes", ["-t", "yson", "-x", "cafe"]),
    ("An unknown format: exit status 1", ["-t", "xml", "test/yay/null-literal.yay"]),
]


def run_cli(yay_bin, args):
    p = subprocess.run([yay_bin] + args, cwd=ROOT, capture_output=True, timeout=30,
                       env={"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"})
    out = p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")
    return out, p.returncode


def gen_bin(out, yay_bin):
    body = [f"<h1>YAY {VERSION}: command-line tools</h1>",
            "<p>One port ships a command-line tool: Rust's <code>binyay</code>, the "
            "<code>yay</code> command. The npm package <code>binyay</code> installs "
            "the same native binary, and Homebrew installs it too. The JavaScript, "
            "Python, Go, C, Java and Scheme ports are libraries and have no "
            "command-line tool of their own, so they have no page here.</p>",
            "<table><tr><th>Port</th><th>Command-line tool</th></tr>"]
    for key, name, *_ in PORTS:
        cell = '<a href="rust/"><code>yay</code> (binyay)</a>' if key == "rust" else (
            "none; <code>npm install -g binyay</code> installs the Rust tool" if key == "js" else "none")
        body.append(f"<tr><td>{name}</td><td>{cell}</td></tr>")
    body.append("</table>")
    write(out, "bin/index.html", page("Command-line tools", 1, "bin", "\n".join(body)))

    help_text, _ = run_cli(yay_bin, ["--help"])
    body = [f"<h1><code>yay</code>, the YAY {VERSION} command</h1>",
            f"<p>Source: <a href=\"{SOURCE_URL}rust/binyay/\"><code>rust/binyay/</code></a>. "
            "Install with <code>cargo install binyay</code>, <code>npm install -g binyay</code> "
            "or <code>brew install kriskowal/tap/yay</code>.</p>",
            "<h2 id=\"help\">Usage</h2><p>The tool's own help, <code>yay --help</code>:</p>",
            f"<pre><code>{esc(help_text)}</code></pre>",
            "<h2 id=\"exit\">Exit status</h2><p>0 on success; 1 on any failure: the input is invalid, "
            "a check fails, a conversion is impossible or the command line itself is "
            "wrong. Errors go to standard error. The runs below show each.</p>",
            "<h2 id=\"runs\">Examples</h2><p>Each command below was run from the root of the "
            "YAY repository against a file of the test corpus, and its output (standard output, "
            "then standard error) captured as it is.</p>"]
    for title, args in CLI_RUNS:
        output, status = run_cli(yay_bin, args)
        cites = " ".join(file_link(a[5:]) for a in args if a.startswith("test/"))
        cmd = "yay " + " ".join(a if re.fullmatch(r"[-\w./=]+", a) else f"'{a}'" for a in args)
        body.append(f'<h3>{esc(title)}</h3><div class="label">{cites}</div>'
                    f"<pre><code>$ {esc(cmd)}\n{esc(output)}</code></pre>"
                    f'<p class="dim">exit status {status}</p>')
    write(out, "bin/rust/index.html", page("yay command", 2, "bin", "\n".join(body)))


def write(out, rel, text):
    path = os.path.join(out, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


# --- checks -----------------------------------------------------------------

def check(out):
    pages = []
    for d, _dirs, files in os.walk(out):
        pages += [os.path.join(d, f) for f in files if f.endswith(".html")]
    cited = set()
    problems = []
    for p in pages:
        text = read(p)
        cited |= set(re.findall(r'data-case="test/([^"]+)"', text))
        ids = set(re.findall(r'id="([^"]+)"', text))
        for href in re.findall(r'href="([^"]+)"', text):
            if re.match(r"https?:|/yay/$", href):
                continue
            target, _, frag = href.partition("#")
            if href.startswith("#"):
                if frag not in ids:
                    problems.append(f"{p}: no anchor #{frag}")
                continue
            dest = os.path.normpath(os.path.join(os.path.dirname(p), target))
            if os.path.isdir(dest):
                dest = os.path.join(dest, "index.html")
            if not os.path.exists(dest):
                problems.append(f"{p}: broken link {href}")
            elif frag and f'id="{frag}"' not in read(dest):
                problems.append(f"{p}: no anchor {href}")
    omitted = {}
    if os.path.exists(OMIT_FILE):
        for line in read(OMIT_FILE).split("\n"):
            if line.strip() and not line.startswith("#"):
                path, _, why = line.partition(" ")
                omitted[path] = why.strip()
    corpus = set()
    for d, _dirs, files in os.walk(TEST):
        corpus |= {os.path.relpath(os.path.join(d, f), TEST) for f in files}
    for f in sorted(corpus - cited - set(omitted)):
        problems.append(f"corpus file not cited or omitted: test/{f}")
    for f in sorted(set(omitted) & cited):
        problems.append(f"listed as omitted but cited: test/{f}")
    for f in sorted(set(omitted) - corpus):
        problems.append(f"listed as omitted but not in the corpus: test/{f}")
    for p in problems:
        print(p, file=sys.stderr)
    print(f"{len(pages)} pages; {len(corpus)} corpus files: "
          f"{len(corpus & cited)} cited, {len(set(omitted) & corpus)} omitted; "
          f"{len(problems)} problems")
    return 1 if problems else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out")
    ap.add_argument("--check")
    ap.add_argument("--yay-bin", default=os.path.join(ROOT, "rust/target/release/yay"))
    a = ap.parse_args()
    if a.check:
        sys.exit(check(a.check))
    if not a.out:
        ap.error("--out or --check is required")
    yay_bin = os.path.abspath(a.yay_bin)
    gen_language(a.out)
    gen_transcodes(a.out)
    gen_lib(a.out)
    gen_bin(a.out, yay_bin)


if __name__ == "__main__":
    main()
