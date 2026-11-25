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

The language tour introduces each syntactic form once, with one valid case.
The errors page and the "All cases" appendix cite every other case, so the
check still finds the whole corpus cited. The symbols and `undefined` pages
are generated stubs until their corpus cases land; rerunning `gen.py` then
fills them (add their forms to `TOUR` in `gen.py`).

The site is unlisted: every page carries `noindex`, there is no sitemap (no
`site` in `astro.config.mjs`), and Pagefind search is off. Astro's telemetry
is off in the npm scripts.
