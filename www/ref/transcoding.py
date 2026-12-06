"""Generate the YAY 3.0.0 transcoding narrative and exhaustive transcoding cases.

Imported by www/ref/gen.py. Every example cites corpus files under test/ or runs
the built binyay binary (`--yay-bin`), asserting exit codes, byte-exact outputs,
and round-trips so that documentation cannot drift from the codecs.
"""

import math
import os
import subprocess
import struct

NL = chr(10)
CR = chr(13)
TAB = chr(9)
BS = chr(92)
DQ = chr(34)

ROLE_LABEL = {
    "head": "HEAD",
    "len": "LEN",
    "tag": "TAG",
    "data": "DATA",
}


def _fmt_float(f):
    if math.isnan(f):
        return "NaN"
    if math.isinf(f):
        return "Infinity" if f > 0 else "-Infinity"
    if f == 0.0 and math.copysign(1.0, f) < 0:
        return "-0.0"
    return repr(f)


def _short_str(s, limit=24):
    escaped = (
        s.replace(BS, BS + BS)
        .replace(DQ, BS + DQ)
        .replace(NL, BS + "n")
        .replace(CR, BS + "r")
        .replace(TAB, BS + "t")
    )
    q = DQ + escaped + DQ
    if len(q) > limit:
        return q[: limit - 4] + "…" + DQ
    return q


def _short_int(n, limit=22):
    s = str(n)
    if len(s) > limit:
        return s[:10] + "…" + s[-8:]
    return s


def annotate_cbor(data):
    """Partition CBOR bytes into ('head'|'len'|'tag'|'data', raw_bytes, gloss) spans."""
    spans = []
    n = len(data)
    pos = 0

    def parse_item(active_tag=None):
        nonlocal pos
        if pos >= n:
            return
        ib = data[pos]
        major = ib >> 5
        ai = ib & 0x1F

        def read_arg(ai_val):
            nonlocal pos
            if ai_val < 24:
                return ai_val, b"", True
            if ai_val in (24, 25, 26, 27):
                nb = 1 << (ai_val - 24)
                avail = min(nb, n - pos)
                raw = data[pos : pos + avail]
                pos += avail
                if avail < nb:
                    return None, raw, False
                return int.from_bytes(raw, "big"), raw, True
            return None, b"", False

        if major in (0, 1):
            label = "uint" if major == 0 else "nint"
            head_b = data[pos : pos + 1]
            pos += 1
            if ai < 24:
                val = ai if major == 0 else -1 - ai
                spans.append(("head", head_b, f"{label}({val})"))
            elif ai in (24, 25, 26, 27):
                nb = 1 << (ai - 24)
                spans.append(("head", head_b, f"{label}({nb} B)"))
                arg, raw, ok = read_arg(ai)
                if raw:
                    if ok:
                        val = arg if major == 0 else -1 - arg
                        spans.append(("data", raw, _short_int(val)))
                    else:
                        spans.append(("data", raw, "truncated"))
            else:
                spans.append(("head", head_b, f"{label}(invalid {ai})"))

        elif major in (2, 3):
            kname = "bytes" if major == 2 else "text"
            head_b = data[pos : pos + 1]
            pos += 1
            if ai == 31:
                spans.append(("head", head_b, f"{kname}(*)"))
                while pos < n:
                    if data[pos] == 0xFF:
                        spans.append(("head", data[pos : pos + 1], "break"))
                        pos += 1
                        break
                    parse_item()
                return
            if ai < 24:
                spans.append(("head", head_b, f"{kname}({ai} B)"))
                length, ok = ai, True
            elif ai in (24, 25, 26, 27):
                nb = 1 << (ai - 24)
                spans.append(("head", head_b, f"{kname}({nb} B len)"))
                length, raw_len, ok = read_arg(ai)
                if raw_len:
                    spans.append(("len", raw_len, f"{length} B" if ok else "truncated len"))
                if not ok:
                    return
            else:
                spans.append(("head", head_b, f"{kname}(invalid {ai})"))
                return

            avail = min(length, n - pos)
            payload = data[pos : pos + avail]
            pos += avail
            if payload:
                if avail < length:
                    gloss = f"truncated ({avail}/{length} B)"
                elif major == 2 and active_tag in (2, 3):
                    mag = int.from_bytes(payload, "big")
                    val = mag if active_tag == 2 else -1 - mag
                    gloss = f"bignum {_short_int(val)}"
                elif major == 2:
                    gloss = f"{len(payload)} B" if len(payload) > 4 else "h'" + payload.hex() + "'"
                else:
                    try:
                        txt = payload.decode("utf-8")
                        gloss = _short_str(txt)
                    except UnicodeDecodeError:
                        gloss = "invalid UTF-8"
                spans.append(("data", payload, gloss))

        elif major in (4, 5):
            kname = "array" if major == 4 else "map"
            head_b = data[pos : pos + 1]
            pos += 1
            if ai == 31:
                spans.append(("head", head_b, f"{kname}(*)"))
                while pos < n:
                    if data[pos] == 0xFF:
                        spans.append(("head", data[pos : pos + 1], "break"))
                        pos += 1
                        break
                    parse_item()
                    if major == 5 and pos < n:
                        parse_item()
                return
            if ai < 24:
                unit = ("item" if ai == 1 else "items") if major == 4 else ("pair" if ai == 1 else "pairs")
                spans.append(("head", head_b, f"{kname}({ai} {unit})"))
                count, ok = ai, True
            elif ai in (24, 25, 26, 27):
                nb = 1 << (ai - 24)
                spans.append(("head", head_b, f"{kname}({nb} B len)"))
                count, raw_len, ok = read_arg(ai)
                if raw_len:
                    unit = ("item" if count == 1 else "items") if major == 4 else ("pair" if count == 1 else "pairs")
                    spans.append(("len", raw_len, f"{count} {unit}" if ok else "truncated len"))
                if not ok:
                    return
            else:
                spans.append(("head", head_b, f"{kname}(invalid {ai})"))
                return
            total = count if major == 4 else count * 2
            for _ in range(total):
                if pos >= n:
                    break
                parse_item()

        elif major == 6:
            start = pos
            pos += 1
            tag_num, _raw, ok = read_arg(ai)
            tag_bytes = data[start:pos]
            if not ok:
                spans.append(("tag", tag_bytes, "tag(truncated)"))
                return
            known = {2: "tag(2): +bignum", 3: "tag(3): -bignum", 280: "tag(280): symbol"}
            spans.append(("tag", tag_bytes, known.get(tag_num, f"tag({tag_num})")))
            parse_item(active_tag=tag_num)

        elif major == 7:
            head_b = data[pos : pos + 1]
            pos += 1
            simples = {20: "false", 21: "true", 22: "null", 23: "undefined", 31: "break"}
            if ai in simples:
                spans.append(("head", head_b, simples[ai]))
            elif ai < 20:
                spans.append(("head", head_b, f"simple({ai})"))
            elif ai == 24:
                spans.append(("head", head_b, "simple(1 B)"))
                arg, raw, ok = read_arg(24)
                if raw:
                    spans.append(("data", raw, f"simple({arg})" if ok else "truncated"))
            elif ai in (25, 26, 27):
                bits = {25: (2, ">e", "float16"), 26: (4, ">f", "float32"), 27: (8, ">d", "float64")}
                nb, fmt, fname = bits[ai]
                spans.append(("head", head_b, fname))
                avail = min(nb, n - pos)
                raw = data[pos : pos + avail]
                pos += avail
                if raw:
                    if avail == nb:
                        val = struct.unpack(fmt, raw)[0]
                        spans.append(("data", raw, _fmt_float(val)))
                    else:
                        spans.append(("data", raw, "truncated float"))
            else:
                spans.append(("head", head_b, f"simple(invalid {ai})"))

    while pos < n:
        before = pos
        parse_item()
        if pos == before:
            spans.append(("data", data[pos:], "trailing"))
            break

    reconstructed = b"".join(raw for _k, raw, _g in spans)
    if reconstructed != data:
        raise AssertionError(f"CBOR annotation byte mismatch: {reconstructed.hex()} != {data.hex()}")
    return spans


