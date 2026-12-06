# The YAY 3.0.0 review surface (tower only)

Not for upstream. Assembles the reference (`www/ref/dist`, with its guide)
and the examples page into one directory that serves from any path, with
the tower's review plane loaded on demand (Shift+R or `?review`), then
proves it in Chromium at desktop and phone widths. The proof covers the
single-page data model's twelve anchors and corpus examples, all seven target
bindings, the four retained language articles, the six former article URLs,
and review export/reload across the data model, retained articles, guide and
examples.

```sh
(cd rust && cargo build --release --offline -p binyay)
(cd www/ref && python3 gen.py && npm ci --offline && npm run build && python3 gen.py --check dist)
python3 scripts/examples-page/gen-examples-page.py <examples-out> --commit <sha>
python3 tower-review/build-surface.py www/ref/dist <examples-out> www <review-plane-dir> <sha> <draft-dir>
python3 tower-review/serve.py <draft-dir> 8731 &
PLAYWRIGHT_DIR=<playwright> YAY_BIN=rust/target/release/yay node tower-review/prove-surface.mjs http://127.0.0.1:8731 <outdir>
```

`build-surface.py` makes the Starlight build's absolute `/yay/3.0.0/ref/`
paths relative, moves its inline scripts into files (the tower site's CSP
allows script only from 'self'), and adds the review metadata and loader to
every page. `surface.css` lifts Starlight's isolated main pane above its
fixed right sidebar while review is on, which otherwise paints over the
plane's popover in the right margin and takes its clicks.
