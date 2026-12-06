// Prove the YAY 3.0.0 review surface in Chromium, desktop (1280, mouse) and
// phone (390, touch): the entry point reaches all three sections; no review
// asset loads before it is asked for; the target-language selector (every
// port, by deep link, by keyboard, kept across navigation, desktop sidebar
// and phone menu); and on each section the review plane: CLS 0 and no box
// moved through Shift+R or ?review, mark, note, download, then the file
// loaded into a fresh browser, and marks kept across pages.
// Usage: node prove-surface.mjs <base-url> <outdir>
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
const require = createRequire(path.join(process.env.PLAYWRIGHT_DIR, "node_modules", "x.js"));
const { chromium } = require("playwright-core");
process.env.PLAYWRIGHT_BROWSERS_PATH ||= path.join(process.env.PLAYWRIGHT_DIR, "browsers");

const [base, out] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const PORTS = ["rust", "js", "python", "go", "c", "java", "scheme"];
const ANCHORS = ["undefined", "null", "boolean", "big-integer", "float", "string", "byte-array", "array", "object", "tagged-value", "reference", "symbol"];
const ARTICLES = ["03-strings", "04-bytes", "05-arrays", "06-objects"];
const FORMER = {
  "01-null-and-booleans": ["null", "boolean"],
  "02-numbers": ["big-integer", "float"],
  "07-tagged": ["tagged-value"],
  "08-references": ["reference"],
  "09-symbols": ["symbol"],
  "10-undefined": ["undefined"],
};
let fails = 0;
const check = (ok, msg) => { console.log((ok ? "ok   " : "FAIL ") + msg); if (!ok) fails++; };

const browser = await chromium.launch();
const watch = (p, errs, net) => {
  p.on("console", (m) => { if (m.type() === "error") errs.push(m.text()); });
  p.on("pageerror", (e) => errs.push(e.message));
  p.on("request", (r) => net.push(r.url()));
};
const clsInit = () => {
  window.__cls = 0; window.__shifts = [];
  new PerformanceObserver((l) => { for (const e of l.getEntries()) { window.__cls += e.value; window.__shifts.push({ v: e.value, step: window.__step, src: (e.sources || []).map((x) => x.node && (x.node.nodeName + "." + (x.node.className || "") + " " + JSON.stringify([x.previousRect.x, x.previousRect.y, x.currentRect.x, x.currentRect.y, x.previousRect.height, x.currentRect.height]))) }); } }).observe({ type: "layout-shift", buffered: true });
};
const boxes = (p) => p.evaluate(() => [...document.querySelectorAll("main *:not(.rv-btn):not(.rv-pop):not(.rv-pop *):not(.rv-bar):not(.rv-bar *):not(.rv-layer):not(.rv-layer *)")]
  .filter((e) => !e.closest(".rv-pop, .rv-bar, .rv-layer, .rv-btn")).slice(0, 4000)
  .map((e) => { const r = e.getBoundingClientRect(); return [Math.round(r.x + scrollX), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)].join(","); }).join(";"));