def render_cbor_bytes(data, esc):
    """Render annotated CBOR bytes with four colors, distinct borders, role badges, and glosses."""
    spans = annotate_cbor(data)
    chips = []
    for role, raw, gloss in spans:
        hx = " ".join(f"{b:02x}" for b in raw)
        badge = ROLE_LABEL[role]
        chips.append(
            f'<span class="cb cb-{role}">'
            f'<span class="cb-role">{badge}</span>'
            f'<code class="cb-hex">{hx}</code>'
            f'<span class="cb-gloss">{esc(gloss)}</span>'
            f"</span>"
        )
    return f'<div class="cbor-bytes" role="group" aria-label="Annotated CBOR bytes">{"".join(chips)}</div>'


def render_cbor_legend(esc):
    items = [
        (
            "head",
            "fb",
            "float64",
            "Initial byte: major type (high 3 bits) and 5-bit info, immediate small integers (00–17, 20–37), simple values (f4–f7), float headers (f9–fb), stream openers (5f–bf), or break (ff). Solid border.",
        ),
        (
            "len",
            "1a",
            "26 B",
            "Extended length or item count (1, 2, 4, or 8 bytes following info 24–27) for byte strings, text strings, arrays, and maps. Dashed border.",
        ),
        (
            "tag",
            "d9 01 18",
            "tag(280): symbol",
            "Semantic tag wrapper (major type 6 header and tag number: c2 +bignum, c3 -bignum, d9 01 18 symbol, or rejected numeric tags). Double border.",
        ),
        (
            "data",
            "ca fe",
            "h'cafe'",
            "Payload octets: extended integer bytes, IEEE 754 float octets, byte-string octets, bignum magnitude bytes, and UTF-8 text octets. Dotted border.",
        ),
    ]
    cards = []
    for role, hx, gloss, desc in items:
        badge = ROLE_LABEL[role]
        cards.append(
            f'<div class="cbor-legend-item">'
            f'<span class="cb cb-{role}">'
            f'<span class="cb-role">{badge}</span>'
            f'<code class="cb-hex">{hx}</code>'
            f'<span class="cb-gloss">{esc(gloss)}</span>'
            f"</span>"
            f'<p class="cbor-legend-desc">{esc(desc)}</p>'
            f"</div>"
        )
    return (
        '<div class="cbor-legend" id="cbor-legend" role="note" aria-label="CBOR byte annotation legend">'
        '<p class="cbor-legend-title">Reading annotated CBOR bytes (accessible by role badge, border pattern, and color)</p>'
        f'<div class="cbor-legend-grid">{"".join(cards)}</div>'
        "</div>"
    )


def show_corpus_file(test_dir, rel, read_fn, visible_fn, esc):
    path = os.path.join(test_dir, rel)
    if rel.endswith(".cbor"):
        with open(path, "rb") as f:
            return render_cbor_bytes(f.read(), esc)
    text = read_fn(path)
    if text is None:
        with open(path, "rb") as f:
            raw = f.read()
        lines = [" ".join(f"{b:02x}" for b in raw[i : i + 16]) for i in range(0, len(raw), 16)]
        return f"<pre><code>{esc(NL.join(lines))}</code></pre>"
    return f"<pre><code>{visible_fn(text)}</code></pre>"


def render_case_card(test_dir, case_id, title, rels, yay_ok, file_link_fn, read_fn, visible_fn, esc, pair=False):
    cls = "yay" if yay_ok else "nay"
    id_attr = f' id="{esc(case_id)}"' if case_id else ""
    out = [f'<div class="case {cls}"{id_attr}><div class="name">{esc(title)}</div>']
    if pair and len(rels) == 2:
        left, right = rels
        out.append(
            '<div class="pair">'
            f'<div><div class="label">{file_link_fn(left)}</div>{show_corpus_file(test_dir, left, read_fn, visible_fn, esc)}</div>'
            f'<div><div class="label">{file_link_fn(right)}</div>{show_corpus_file(test_dir, right, read_fn, visible_fn, esc)}</div>'
            "</div>"
        )
    else:
        for rel in rels:
            out.append(
                f'<div class="label">{file_link_fn(rel)}</div>'
                + show_corpus_file(test_dir, rel, read_fn, visible_fn, esc)
            )
    out.append("</div>")
    return "".join(out)


def render_all_transcode_cases(g, test_dir, visible_fn, block_fn, link_fn):
    """Render all 12 exhaustive transcoding corpus directories for All cases."""
    esc = g.esc
    out = [
        f"## Transcoding cases{NL}",
        f"Every transcoding corpus file across the twelve `test/` transcoding directories, grouped by format and direction. "
        f"The feature-by-feature guide organized by language pair and data-model order is in [Transcoding]({link_fn('transcoding/')}); "
        f"annotated CBOR byte spans follow the [four-part byte legend]({link_fn('transcoding/', 'cbor-legend')}).{NL}",
    ]
    for key, title, sub, lead in g.TRANSCODES:
        files = g.listdir(sub)
        groups = {}
        for f in files:
            groups.setdefault(g.stem(f), []).append(f)
        out.append(block_fn(f'<span id="transcoding-{esc(key)}"></span>') + NL)
        cards = [
            f'<h3 id="{esc(key)}">{esc(title)}</h3>'
            f"<p>{lead}</p>"
            f'<p class="dim">{len(groups)} cases in <code>test/{esc(sub)}/</code>.</p>'
        ]
        for stem in sorted(groups):
            err = any(f.endswith(".error") for f in groups[stem])
            if sub == "to-md":
                ordered = sorted(groups[stem], key=lambda fn: (not fn.endswith(".yay"), fn))
            else:
                ordered = sorted(groups[stem], key=lambda fn: (fn.endswith(".yay"), fn.endswith(".error"), fn))
            rels = [f"{sub}/{fn}" for fn in ordered]
            cards.append(
                render_case_card(
                    test_dir,
                    f"{key}-{stem}",
                    stem,
                    rels,
                    not err,
                    g.file_link,
                    g.read,
                    visible_fn,
                    esc,
                    pair=(len(rels) == 2),
                )
            )
        out.append(block_fn("".join(cards)) + NL)
    return NL.join(out)


