// Reads every case in test/yay and test/nay with the JavaScript port and
// prints one JSON line per case: the value it reads, in the canonical form
// that every observe driver shares, or the whole message of its error.
// Usage: node observe.mjs <repo>

import fs from "node:fs";
import path from "node:path";

const root = path.resolve(process.argv[2]);
const { parseYay, reference, isTagged, isReference, isSymbol } = await import(
  path.join(root, "js/libyay/yay.js")
);

const hex = (s) => Buffer.from(s, "utf8").toString("hex");

const f64 = (v) => {
  if (Number.isNaN(v)) return "nan";
  const view = new DataView(new ArrayBuffer(8));
  view.setFloat64(0, v);
  return view.getBigUint64(0).toString(16).padStart(16, "0");
};

const canon = (v) => {
  if (v === undefined) return ["undefined"];
  if (v === null) return ["null"];
  if (typeof v === "boolean") return ["bool", v];
  if (typeof v === "bigint") return ["int", v.toString()];
  if (typeof v === "number") return ["float", f64(v)];
  if (typeof v === "string") return ["str", hex(v)];
  if (v instanceof Uint8Array)
    return ["bytes", Buffer.from(v).toString("hex")];
  if (Array.isArray(v)) return ["array", v.map(canon)];
  if (isReference(v)) return ["ref", hex(v.reference)];
  if (isSymbol(v)) return ["symbol", hex(v[Symbol.toStringTag])];
  if (isTagged(v)) return ["tag", hex(v[Symbol.toStringTag]), canon(v.payload)];
  return ["object", Object.keys(v).map((k) => [hex(k), canon(v[k])])];
};

// The JavaScript suite's own reader for .nay files: UTF-8 without replacing
// surrogate code points, and a BOM put back for unicode-invalid-bom.
const decodeUtf8 = (bytes) => {
  let s = "";
  let i = 0;
  const cont = (k) => i + k < bytes.length && (bytes[i + k] & 0xc0) === 0x80;
  while (i < bytes.length) {
    const b = bytes[i];
    let c;
    let n;
    if (b < 0x80) [c, n] = [b, 1];
    else if (b >= 0xc0 && b < 0xe0 && cont(1))
      [c, n] = [((b & 0x1f) << 6) | (bytes[i + 1] & 0x3f), 2];
    else if (b >= 0xe0 && b < 0xf0 && cont(1) && cont(2))
      [c, n] = [
        ((b & 0x0f) << 12) |
          ((bytes[i + 1] & 0x3f) << 6) |
          (bytes[i + 2] & 0x3f),
        3,
      ];
    else if (b >= 0xf0 && b < 0xf8 && cont(1) && cont(2) && cont(3))
      [c, n] = [
        ((b & 0x07) << 18) |
          ((bytes[i + 1] & 0x3f) << 12) |
          ((bytes[i + 2] & 0x3f) << 6) |
          (bytes[i + 3] & 0x3f),
        4,
      ];
    else [c, n] = [b, 1];
    s += c >= 0xd800 && c <= 0xdfff ? String.fromCharCode(c) : String.fromCodePoint(c);
    i += n;
  }
  return s;
};

for (const dir of ["yay", "nay"]) {
  const names = fs
    .readdirSync(path.join(root, "test", dir))
    .filter((n) => n.endsWith(`.${dir}`))
    .sort();
  for (const name of names) {
    const base = name.slice(0, -4);
    const file = path.join(root, "test", dir, name);
    let source;
    if (dir === "yay") source = fs.readFileSync(file, "utf8");
    else {
      source = decodeUtf8(new Uint8Array(fs.readFileSync(file)));
      if (base === "unicode-invalid-bom") source = "\uFEFF" + source;
    }
    const line = { case: `${dir}/${base}` };
    try {
      line.value = canon(parseYay(source, { filename: name, decodeReference: reference }));
    } catch (error) {
      line.error = String(error.message).trim();
    }
    process.stdout.write(JSON.stringify(line) + "\n");
  }
}