try {
  for (const [name, viewport, touch] of [["desktop", { width: 1280, height: 900 }, false], ["phone", { width: 390, height: 844 }, true]]) {
    const ctx = await browser.newContext({ viewport, acceptDownloads: true, hasTouch: touch, isMobile: touch });
    const errs = [], net = [];
    const p = await ctx.newPage();
    watch(p, errs, net);
    await p.addInitScript(clsInit);

    // entry point: three sections, no review asset
    await p.goto(base + "/", { waitUntil: "load" });
    const hrefs = await p.$$eval(".sections a.go", (as) => as.map((a) => a.getAttribute("href")));
    check(JSON.stringify(hrefs) === JSON.stringify(["ref/", "ref/guide/", "examples/"]), `${name}: entry links the reference, guide and examples (${hrefs})`);
    for (const h of hrefs) {
      await p.goto(base + "/", { waitUntil: "load" });
      await p.click(`.sections a.go[href="${h}"]`);
      await p.waitForLoadState("load");
      const title = await p.title();
      check(p.url() === base + "/" + h && !/404/.test(title), `${name}: entry → ${h} (${title})`);
      check(await p.evaluate(() => !document.querySelector(".rv-btn, .rv-bar") && !document.getElementById("rv-plane-css")), `${name}: ${h} shows no review controls before they are asked for`);
      const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      check(sw[0] <= sw[1], `${name}: ${h} no horizontal overflow (${sw})`);
    }
    check(!net.some((u) => /review\.(js|css)/.test(u)), `${name}: no review asset requested before activation`);

    // the consolidated data model: every kind, every representative case and
    // every port by deep link
    for (const port of PORTS) {
      await p.goto(`${base}/ref/language/?lang=${port}`, { waitUntil: "load" });
      const s = await p.evaluate(() => {
        const vis = [...document.querySelectorAll(".pv")].filter((e) => e.offsetParent !== null);
        return {
          port: document.documentElement.dataset.port,
          checked: document.querySelector('input[name="yay-binding"]:checked')?.value,
          visible: [...new Set(vis.map((e) => e.dataset.port))],
          shown: vis.length,
          labels: vis.map((e) => e.querySelector(".label")?.textContent || "").filter(Boolean).slice(0, 1),
          yay: [...document.querySelectorAll(".case .pair > div:first-child pre")].filter((e) => e.offsetParent !== null).length,
          headings: [...document.querySelectorAll("main h2")].map((e) => e.id),
          cases: document.querySelectorAll("main .case.yay").length,
          articles: [...document.querySelectorAll("main a.more")].map((a) => a.getAttribute("href")),
          note: vis.find((e) => e.tagName === "P")?.querySelector("a")?.getAttribute("href"),
        };
      });
      check(s.port === port && s.checked === port && s.visible.length === 1 && s.visible[0] === port && s.shown > 1 && s.yay === 12,
        `${name}: data model ?lang=${port} shows ${s.shown} ${port} blocks only, ${s.yay} YAY sources shared, radio checked (${s.labels[0] || "-"}; ${s.note})`);
      check(JSON.stringify(s.headings) === JSON.stringify(ANCHORS) && s.cases === 12,
        `${name}: all twelve data-model anchors and representative cases (${s.headings}; ${s.cases})`);
      check(s.articles.length === 4 && ARTICLES.every((a) => s.articles.some((h) => h.endsWith(`/language/${a}/`))),
        `${name}: all four extended articles linked (${s.articles})`);
      if (s.note) {
        const r = await p.request.get(new URL(s.note, p.url()).href);
        check(r.ok(), `${name}: ${port}'s binding link resolves (${s.note})`);
      }
    }
    check(await p.evaluate(() => document.querySelectorAll(".pv").length > 0), `${name}: selector present`);

    // a fresh browser: the default, keyboard choice, carried across navigation
    const c2 = await browser.newContext({ viewport, hasTouch: touch, isMobile: touch });
    const q = await c2.newPage();
    watch(q, errs, net);
    await q.goto(`${base}/ref/language/`, { waitUntil: "load" });
    check(await q.evaluate(() => document.documentElement.dataset.port) === "js", `${name}: default is JavaScript`);
    await q.focus('input[name="yay-binding"]:checked');
    await q.keyboard.press("ArrowLeft");
    const k = await q.evaluate(() => [document.documentElement.dataset.port, location.search]);
    check(k[0] === "rust" && k[1] === "?lang=rust", `${name}: ArrowLeft from JavaScript picks Rust and the URL says so (${k})`);
    await q.keyboard.press("ArrowRight"); await q.keyboard.press("ArrowRight");
    check(await q.evaluate(() => document.documentElement.dataset.port) === "python", `${name}: arrows move along the ports (python)`);
    // navigate by the sidebar (desktop) or the menu (phone)
    if (touch) {
      await q.click("button.sl-menu-button");
      await q.waitForTimeout(200);
    }
    let n;
    for (const article of ARTICLES) {
      await q.click(`#starlight__sidebar a[href$="${article}/"]`);
      await q.waitForLoadState("load");
      n = await q.evaluate(() => [location.pathname.replace(/.*\/ref\//, ""), location.search, document.documentElement.dataset.port, document.querySelector('input[name="yay-binding"]:checked')?.value, document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      check(n[0].endsWith(`language/${article}/`) && n[1] === "?lang=python" && n[2] === "python" && n[3] === "python" && n[4] <= n[5],
        `${name}: ${touch ? "menu" : "sidebar"} reaches ${article}, keeps the choice and fits (${n})`);
      if (touch && article !== ARTICLES.at(-1)) { await q.click("button.sl-menu-button"); await q.waitForTimeout(200); }
    }
    // away to a non-language page and back by its sidebar
    if (touch) { await q.click("button.sl-menu-button"); await q.waitForTimeout(200); }
    await q.click('#starlight__sidebar a[href$="lib/go/"]');
    await q.waitForLoadState("load");
    if (touch) { await q.click("button.sl-menu-button"); await q.waitForTimeout(200); }
    await q.click('#starlight__sidebar a[href$="/language/"]');
    await q.waitForLoadState("load");
    n = await q.evaluate(() => [location.search, document.documentElement.dataset.port]);
    check(n[0] === "?lang=python" && n[1] === "python", `${name}: back on a language page from a library page, still python (${n})`);
    // a deep link overrides the kept choice
    await q.goto(`${base}/ref/language/?lang=c#reference`, { waitUntil: "load" });
    check(await q.evaluate(() => document.documentElement.dataset.port === "c" && location.hash === "#reference"), `${name}: an anchored deep link overrides the kept choice`);
    const ov = await q.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth, document.querySelector(".port-picker").getBoundingClientRect().right]);
    check(ov[0] <= ov[1] && ov[2] <= ov[1], `${name}: language page and picker fit (${ov})`);
    await q.screenshot({ path: path.join(out, `${name}-selector.png`) });
    await c2.close();

    // Every removed article URL remains a useful compatibility destination
    // and points to the exact consolidated anchor(s).
    for (const [old, anchors] of Object.entries(FORMER)) {
      const r = await p.request.get(`${base}/ref/language/${old}/`);
      const html = await r.text();
      check(r.ok() && anchors.every((a) => html.includes(`language/#${a}`)),
        `${name}: former ${old} resolves to ${anchors.join(", ")}`);
    }

    // Review export and reload on the consolidated page, every retained
    // article and the guide/examples sections inherited from the surface.
    const pages = ["ref/language/?lang=go", ...ARTICLES.map((a) => `ref/language/${a}/?lang=go`), "ref/guide/", "examples/"];
    for (const [i, pg] of pages.entries()) {
      const r = await ctx.newPage();
      watch(r, errs, net);
      await r.addInitScript(clsInit);
      await r.goto(`${base}/${pg}`, { waitUntil: "load" });
      await r.waitForTimeout(300);
      const before = await boxes(r);
      const cls0 = await r.evaluate(() => window.__cls);
      if (touch) {
        await r.goto(`${base}/${pg}${pg.includes("?") ? "&" : "?"}review`, { waitUntil: "load" });
      } else {
        await r.locator("main h1, main h2").first().focus().catch(() => {});
        await r.evaluate(() => document.activeElement && document.activeElement.blur());
        await r.keyboard.press("Shift+R");
      }
      await r.waitForFunction(() => window.reviewPlane && document.querySelector(".rv-bar"), null, { timeout: 15000 });
      await r.waitForTimeout(300);
      const after = await boxes(r);
      check(before === after, `${name}: ${pg} activating the plane moves no box`);
      const blocks = await r.evaluate(() => window.reviewPlane.blocks.length);
      const key0 = await r.evaluate(() => window.reviewPlane.storageKey);
      // mark the first visible paragraph
      const para = r.locator("main p:visible").first();
      await para.scrollIntoViewIfNeeded();
      const b = await para.boundingBox();
      await r.evaluate(() => { window.__step = "hover"; });
      if (touch) await r.touchscreen.tap(b.x + 10, b.y + 6); else await r.mouse.move(b.x + 10, b.y + 6);
      await r.waitForTimeout(200);
      await r.evaluate(() => { window.__step = "open"; });
      await r.click(".rv-btn.rv-show", { force: true });
      await r.click('.rv-pop .rv-v[data-v="revise"]', { force: true });
      await r.locator(".rv-pop textarea").pressSequentially(`Note ${i} ${name}.`);
      await r.click(".rv-pop .rv-x", { force: true });
      await r.evaluate(() => { window.__step = "page"; });
      await r.click(".rv-page", { force: true });
      await r.locator(".rv-pop textarea").pressSequentially("Whole page.");
      await r.click(".rv-pop .rv-x", { force: true });
      await r.evaluate(() => { window.__step = "download"; });
      const [dl] = await Promise.all([r.waitForEvent("download"), r.click(".rv-download", { force: true })]);
      const file = path.join(out, `${name}-${i}-review.yay`);
      await dl.saveAs(file);
      const text = fs.readFileSync(file, "utf8");
      const store = await r.evaluate(() => JSON.parse(localStorage.getItem(window.reviewPlane.storageKey)).annotations);
      const cls = await r.evaluate(() => [window.__cls, window.__shifts]);
      check(cls[0] - cls0 === 0, `${name}: ${pg} CLS 0 through activation, hover, mark, note, page note and download (${cls[0] - cls0} ${cls[0] - cls0 ? JSON.stringify(cls[1]) : ""})`);
      const head = text.split("\n").slice(0, 4).join(" | ");
      check(/^format: "yay-3-reference-review"\n/.test(text) && Object.keys(store).length === 2, `${name}: ${pg} ${blocks} blocks; file ${head}; 2 marks`);
      const y = spawnSync(process.env.YAY_BIN, ["-f", "yay", "-t", "yson", file], { encoding: "utf8" });
      check(y.status === 0, `${name}: ${pg} the file is strict YAY to binyay`);
      // marks kept across pages: away and back
      await r.goto(`${base}/${pages[(i + 1) % 3]}`, { waitUntil: "load" });
      await r.goto(`${base}/${pg}`, { waitUntil: "load" });
      await r.waitForFunction(() => window.reviewPlane, null, { timeout: 15000 });
      const kept = await r.evaluate(() => [window.reviewPlane.storageKey, document.querySelectorAll(".rv-dot").length, Object.keys(JSON.parse(localStorage.getItem(window.reviewPlane.storageKey)).annotations).length]);
      check(kept[0] === key0 && kept[2] === 2 && kept[1] >= 1, `${name}: ${pg} marks kept after leaving and coming back, plane on for the session (${kept})`);
      // reload the file into a fresh browser
      const c3 = await browser.newContext({ viewport, hasTouch: touch, isMobile: touch });
      const r3 = await c3.newPage();
      watch(r3, errs, net);
      await r3.goto(`${base}/${pg}${pg.includes("?") ? "&" : "?"}review`, { waitUntil: "load" });
      await r3.waitForFunction(() => window.reviewPlane, null, { timeout: 15000 });
      await r3.setInputFiles(".rv-load", file);
      await r3.waitForFunction(() => /Loaded/.test(document.querySelector(".rv-status").textContent));
      const store3 = await r3.evaluate(() => JSON.parse(localStorage.getItem(window.reviewPlane.storageKey)).annotations);
      check(JSON.stringify(store3) === JSON.stringify(store) || JSON.stringify(Object.keys(store3).sort()) === JSON.stringify(Object.keys(store).sort()), `${name}: ${pg} the file loads back into a fresh browser, same keys`);
      await c3.close();
      await r.close();
    }
    const outside = [...new Set(net.filter((u) => !u.startsWith(base) && !u.startsWith("data:") && !u.startsWith("blob:")))];
    check(outside.length === 0, `${name}: no request outside the surface (${outside.slice(0, 5)})`);
    const e = [...new Set(errs)];
    check(e.length === 0, `${name}: no console or page error (${e.slice(0, 5).join(" || ")})`);
    await ctx.close();
  }
} finally {
  await browser.close();
}
console.log(fails ? `${fails} FAILED` : "all passed");
process.exit(fails ? 1 : 0);