class _Runner:
    """Runs binyay against representative inputs and corpus fixtures, asserting outcomes."""

    def __init__(self, yay_bin, g, test_dir, visible_fn, block_fn):
        self.yay_bin = yay_bin
        self.g = g
        self.esc = g.esc
        self.test_dir = test_dir
        self.visible = visible_fn
        self.block = block_fn
        self.seen_ids = set()

    def _claim_id(self, cid):
        if not cid or cid in self.seen_ids:
            return None
        self.seen_ids.add(cid)
        return cid

    def exec_yay(self, args, inp):
        raw_in = inp.encode("utf-8") if isinstance(inp, str) else inp
        p = subprocess.run([self.yay_bin] + list(args), input=raw_in, capture_output=True)
        return p.returncode, p.stdout, p.stderr.decode("utf-8", errors="replace")

    def checked_card(
        self,
        case_id,
        title,
        from_fmt,
        to_fmt,
        inp,
        from_label,
        to_label,
        expect_ok=True,
        roundtrip=False,
        extra_args=(),
        cite_rel=None,
    ):
        cid = self._claim_id(case_id)
        args = ["-f", from_fmt, "-t", to_fmt] + list(extra_args)
        inp_data = (inp if inp.endswith(NL) else inp + NL) if isinstance(inp, str) else inp
        rc, out_b, err_s = self.exec_yay(args, inp_data)
        if expect_ok and rc != 0:
            raise AssertionError(f"Expected {args} on {title!r} to succeed, got rc={rc}: {err_s}")
        if not expect_ok and rc == 0:
            raise AssertionError(f"Expected {args} on {title!r} to fail, got rc=0: {out_b!r}")

        if expect_ok and roundtrip:
            rc_back, back_b, back_err = self.exec_yay(["-f", to_fmt, "-t", "yay"], out_b)
            if rc_back != 0:
                raise AssertionError(f"Round-trip failed for {title!r}: {back_err}")
            rc_re, re_b, re_err = self.exec_yay(["-f", "yay", "-t", to_fmt], back_b)
            if rc_re != 0 or re_b != out_b:
                raise AssertionError(
                    f"Round-trip value mismatch for {title!r}: {re_b!r} != {out_b!r} ({re_err})"
                )

        left_html = (
            render_cbor_bytes(inp_data, self.esc)
            if from_fmt == "cbor"
            else f"<pre><code>{self.visible(inp_data if isinstance(inp_data, str) else inp_data.decode('utf-8'))}</code></pre>"
        )
        if expect_ok:
            if to_fmt == "cbor":
                rc_d, diag_b, _ = self.exec_yay(["-f", "cbor", "-t", "diag"], out_b)
                if rc_d != 0:
                    raise AssertionError(f"CBOR diagnostic failed for {title!r}")
                right_html = (
                    render_cbor_bytes(out_b, self.esc)
                    + '<div class="label">Diagnostic notation (<code>yay -t diag</code>)</div>'
                    + f"<pre><code>{self.visible(diag_b.decode('utf-8'))}</code></pre>"
                )
            else:
                right_html = f"<pre><code>{self.visible(out_b.decode('utf-8'))}</code></pre>"
        else:
            right_html = f'<pre><code class="ctl">{self.esc(err_s)}</code></pre>'

        cls = "yay" if expect_ok else "nay"
        id_attr = f' id="{self.esc(cid)}"' if cid else ""
        left_lbl = self.g.file_link(cite_rel) if cite_rel else self.esc(from_label)
        html = (
            f'<div class="case {cls}"{id_attr}><div class="name">{self.esc(title)}</div>'
            f'<div class="pair">'
            f'<div><div class="label">{left_lbl}</div>{left_html}</div>'
            f'<div><div class="label">{self.esc(to_label)}</div>{right_html}</div>'
            f"</div></div>"
        )
        return self.block(html)

    def corpus_yay_to_target(self, key, sub, stem, to_fmt, title=None):
        """Show test/yay/<stem>.yay beside test/<sub>/<stem>.* and assert codec agreement."""
        cid = self._claim_id(f"{key}-{stem}")
        yay_rel = f"yay/{stem}.yay"
        yay_path = os.path.join(self.test_dir, yay_rel)
        with open(yay_path, "rb") as f:
            yay_bytes = f.read()

        sub_files = sorted(f for f in self.g.listdir(sub) if self.g.stem(f) == stem)
        if not sub_files:
            raise AssertionError(f"No files for stem {stem!r} in test/{sub}/")
        err_files = [f for f in sub_files if f.endswith(".error")]
        expect_ok = not err_files

        rc, out_b, _err_s = self.exec_yay(["-f", "yay", "-t", to_fmt], yay_bytes)
        if expect_ok and rc != 0:
            raise AssertionError(f"Codec failed on corpus {yay_rel} -> {to_fmt}: rc={rc}")
        if not expect_ok and rc == 0:
            raise AssertionError(f"Codec unexpectedly succeeded on error case {sub}/{stem}")

        if expect_ok and to_fmt == "cbor":
            cbor_path = os.path.join(self.test_dir, sub, f"{stem}.cbor")
            with open(cbor_path, "rb") as f:
                expected_cbor = f.read()
            if out_b != expected_cbor:
                raise AssertionError(f"CBOR mismatch on {stem}: {out_b.hex()} != {expected_cbor.hex()}")
            diag_path = os.path.join(self.test_dir, sub, f"{stem}.diag")
            rc_d, diag_b, _ = self.exec_yay(["-f", "cbor", "-t", "diag"], out_b)
            with open(diag_path, "rb") as f:
                if rc_d != 0 or diag_b != f.read():
                    raise AssertionError(f"CBOR diag mismatch on {stem}")
        elif expect_ok and to_fmt in ("json", "yaml", "toml"):
            target_path = os.path.join(self.test_dir, sub, f"{stem}.{to_fmt}")
            with open(target_path, "rb") as f:
                if out_b != f.read():
                    raise AssertionError(f"{to_fmt.upper()} mismatch on {stem}")

        right_parts = []
        for fn in sub_files:
            rel = f"{sub}/{fn}"
            right_parts.append(
                f'<div class="label">{self.g.file_link(rel)}</div>'
                + show_corpus_file(self.test_dir, rel, self.g.read, self.visible, self.esc)
            )
        cls = "yay" if expect_ok else "nay"
        id_attr = f' id="{self.esc(cid)}"' if cid else ""
        card = (
            f'<div class="case {cls}"{id_attr}><div class="name">{self.esc(title or stem)}</div>'
            f'<div class="pair">'
            f'<div><div class="label">{self.g.file_link(yay_rel)}</div>'
            f"{show_corpus_file(self.test_dir, yay_rel, self.g.read, self.visible, self.esc)}</div>"
            f'<div>{"".join(right_parts)}</div>'
            f"</div></div>"
        )
        return self.block(card)

    def corpus_yay_refusal(self, case_id, title, yay_stem, to_fmt):
        """Cite test/yay/<yay_stem>.yay and verify that yay -t <to_fmt> refuses it."""
        cid = self._claim_id(case_id)
        yay_rel = f"yay/{yay_stem}.yay"
        with open(os.path.join(self.test_dir, yay_rel), "rb") as f:
            yay_bytes = f.read()
        rc, _out_b, err_s = self.exec_yay(["-f", "yay", "-t", to_fmt], yay_bytes)
        if rc == 0:
            raise AssertionError(f"Expected {yay_rel} -> {to_fmt} to fail, got rc=0")
        id_attr = f' id="{self.esc(cid)}"' if cid else ""
        card = (
            f'<div class="case nay"{id_attr}><div class="name">{self.esc(title)}</div>'
            f'<div class="pair">'
            f'<div><div class="label">{self.g.file_link(yay_rel)}</div>'
            f"{show_corpus_file(self.test_dir, yay_rel, self.g.read, self.visible, self.esc)}</div>"
            f'<div><div class="label">Refused by <code>yay -t {self.esc(to_fmt)}</code> (exit status {rc})</div>'
            f'<pre><code class="ctl">{self.esc(err_s)}</code></pre></div>'
            f"</div></div>"
        )
        return self.block(card)

    def corpus_group_card(self, key, sub, stem, title=None, check_from_fmt=None, check_to_fmt="yay"):
        """Render a corpus stem from test/<sub>/ and optionally assert live codec behavior."""
        cid = self._claim_id(f"{key}-{stem}")
        raw_files = [f for f in self.g.listdir(sub) if self.g.stem(f) == stem]
        if not raw_files:
            raise AssertionError(f"Missing stem {stem!r} in test/{sub}/")
        if sub == "to-md":
            files = sorted(raw_files, key=lambda fn: (not fn.endswith(".yay"), fn))
        else:
            files = sorted(raw_files, key=lambda fn: (fn.endswith(".yay"), fn.endswith(".error"), fn))
        err = any(f.endswith(".error") for f in files)
        if check_from_fmt:
            src_candidates = [
                f
                for f in files
                if not f.endswith((".yay", ".diag", ".error"))
                or (sub in ("nmd", "md") and f.endswith(".md"))
                or (sub == "to-md" and f.endswith(".yay"))
            ]
            if sub == "md":
                src_candidates = [f for f in files if f != f"{stem}.md"]
            if src_candidates:
                src_path = os.path.join(self.test_dir, sub, src_candidates[0])
                with open(src_path, "rb") as f:
                    raw = f.read()
                rc, out_b, _err_s = self.exec_yay(["-f", check_from_fmt, "-t", check_to_fmt], raw)
                expect_ok = not err and sub != "nmd"
                if expect_ok and rc != 0:
                    raise AssertionError(f"Expected {sub}/{src_candidates[0]} ({check_from_fmt}->{check_to_fmt}) ok, got rc={rc}")
                if not expect_ok and rc == 0:
                    raise AssertionError(f"Expected {sub}/{src_candidates[0]} ({check_from_fmt}->{check_to_fmt}) err, got rc=0")
                if expect_ok and f"{stem}.{check_to_fmt}" in files:
                    exp_path = os.path.join(self.test_dir, sub, f"{stem}.{check_to_fmt}")
                    with open(exp_path, "rb") as f:
                        if out_b != f.read():
                            raise AssertionError(f"Output mismatch on {sub}/{stem}")

        if sub == "nmd":
            md_rel = f"nmd/{stem}.md"
            with open(os.path.join(self.test_dir, md_rel), "rb") as f:
                raw = f.read()
            rc, _out_b, err_s = self.exec_yay(["-f", "yd", "-t", "yay"], raw)
            if rc == 0:
                raise AssertionError(f"Expected Yaydown (-f yd) to refuse {md_rel}")
            id_attr = f' id="{self.esc(cid)}"' if cid else ""
            card = (
                f'<div class="case nay"{id_attr}><div class="name">{self.esc(title or stem)}</div>'
                f'<div class="pair">'
                f'<div><div class="label">{self.g.file_link(md_rel)}</div>'
                f"{show_corpus_file(self.test_dir, md_rel, self.g.read, self.visible, self.esc)}</div>"
                f'<div><div class="label">Refused by strict Yaydown (<code>yay -f yd</code>, exit status {rc})</div>'
                f'<pre><code class="ctl">{self.esc(err_s)}</code></pre></div>'
                f"</div></div>"
            )
            return self.block(card)

        rels = [f"{sub}/{fn}" for fn in files]
        return self.block(
            render_case_card(
                self.test_dir,
                cid,
                title or stem,
                rels,
                not err,
                self.g.file_link,
                self.g.read,
                self.visible,
                self.esc,
                pair=(len(rels) == 2),
            )
        )

    def cli_command(self, display_cmd, args, stdin_data, expect_rc=0, cites=()):
        """Execute binyay and render a verified CLI transcript card."""
        rc, out_b, err_s = self.exec_yay(args, stdin_data)
        if rc != expect_rc:
            raise AssertionError(f"CLI command {display_cmd!r} expected rc={expect_rc}, got rc={rc}: {err_s}")
        out_txt = out_b.decode("utf-8", errors="replace").rstrip(NL)
        shown = f"$ {self.esc(display_cmd)}"
        if out_txt:
            shown += NL + self.esc(out_txt)
        if err_s:
            shown += NL + f'<span class="err">{self.esc(err_s)}</span>'
        cite_html = (
            f'<div class="label">{", ".join(self.g.file_link(c) for c in cites)}</div>' if cites else ""
        )
        return self.block(
            f'<div class="run">{cite_html}<pre><code>{shown}</code></pre>'
            f'<div class="label status">exit status {rc}</div></div>'
        )


