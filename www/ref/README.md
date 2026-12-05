# The YAY 3.0.0 reference

An [Astro Starlight](https://starlight.astro.build/) site, built static, that
kriskowal.com serves, unlisted, at `/yay/3.0.0/ref/`.

The pages under `src/content/docs/` and `sidebar.json` are generated from the
test corpus by `gen.py`; edit the generator, not the pages. To regenerate,
build and check, from this directory, with Node 22 (`.nvmrc`):

```sh
(cd ../../rust && cargo build --release -p binyay)
python3 gen.py                 # writes src/content/docs/ and sidebar.json
npm ci
npm run build                  # writes dist/
python3 gen.py --check dist    # every corpus file cited, every link resolves
```

Then copy `dist/` to `public/yay/3.0.0/ref/` in the kriskowal.com repository.

The data-model page puts all twelve value kinds on one searchable page, with
stable anchors and one representative corpus case each. Strings, byte arrays,
arrays and objects retain extended articles for their additional forms and
grammar. Generated compatibility pages keep the six former article URLs
useful by linking them to the corresponding data-model anchors. The errors
page and the "All cases" appendix cite every other case, so the check still
finds the whole corpus cited.

The data-model page and retained articles carry a target-language selector: a
radio group of the seven ports, JavaScript by default, that shows the chosen
port's value for each case and a link to its library page, while the YAY and
the prose stay shared. `public/lang.js`, loaded in `<head>` so the choice
shows from the first paint, reads it from `?lang=` (a deep link), else from
the last choice kept in `localStorage`, carries it on links to other language
pages, and keeps the URL in step. Without JavaScript every port's value shows.

The transcoding page (`transcoding.py`) walks each language pair and direction (YSON, JSON, CBOR, YAML, TOML, Markdown Mehdown/Yaydown, MEH, and host-language literal targets) in data-model order, checking every example and command against `binyay` when generated and annotating CBOR wire bytes by role (`HEAD`, `LEN`, `TAG`, `DATA`) with an accessible legend. The 588 exhaustive transcoding corpus cases live in the "All cases" appendix alongside the valid YAY cases.

The implementation guide, last in the sidebar, is the repository's
`GUIDE.md` rendered as it stands: `gen.py` takes its title for the page
title and points its links to repository files (`GRAMMAR.md`, `CLI.md`) at
GitHub. Edit `GUIDE.md`, never `guide.md`, and regenerate.

The site is unlisted: every page carries `noindex`, there is no sitemap (no
`site` in `astro.config.mjs`), and Pagefind search is off. Astro's telemetry
is off in the npm scripts.
