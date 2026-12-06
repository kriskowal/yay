#!/usr/bin/env python3
"""Assemble the YAY 3.0.0 review surface: the reference (with its guide) and
the examples page, made relative so they serve from any path, with the
tower's review plane loaded on demand.

Usage: build-surface.py <ref-dist> <examples-dir> <yay-www> <review-plane-dir> <commit> <out>
"""

import hashlib
import html
import os
import re
import shutil
import sys

ref_dist, examples, www, plane, commit, out = sys.argv[1:7]
HERE = os.path.dirname(os.path.abspath(__file__))
FORMAT = "yay-3-reference-review"
BUILD = f"yay-3-review-{commit[:10]}"

if os.path.exists(out):
    shutil.rmtree(out)
shutil.copytree(ref_dist, os.path.join(out, "ref"))
shutil.copytree(examples, os.path.join(out, "examples"))
os.makedirs(os.path.join(out, "fonts"))
for f in ("ComicMono.woff2", "ComicMono-Bold.woff2"):
    shutil.copy(os.path.join(www, f), os.path.join(out, "fonts", f))
os.makedirs(os.path.join(out, "review"))
for f in ("review.js", "review.css"):
    shutil.copy(os.path.join(plane, f), os.path.join(out, "review", f))
shutil.copy(os.path.join(HERE, "loader.js"), os.path.join(out, "review", "loader.js"))
shutil.copy(os.path.join(HERE, "surface.css"), os.path.join(out, "review", "surface.css"))


def rel(frm_dir, target):
    r = os.path.relpath(os.path.join(out, target), frm_dir)
    return r + ("/" if target.endswith("/") and not r.endswith("/") else "")


def relativize(path, text):
    d = os.path.dirname(path)
    text = text.replace("/yay/ComicMono", rel(d, "fonts/ComicMono"))
    text = text.replace('"/yay/3.0.0/ref/', '"' + rel(d, "ref/"))
    text = text.replace("'/yay/3.0.0/ref/", "'" + rel(d, "ref/"))
    text = text.replace('"/yay/3.0.0/examples/', '"' + rel(d, "examples/"))
    text = text.replace('href="/yay/"', 'href="' + rel(d, "index.html") + '"')
    return text


SCRIPT = re.compile(r"<script([^>]*)>(.*?)</script>", re.S)


def externalize(path, text):
    """Move inline scripts to files beside the page: the tower site's CSP
    allows script only from 'self'."""
    d = os.path.dirname(path)

    def sub(m):
        attrs, body = m.group(1), m.group(2)
        if "src=" in attrs or not body.strip():
            return m.group(0)
        t = re.search(r'type="([^"]*)"', attrs)
        if t and t.group(1) not in ("module", "text/javascript"):
            return m.group(0)
        name = hashlib.sha256(body.encode()).hexdigest()[:16] + ".js"
        target = os.path.join(out, "ref", "_inline", name)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(body)
        return f'<script{attrs} src="{rel(d, "ref/_inline/" + name)}"></script>'

    return SCRIPT.sub(sub, text)


def review_hooks(path, text, root_sel):
    d = os.path.dirname(path)
    page = os.path.relpath(path, out).replace("index.html", "")
    metas = (f'<meta name="review-format" content="{FORMAT}">'
             f'<meta name="review-build" content="{BUILD}">'
             f'<meta name="review-page" content="{html.escape(page or "/")}">'
             f'<meta name="review-root" content="{root_sel}">')
    text = text.replace("</head>", metas + "</head>", 1)
    text = text.replace("</body>", f'<script src="{rel(d, "review/loader.js")}"></script></body>', 1)
    return text


for top, root_sel in (("ref", "main"), ("examples", "main")):
    for dp, _dn, fn in os.walk(os.path.join(out, top)):
        for f in fn:
            p = os.path.join(dp, f)
            if not f.endswith((".html", ".css", ".js")) or "/_inline/" in p:
                continue
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
            new = relativize(p, text)
            if f.endswith(".html"):
                new = externalize(p, new)
                new = review_hooks(p, new, root_sel)
            if new != text:
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(new)

with open(os.path.join(HERE, "index.html"), encoding="utf-8") as fh:
    entry = fh.read().replace("@COMMIT@", html.escape(commit)).replace("@SHORT@", html.escape(commit[:10]))
with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
    fh.write(review_hooks(os.path.join(out, "index.html"), entry, "main"))
print(out)