def render_transcoding_narrative(g, test_dir, yay_bin, visible_fn, block_fn, link_fn):
    """Build the complete, codec-checked transcoding narrative page."""
    r = _Runner(yay_bin, g, test_dir, visible_fn, block_fn)
    esc = g.esc
    nl_lit = BS + "n"
    triple_dq = DQ * 3

    rows = [
        ("undefined", "1. Undefined", '<code>"#undefined"</code>', '<code>"#undefined"</code> out; string in', "Simple 23 (<code>f7</code>)", "Refused", "Refused", "In front matter"),
        ("null", "2. Null", "<code>null</code>", "<code>null</code>", "Simple 22 (<code>f6</code>)", "<code>null</code>", "Refused", "In front matter"),
        ("boolean", "3. Boolean", "<code>true</code>, <code>false</code>", "<code>true</code>, <code>false</code>", "Simple 20–21 (<code>f4</code>, <code>f5</code>)", "<code>true</code>, <code>false</code>", "<code>true</code>, <code>false</code>", "In front matter"),
        ("big-integer", "4. Big integer", '<code>"+42"</code>, <code>"-7"</code>', "Refused out; float64 in", "Major 0/1 or tag 2/3 bignum", "Int (≤64-bit) or quoted", "<code>i64</code> only; larger refused", "In front matter"),
        ("float", "5. Float", 'Number + <code>"#NaN"</code>, <code>"#±Infinity"</code>', "Number; specials → <code>null</code>", "9-byte float64 out; 16/32/64 in", "Float + <code>.nan</code>, <code>±.inf</code>", "Float + <code>nan</code>, <code>±inf</code>", "In front matter"),
        ("string", "6. String", "String (<code>!</code>–<code>/</code> escaped with <code>!</code>)", "Literal JSON string", "Major 3 UTF-8 text", "Scalar / <code>|</code> / <code>&gt;</code>", "Basic / literal (+ dates in)", "Front matter + <code>content</code> body"),
        ("byte-array", "7. Byte array", '<code>"*&lt;hex&gt;"</code>', "Refused", "Major 2 byte string", "<code>!binary</code> / <code>!!binary</code> base64", "Refused", "In front matter"),
        ("array", "8. Array", "<code>[...]</code>", "<code>[...]</code>", "Major 4 array", "Sequence", "Array (not at root)", "In front matter (root refused)"),
        ("object", "9. Object", "<code>{...}</code> (<code>#</code>, <code>*</code>, <code>!</code> keys escaped)", "<code>{...}</code>", "Major 5 text-keyed map", "Mapping (scalar keys → string)", "Required root table &amp; subtables", "<code>{...head, content}</code> root"),
        ("tagged-value", "10. Tagged value", '<code>{"#tag", "payload"}</code>', "One-way object out; plain object in", "Refused", "Refused", "Refused", "In front matter"),
        ("reference", "11. Reference", '<code>"$&lt;URI&gt;"</code>', '<code>"$&lt;URI&gt;"</code> out; string in', "Refused", "Refused", "Refused", "In front matter"),
        ("symbol", "12. Symbol", '<code>"%&lt;name&gt;"</code>', '<code>"%&lt;name&gt;"</code> out; string in', "Tag 280 (<code>d9 01 18</code>) over text", "Refused", "Refused", "In front matter"),
    ]
    tr_html = "".join(
        f'<tr><td><a href="{link_fn("language/", slug)}">{label}</a></td>'
        + "".join(f"<td>{cell}</td>" for cell in cells)
        + "</tr>"
        for slug, label, *cells in rows
    )
    matrix = block_fn(
        '<div class="matrix-wrap"><table>'
        "<thead><tr>"
        "<th>Data-model kind</th>"
        "<th>YSON (<code>yson</code>)</th>"
        "<th>JSON (<code>json</code>)</th>"
        "<th>CBOR (<code>cbor</code>)</th>"
        "<th>YAML (<code>yaml</code>)</th>"
        "<th>TOML (<code>toml</code>)</th>"
        "<th>Markdown (<code>md</code> / <code>yd</code>)</th>"
        f"</tr></thead><tbody>{tr_html}</tbody></table></div>"
    )

    sec = []
    sec.append(
        f"""The [`yay`]({link_fn('bin/')}) command transcodes values between YAY and external wire, configuration, and prose formats (`-f/--from`, `-t/--to`). Every conversion passes through YAY's twelve-kind [data model]({link_fn('language/')}): formats that can express all twelve kinds round-trip losslessly, while narrower formats refuse unrepresentable values rather than silently corrupting types.

The sections below cover each language pair and direction in data-model order, from atomic scalars (`undefined`, `null`, booleans, numbers, strings, byte arrays) to compound collections (`array`, `object`) and algebraic extensions (`tagged-value`, `reference`, `symbol`). Representative examples are checked against `binyay` when the reference is generated; the complete 588-case transcoding corpus lives in [All cases]({link_fn('cases/', 'transcoding-cases')}).

{matrix}
"""
    )

    # =========================================================================
    # 1. YSON AND JSON
    # =========================================================================
    sec.append(
        f"""{block_fn('<span id="yson"></span>')}
## YSON and JSON

JSON has six value shapes (`null`, booleans, IEEE 754 float64 numbers, strings, arrays, and string-keyed objects) and cannot losslessly distinguish YAY's arbitrary-precision integers, non-finite floats (`nan`, `infinity`, `-infinity`), byte arrays, tagged values, URI references, symbols, or `undefined`.

**YSON** (Endo's SmallCaps encoding) solves that mismatch **inside standard JSON syntax**. Every YSON document is valid JSON (`JSON.parse` reads it directly), multiplexing YAY's twelve value kinds onto JSON primitives through two deterministic rules:

1. **String prefixes (`!` through `/`, ASCII `0x21`–`0x2F`)**: `+` and `-` encode big integers (`"+42"`, `"-7"`), `#` encodes `undefined` and non-finite floats (`"#undefined"`, `"#NaN"`, `"#Infinity"`, `"#-Infinity"`), `*` encodes hex byte arrays (`"*cafe"`), `$` encodes URI references (`"$https://example.com/"`), and `%` encodes symbols (`"%party-horn"`). Any literal YAY string whose first character falls anywhere in `'!'..='/'` is escaped with one leading `!` (`"!#NaN"`, `"!*cafe"`, `"!+42"`, `"!!bang"`).
2. **Tagged-value objects (`"#tag"`)**: a tagged value encodes as `{{"#tag": <tag>, "payload": <value>}}`. Any ordinary object key beginning with `#`, `*`, or `!` is escaped with a leading `!` (`"!#tag"`, `"!*raw"`, `"!!k"`) so user keys never collide with tagged-value envelopes.

Because every prefix and key collision has an exact `!` escape, `yay -t yson` and `yay -f yson` form a lossless bijection across the entire YAY data model. Plain JSON (`-f json`, `-t json`) performs no prefix escaping or decoding.

### YAY to YSON

`yay -t yson` encodes any YAY document as indented YSON. Walking the twelve data-model kinds from atomic to complex:

{r.checked_card("yson-out-undefined-null-bool", "1–3. Undefined, null, and booleans", "yay", "yson", "[undefined, null, true, false]", "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-big-integer", "4. Big integers (signed decimal strings)", "yay", "yson", "[0, 42, -7, 18446744073709551616]", "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-float", "5. Floats (JSON numbers and # specials)", "yay", "yson", "[3.14, -0.0, nan, infinity, -infinity]", "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-string", "6. Strings and !-escaped reserved prefixes (! through /)", "yay", "yson", '["hello", "#NaN", "*cafe", "+42", "!bang", "$ref", "%sym"]', "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-bytes", "7. Byte arrays (* followed by lowercase hex)", "yay", "yson", "[<>, <cafe>]", "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-collections", "8–9. Arrays and objects (sorted keys, !-escaped #, *, ! keys)", "yay", "yson", '{"#tag": "literal key", "*raw": [1.5, 2.5], "!bang": true, plain: "ok"}', "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

{r.checked_card("yson-out-extensions", "10–12. Tagged values, references, and symbols", "yay", "yson", 'duration: 42 (seconds)' + NL + 'point: {x: 1, y: 2} (vec2)' + NL + 'home: <https://kriskowal.com/yay/>' + NL + 'mood: [(party-horn), ()]', "YAY input", "YSON output (yay -t yson)", roundtrip=True)}

From the command line:

{r.cli_command(f"printf 'count: 42{nl_lit}data: <cafe>{nl_lit}sym: (ok){nl_lit}' | yay -t yson", ["-t", "yson"], "count: 42" + NL + "data: <cafe>" + NL + "sym: (ok)" + NL)}

{block_fn('<span id="from-yson"></span>')}
### YSON to YAY

`yay -f yson` parses JSON syntax and interprets SmallCaps prefixes and `{{"#tag", "payload"}}` envelopes back into canonical YAY values, stripping one leading `!` from escaped strings and `#`/`*`/`!` object keys:

{r.checked_card("yson-in-roundtrip", "Decoding all twelve kinds and !-escaped collisions", "yson", "yay", '{' + NL + '  "!#tag": "!#NaN",' + NL + '  "bytes": "*b0b5c0ff",' + NL + '  "count": "+9007199254740993",' + NL + '  "flag": true,' + NL + '  "link": "$https://example.com/item",' + NL + '  "missing": "#undefined",' + NL + '  "neg_zero": -0,' + NL + '  "nothing": null,' + NL + '  "special": "#-Infinity",' + NL + '  "sym": "%party-horn",' + NL + '  "unit": {' + NL + '    "#tag": "ms",' + NL + '    "payload": "+250"' + NL + '  }' + NL + '}', "YSON input", "Canonical YAY (yay -f yson)")}

Malformed YSON prefixes or unescaped `#`/`*` object keys are rejected with a parse error rather than silently treated as plain text:

{r.checked_card("yson-in-bad-special", "Refused: unknown # special string", "yson", "yay", '"#bogus"', "Invalid YSON", "Refused by yay -f yson", expect_ok=False)}

{r.checked_card("yson-in-odd-hex", "Refused: odd-length hex in * byte string", "yson", "yay", '"*caf"', "Invalid YSON", "Refused by yay -f yson", expect_ok=False)}

{r.checked_card("yson-in-unescaped-key", "Refused: unescaped # object key", "yson", "yay", '{"#other": 1.0}', "Invalid YSON", "Refused by yay -f yson", expect_ok=False)}

{block_fn('<span id="to-json"></span>')}
### YAY to JSON

`yay -t json` emits standard RFC 8259 JSON for documents composed of JSON-compatible types (`null`, booleans, finite floats, strings, arrays, and objects):

{r.checked_card("json-out-compatible", "Null, booleans, finite floats, strings, arrays, and objects", "yay", "json", 'active: true' + NL + 'empty: null' + NL + 'neg_zero: -0.0' + NL + 'pi: 3.14159' + NL + 'tags: ["a", "b"]', "YAY input", "JSON output (yay -t json)")}

{r.corpus_yay_to_target("json", "json", "number-float-exponent", "json", title="Scientific YAY floats written as JSON numbers (number-float-exponent)")}

Because **every YAY integer is an arbitrary-precision BigInt** and JSON numbers have only float64 precision in JavaScript consumers, `yay -t json` refuses any document containing a YAY integer or a byte array and directs the caller to `-t yson`:

{r.cli_command(f"printf '42{nl_lit}' | yay -t json", ["-t", "json"], "42" + NL, expect_rc=1)}

{r.cli_command(f"printf '<cafe>{nl_lit}' | yay -t json", ["-t", "json"], "<cafe>" + NL, expect_rc=1)}

When a document contains no integers or byte arrays, non-finite floats (`nan`, `infinity`, `-infinity`) serialize as `null` (matching `JSON.stringify`), while `undefined`, tagged values, references, and symbols write their string/object shapes without `!`-escaping plain strings—a one-way projection intended only for JSON-only sinks:

{r.checked_card("json-out-lossy", "One-way JSON projection of non-finite floats and extensions", "yay", "json", 'link: <https://example.com/>' + NL + 'missing: undefined' + NL + 'specials: [nan, infinity, -infinity]' + NL + 'sym: (ok)' + NL + 'tagged: 1.5 (s)', "YAY input", "JSON output (yay -t json)")}

{block_fn('<span id="json"></span>')}
### JSON to YAY

`yay -f json` reads standard JSON into YAY with two strict invariants:

1. **Every JSON number becomes a YAY float64**, even when written without a fraction or exponent (`42` becomes `42.0`, `-0` becomes `-0.0`). YAY never guesses whether a JSON number was meant as an exact BigInt or an IEEE 754 float.
2. **Every JSON string and object key stays literal**, with no SmallCaps prefix interpretation (`"#NaN"`, `"*cafe"`, `"+42"`, and `"#tag"` remain ordinary strings and keys).

{r.checked_card("json-in-scalars-and-prefixes", "JSON numbers decode as floats; SmallCaps-like strings stay literal", "json", "yay", '{' + NL + '  "#tag": "plain key",' + NL + '  "active": true,' + NL + '  "nothing": null,' + NL + '  "prefix_str": "#NaN",' + NL + '  "star_str": "*cafe",' + NL + '  "whole_number": 42' + NL + '}', "JSON input", "Canonical YAY (yay -f json)")}

{r.checked_card("json-in-number-float-exponent", "JSON numbers without decimal points still read back as YAY floats", "json", "yay", g.read(os.path.join(test_dir, "json/number-float-exponent.json")), "test/json/number-float-exponent.json", "YAY output (yay -f json)", cite_rel="json/number-float-exponent.json")}

See all JSON corpus fixtures in [All cases: JSON]({link_fn('cases/', 'json')}).
"""
    )

    # =========================================================================
    # 2. CBOR
    # =========================================================================
    sec.append(
        f"""## CBOR

`yay` reads and writes [RFC 8949 Concise Binary Object Representation (CBOR)](https://www.rfc-editor.org/rfc/rfc8949) (`-f cbor`, `-t cbor`) and renders CBOR wire bytes in RFC 8949 §8 diagnostic notation (`-t diag`). Every CBOR example below—and every `.cbor` fixture in [All cases]({link_fn('cases/', 'cbor')})—annotates each byte span with its structural role, decoded gloss, border pattern, and color:

{block_fn(render_cbor_legend(esc))}

### YAY to CBOR

`yay -t cbor` writes deterministic definite-length CBOR: integers pick the shortest major-type 0/1 encoding (falling back to tags `2` and `3` outside 64-bit range), floats **always** write 9-byte IEEE 754 binary64 (`fb`) rather than narrowing to float16 or float32, object keys sort lexicographically as UTF-8 text strings, and symbols use [IANA CBOR tag 280](https://www.iana.org/assignments/cbor-tags/cbor-tags.xhtml) (`d9 01 18`). Walking all twelve data-model kinds in order:

{r.corpus_yay_to_target("cbor", "cbor", "undefined-root", "cbor", title="1. Undefined (simple value 23, 0xf7)")}

{r.corpus_yay_to_target("cbor", "cbor", "null-literal", "cbor", title="2. Null (simple value 22, 0xf6)")}

{r.corpus_yay_to_target("cbor", "cbor", "boolean-true", "cbor", title="3. Boolean (simple values 20 = 0xf4, 21 = 0xf5)")}

{r.corpus_yay_to_target("cbor", "cbor", "integer-big-basic", "cbor", title="4a. Integer within 64-bit unsigned/negative range")}

{r.corpus_yay_to_target("cbor", "cbor", "cbor-bignum-2-200", "cbor", title="4b. Positive bignum beyond 64 bits (tag 2 + extended LEN + magnitude DATA)")}

{r.corpus_yay_to_target("cbor", "cbor", "cbor-bignum-negative-2-64", "cbor", title="4c. Negative bignum beyond 64 bits (tag 3 over -1 - n)")}

{r.corpus_yay_to_target("cbor", "cbor", "number-float-negative-zero", "cbor", title="5a. Float: negative zero preserved as 9-byte binary64 (0xfb)")}

{r.corpus_yay_to_target("cbor", "cbor", "number-float-nan", "cbor", title="5b. Float: NaN and infinities as 9-byte binary64")}

{r.corpus_yay_to_target("cbor", "cbor", "string-inline-doublequote-apostrophe", "cbor", title="6a. Short UTF-8 text string (length in initial HEAD byte)")}

{r.corpus_yay_to_target("cbor", "cbor", "string-inline-doublequote-basic", "cbor", title="6b. UTF-8 text string of 24 bytes or more (1-byte extended LEN following 0x78)")}

{r.corpus_yay_to_target("cbor", "cbor", "string-multiline-concat", "cbor", title="6c. Longer UTF-8 text string (1-byte extended LEN following 0x78)")}

{r.corpus_yay_to_target("cbor", "cbor", "bytearray-inline-even", "cbor", title="7. Byte array (major type 2 byte string)")}

{r.corpus_yay_to_target("cbor", "cbor", "array-inline-integers", "cbor", title="8. Array (major type 4 definite-length array)")}

{r.corpus_yay_to_target("cbor", "cbor", "object-multiline", "cbor", title="9. Object (major type 5 map with sorted UTF-8 keys)")}

{r.corpus_yay_refusal("cbor-refuse-tagged", "10. Tagged value (refused: CBOR tags are integers, YAY tags are strings)", "tagged-inline-root", "cbor")}

{r.corpus_yay_refusal("cbor-refuse-reference", "11. Reference (refused: CBOR URI tag 32 is ASCII-only)", "reference-root", "cbor")}

{r.corpus_yay_to_target("cbor", "cbor", "symbol-root", "cbor", title="12. Symbol (CBOR tag 280 over UTF-8 symbol name)")}

Inspecting CBOR output directly from the command line with `-t diag`:

{r.cli_command(f"printf 'id: (party-horn){nl_lit}values: [1, -0.0, <cafe>]{nl_lit}' | yay -t diag", ["-t", "diag"], "id: (party-horn)" + NL + "values: [1, -0.0, <cafe>]" + NL)}

Exhaustive fixtures: [All cases: CBOR, from YAY]({link_fn('cases/', 'cbor')}).

{block_fn('<span id="from-cbor"></span>')}
### CBOR to YAY

`yay -f cbor` accepts every encoding produced by `yay -t cbor` plus wider RFC 8949 binary encodings that normalize cleanly into YAY's data model: IEEE 754 **float16 (`0xf9`) and float32 (`0xfa`)** widen to YAY float64, and **indefinite-length** byte strings (`0x5f … 0xff`), arrays (`0x9f … 0xff`), and maps (`0xbf … 0xff`) assemble into canonical YAY values:

{r.corpus_group_card("from-cbor", "from-cbor", "scalars", title="1–6. Scalars (booleans, null, integer, float64, UTF-8 string)", check_from_fmt="cbor")}

{r.checked_card("from-cbor-float16-32", "5. Widening float16 (0xf9) and float32 (0xfa) to YAY float64", "cbor", "yay", bytes.fromhex("82f93c00fa4048f5c3"), "CBOR wire bytes (float16 1.0, float32 3.14)", "YAY output (yay -f cbor)")}

{r.corpus_group_card("from-cbor", "from-cbor", "special-floats", title="5b. Special floats (-0.0, NaN, Infinity, -Infinity)", check_from_fmt="cbor")}

{r.checked_card("from-cbor-indefinite", "7–8. Indefinite-length byte string (0x5f) and array (0x9f) with break (0xff)", "cbor", "yay", bytes.fromhex("9f5f42cafe4100ff01ff"), "CBOR indefinite stream", "YAY output (yay -f cbor)")}

{r.corpus_group_card("from-cbor", "from-cbor", "nested", title="9. Nested maps and arrays", check_from_fmt="cbor")}

{r.corpus_group_card("from-cbor", "from-cbor", "symbol", title="12. Symbol via CBOR tag 280", check_from_fmt="cbor")}

CBOR constructs with no lossless YAY representation are refused: non-string map keys (such as integer or symbol keys), unmapped numeric tags, bignum tags over non-bytes, uninterned/packaged array forms under tag 280, and truncated streams:

{r.corpus_group_card("from-cbor", "from-cbor", "invalid-integer-key", title="Refused: non-string map key (integer key)", check_from_fmt="cbor")}

{r.corpus_group_card("from-cbor", "from-cbor", "invalid-tag", title="Refused: unmapped numeric tag (tag 1)", check_from_fmt="cbor")}

{r.corpus_group_card("from-cbor", "from-cbor", "symbol-array-package", title="Refused: packaged array under symbol tag 280", check_from_fmt="cbor")}

{r.corpus_group_card("from-cbor", "from-cbor", "invalid-truncated", title="Refused: truncated CBOR input", check_from_fmt="cbor")}

Exhaustive fixtures: [All cases: CBOR, to YAY]({link_fn('cases/', 'from-cbor')}).
"""
    )

    # =========================================================================
    # 3. YAML
    # =========================================================================
    sec.append(
        f"""## YAML

`yay` converts between YAY and YAML 1.2 (`-f yaml`, `-t yaml`). YAML supports `null`, booleans, integers, IEEE 754 floats (including `.nan`, `.inf`, `-.inf`), strings, base64 binary tags (`!binary` / `!!binary`), sequences, and mappings, while YAY's four algebraic/sentinel extensions (`undefined`, `tagged-value`, `reference`, `symbol`) have no standard YAML form and are refused when writing YAML.

### YAY to YAML

Walking the data model in order, `yay -t yaml` emits native YAML scalars and collections, quoting integers that exceed 64-bit range so YAML parsers do not silently round them to float64, encoding byte arrays with `!!binary`, and refusing `undefined`, tags, references, and symbols:

{r.corpus_yay_refusal("yaml-refuse-undefined", "1. Undefined (refused: no YAML form)", "undefined-root", "yaml")}

{r.corpus_yay_to_target("yaml", "yaml", "null-literal", "yaml", title="2. Null")}

{r.corpus_yay_to_target("yaml", "yaml", "boolean-true", "yaml", title="3. Boolean")}

{r.checked_card("yaml-out-big-integers", "4. Integers: native within 64-bit range, quoted string beyond 64 bits", "yay", "yaml", "[42, -7, 18446744073709551616]", "YAY input", "YAML output (yay -t yaml)")}

{r.corpus_yay_to_target("yaml", "yaml", "number-float-infinity", "yaml", title="5. Floats and IEEE specials (.inf, -.inf, .nan)")}

{r.corpus_yay_to_target("yaml", "yaml", "string-block-property", "yaml", title="6. Strings and multiline scalars")}

{r.corpus_yay_to_target("yaml", "yaml", "bytearray-inline-even", "yaml", title="7. Byte array (!!binary base64)")}

{r.corpus_yay_to_target("yaml", "yaml", "object-multiline", "yaml", title="8–9. Arrays and objects")}

{r.corpus_yay_refusal("yaml-refuse-tagged", "10. Tagged value (refused)", "tagged-inline-root", "yaml")}

{r.corpus_yay_refusal("yaml-refuse-reference", "11. Reference (refused)", "reference-root", "yaml")}

{r.corpus_yay_refusal("yaml-refuse-symbol", "12. Symbol (refused)", "symbol-root", "yaml")}

Exhaustive fixtures: [All cases: YAML, from YAY]({link_fn('cases/', 'yaml')}).

{block_fn('<span id="from-yaml"></span>')}
### YAML to YAY

`yay -f yaml` decodes YAML scalars, `.nan`/`.inf`/`-.inf`, literal (`|`) and folded (`>`) block strings, `!binary` base64 payloads, flow and block collections, YAML anchors/merge keys (`&` / `*` / `<<`), and coerces non-string scalar mapping keys (`42`, `true`, `null`) to YAY string keys:

{r.corpus_group_card("from-yaml", "from-yaml", "scalars", title="2–6. Null, booleans, integer, float, and string scalars", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "special-floats", title="5b. Special floats (.nan, .inf, -.inf)", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "block-scalars", title="6b. Literal (|) and folded (>) block strings", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "binary-tag", title="7. Base64 !binary tag to YAY byte array", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "non-string-keys", title="9a. Non-string scalar mapping keys coerced to strings", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "anchors", title="9b. Anchors and aliases expanded into plain values", check_from_fmt="yaml")}

{r.corpus_group_card("from-yaml", "from-yaml", "invalid-syntax", title="Refused: malformed YAML syntax", check_from_fmt="yaml")}

Exhaustive fixtures: [All cases: YAML, to YAY]({link_fn('cases/', 'from-yaml')}).
"""
    )

    # =========================================================================
    # 4. TOML
    # =========================================================================
    sec.append(
        f"""## TOML

TOML 1.0 (`-f toml`, `-t toml`) is a configuration table format with three structural constraints relative to YAY: **the root value must be an object (table)**, **integers are signed 64-bit (`i64`)**, and **there is no `null`, `undefined`, or binary byte-array type**.

### YAY to TOML

`yay -t toml` writes a YAY object as TOML key/value pairs and `[table]` sections, refusing non-object roots, `undefined`, `null`, integers outside `i64`, byte arrays, tagged values, references, and symbols:

{r.corpus_yay_to_target("toml", "toml", "integer-big-basic", "toml", title="Root constraint: non-object top-level values are refused")}

{r.checked_card("toml-refuse-null-and-undefined", "1–2. Undefined and null properties (refused: TOML has no null/undefined)", "yay", "toml", "a: null", "YAY input", "Refused by yay -t toml", expect_ok=False)}

{r.checked_card("toml-out-scalars-and-ranges", "3–6. Booleans, i64 integers, floats (including nan/±inf), and strings in a root object", "yay", "toml", 'enabled: true' + NL + 'limit: 9223372036854775807' + NL + 'ratio: 0.5' + NL + 'special: nan' + NL + 'title: "service"', "YAY input", "TOML output (yay -t toml)")}

{r.checked_card("toml-refuse-i64-overflow", "4b. Integer beyond signed 64-bit i64 (refused)", "yay", "toml", "n: 9223372036854775808", "YAY input", "Refused by yay -t toml", expect_ok=False)}

{r.corpus_yay_to_target("toml", "toml", "bytearray-inline-named", "toml", title="7. Byte array property (refused: TOML has no binary type)")}

{r.corpus_yay_to_target("toml", "toml", "object-multiline-nested", "toml", title="8–9. Arrays and nested tables")}

{r.checked_card("toml-refuse-extensions", "10–12. Tagged values, references, and symbols (refused)", "yay", "toml", "sym: (party-horn)", "YAY input", "Refused by yay -t toml", expect_ok=False)}

Exhaustive fixtures: [All cases: TOML, from YAY]({link_fn('cases/', 'toml')}).

{block_fn('<span id="from-toml"></span>')}
### TOML to YAY

`yay -f toml` reads TOML scalars, `nan`/`inf`/`-inf`, multiline basic (`{triple_dq}`) and literal (`'''`) strings, arrays, `[table]` sections, dotted keys (`a.b.c = 1`), inline tables, and `[[array_of_tables]]` into canonical YAY objects. TOML's native offset and local date-time literals become ISO 8601 strings in YAY:

{r.corpus_group_card("from-toml", "from-toml", "scalars", title="3–6. Booleans, integers, floats, and strings", check_from_fmt="toml")}

{r.corpus_group_card("from-toml", "from-toml", "special-floats", title="5b. Special floats (nan, inf, -inf)", check_from_fmt="toml")}

{r.corpus_group_card("from-toml", "from-toml", "datetime", title="6b. TOML datetimes and dates read as ISO 8601 strings", check_from_fmt="toml")}

{r.corpus_group_card("from-toml", "from-toml", "dotted-keys", title="9a. Dotted keys expanded into nested objects", check_from_fmt="toml")}

{r.corpus_group_card("from-toml", "from-toml", "array-of-tables", title="8–9b. Arrays of tables ([[fruits]])", check_from_fmt="toml")}

{r.corpus_group_card("from-toml", "from-toml", "invalid-duplicate-key", title="Refused: duplicate TOML key", check_from_fmt="toml")}

Exhaustive fixtures: [All cases: TOML, to YAY]({link_fn('cases/', 'from-toml')}).
"""
    )

    # =========================================================================
    # 5. MARKDOWN: MEHDOWN AND YAYDOWN
    # =========================================================================
    sec.append(
        f"""## Markdown: Mehdown and Yaydown

`yay` models a Markdown document with `---` YAY front matter as an ordinary YAY object `{{...head, content}}`: every property except `content` lives in the YAY front matter, and the top-level `content` string holds the Markdown body byte for byte after one blank separator line. Because the front matter is YAY rather than YAML, **all twelve YAY data-model kinds**—including big integers, `<cafe>` byte arrays, `(tags)`, `<https://...>` references, and `(symbols)`—work natively in front matter without YAML's bare-string or date surprises.

Two input formats govern strictness:

- **Mehdown (`-f md`)**: lenient front matter (parsed as MEH) and lenient blank-line/trailing-newline handling.
- **Yaydown (`-f yd`)**: strict canonical YAY front matter, requiring exactly one empty line before a non-empty body (and none when there is no body) and a final newline. Both `-t md` and `-t yd` write canonical Yaydown.

{block_fn('<span id="to-md"></span>')}
### YAY to Markdown

`yay -t md` (or `-t yd`) requires a top-level object. When `content` is a non-empty string ending in `{nl_lit}` (and not opening with a blank line after front matter), it becomes the document body; otherwise `content` stays inside the `---` front matter so every YAY object round-trips losslessly:

{r.corpus_group_card("to-md", "to-md", "null", title="Root constraint: non-object top-level values are refused", check_from_fmt="yay", check_to_fmt="md")}

{r.corpus_group_card("to-md", "to-md", "empty-object", title="Empty object {} writes an empty document", check_from_fmt="yay", check_to_fmt="md")}

{r.corpus_group_card("to-md", "to-md", "content-only", title="Body alone (no other properties) omits --- fences", check_from_fmt="yay", check_to_fmt="md")}

{r.corpus_group_card("to-md", "to-md", "final-newline", title=f"Front matter + {nl_lit}-terminated content string", check_from_fmt="yay", check_to_fmt="md")}

{r.corpus_group_card("to-md", "to-md", "content-number", title=f"Non-string content (or content without final {nl_lit}) stays in front matter", check_from_fmt="yay", check_to_fmt="md")}

{r.corpus_group_card("to-md", "to-md", "body-opens-with-rule", title=f"Body starting with --- receives empty fences (---{nl_lit}---) to disambiguate", check_from_fmt="yay", check_to_fmt="md")}

Exhaustive fixtures: [All cases: Markdown, from YAY]({link_fn('cases/', 'to-md')}).

{block_fn('<span id="from-md"></span><span id="nmd"></span>')}
### Markdown to YAY

`yay -f md` reads Mehdown and `yay -f yd` enforces strict Yaydown. Front matter must denote an object, and defining `content` in both the front matter and the body is an error in both dialects:

{r.corpus_group_card("from-md", "from-md", "front-matter", title="Front matter properties + Markdown body → {...head, content}", check_from_fmt="md")}

{r.corpus_group_card("from-md", "from-md", "head-types", title="Full YAY data model in front matter (big integers and byte arrays)", check_from_fmt="md")}

{r.corpus_group_card("from-md", "from-md", "blank-line-missing", title="Lenient Mehdown (-f md) accepts a body with no blank line after ---", check_from_fmt="md")}

{r.corpus_group_card("nmd", "nmd", "no-blank-line", title="Strict Yaydown (-f yd) refuses a missing blank line after ---")}

{r.corpus_group_card("nmd", "nmd", "yaml-date", title="Strict Yaydown (-f yd) refuses unquoted YAML-style dates (2026-10-10)")}

{r.corpus_group_card("from-md", "from-md", "content-and-body", title="Refused in both dialects: content in front matter AND a non-empty body", check_from_fmt="md")}

Exhaustive fixtures: [All cases: Markdown, to YAY]({link_fn('cases/', 'from-md')}) and [Markdown that is not Yaydown]({link_fn('cases/', 'nmd')}).

{block_fn('<span id="md"></span>')}
### Normalizing Markdown

`yay -f md -t md` (and `yay --check -f yd -t yd`) formats loose Mehdown into canonical Yaydown—preserving front-matter key order and comments while leaving the Markdown body untouched byte for byte:

{r.corpus_group_card("md", "md", "front-matter", title="Loose front-matter spacing normalized to canonical Yaydown", check_from_fmt="md", check_to_fmt="md")}

{r.corpus_group_card("md", "md", "head-comments", title="Front-matter comments preserved; separator normalized to one blank line", check_from_fmt="md", check_to_fmt="md")}

{r.corpus_group_card("md", "md", "tagged", title="Loose tags in front matter formatted to canonical YAY spacing", check_from_fmt="md", check_to_fmt="md")}

Exhaustive fixtures: [All cases: Markdown, loose spellings]({link_fn('cases/', 'md')}).
"""
    )

    # =========================================================================
    # 6. MEH AND YAY
    # =========================================================================
    sec.append(
        f"""{block_fn('<span id="meh"></span>')}
## MEH and YAY

MEH ("Meh, close enough to YAY") is `yay`'s default lenient input dialect (`yay` reads MEH unless `--check` or `-f yay` is given). `yay` normalizes loose MEH spellings into canonical strict YAY while preserving key order and reflowing/aligning `#` comments. Across the data model from scalars to collections and extensions:

{r.corpus_group_card("meh", "meh", "uppercase-exponent", title="4–5. Numbers: uppercase exponents and loose digit grouping normalized", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "uppercase-hex", title="7. Byte arrays: uppercase hex digits normalized to lowercase pairs", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "space-after-comma", title="8. Arrays: extra whitespace around commas and brackets normalized", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "block-to-inline", title="8–9. Short block collections compacted to canonical inline form", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "tagged-fused-paren", title="10–12. Tags, references, and symbols: fused tags and uppercase URI schemes normalized", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "comment-alignment", title="Comments: trailing comments aligned and prose comments wrapped", check_from_fmt="meh", check_to_fmt="yay")}

{r.corpus_group_card("meh", "meh", "duplicate-key-root", title="Refused even in MEH: duplicate object keys", check_from_fmt="meh", check_to_fmt="yay")}

For in-place formatting (`-w`), directory runs, and `--check` workflows, see [Reformatting MEH to YAY]({link_fn('bin/meh/')}); for every corpus case, see [All cases: MEH]({link_fn('cases/', 'meh')}).

## Host-language source targets

In addition to bidirectional data formats, `yay -t <lang>` renders any YAY document one-way as an idiomatic literal expression in the seven port languages (`js`, `python`, `go`, `rust`, `c`, `java`, `scheme`):

{r.cli_command(f"printf 'point: {{x: 1, y: 2}} (vec2){nl_lit}' | yay -t js", ["-t", "js"], "point: {x: 1, y: 2} (vec2)" + NL)}

{r.cli_command(f"printf 'point: {{x: 1, y: 2}} (vec2){nl_lit}' | yay -t python", ["-t", "python"], "point: {x: 1, y: 2} (vec2)" + NL)}

Interactive value mappings for all seven bindings appear beside every case in the [Data model]({link_fn('language/')}), and the parser/encoder APIs are documented in [Libraries]({link_fn('lib/')}).
"""
    )

    return NL.join(sec)
