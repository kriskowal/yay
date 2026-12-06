// Evaluates each JavaScript expected-value fixture in a directory and prints
// a canonical JSON form of every value, keyed by case name, so that
// gen-examples-page.py can compare the JavaScript and Python fixtures.
// Usage: node canon-js.mjs <test/js>

import fs from "node:fs";
import path from "node:path";

const dir = process.argv[2];

const TAG = Symbol("tag");
const REF = Symbol("ref");
const SYM = Symbol("symbol");
const tagged = (tag, value) => ({ [TAG]: tag, value });
const reference = (uri) => ({ [REF]: uri });
const symbol = (name) => ({ [SYM]: name });

const canon = (v) => {
  if (v === undefined) return ["undefined"];
  if (v === null) return ["null"];
  if (typeof v === "boolean") return ["bool", v];
  if (typeof v === "bigint") return ["int", v.toString()];
  if (typeof v === "number") {
    if (Number.isNaN(v)) return ["float", "nan"];
    if (v === Infinity) return ["float", "inf"];
    if (v === -Infinity) return ["float", "-inf"];
    if (Object.is(v, -0)) return ["float", "-0.0"];
    return ["float", String(v)];
  }
  if (typeof v === "string") return ["str", v];
  if (v instanceof Uint8Array) {
    return ["bytes", Buffer.from(v).toString("hex")];
  }
  if (Array.isArray(v)) return ["array", v.map(canon)];
  if (TAG in v) return ["tag", v[TAG], canon(v.value)];
  if (REF in v) return ["ref", v[REF]];
  if (SYM in v) return ["symbol", v[SYM]];
  return [
    "object",
    Object.keys(v)
      .sort()
      .map((k) => [k, canon(v[k])]),
  ];
};

const out = {};
for (const name of fs.readdirSync(dir).sort()) {
  if (!name.endsWith(".js")) continue;
  const src = fs.readFileSync(path.join(dir, name), "utf8");
  const base = name.slice(0, -3);
  try {
    const value = new Function("tagged", "reference", "symbol", `return (${src});`)(
      tagged,
      reference,
      symbol,
    );
    out[base] = { value: canon(value) };
  } catch (error) {
    out[base] = { error: String(error) };
  }
}
process.stdout.write(JSON.stringify(out));
