// Data model parity with OCapN and Endo (doc/design/ocapn-endo-parity.md):
// one case for each row of § 1's table that YAY holds. Each value is read
// from YAY, carried to YSON by binyay, into CapData through the bridge, and
// decoded by @endo/marshal's makeMarshal into a passable, then encoded by
// makeMarshal, carried back through the bridge to YSON, written as YAY by
// binyay and read again. Both the passable and the value read back are
// compared with the first by OCapN's Pass Invariant Equality: Object.is for
// numbers, byte for byte for bytes, by name for symbols and references.
//
// The two known exceptions are marked as § 3 says: -0 decodes as -0 but
// Endo's smallcaps encoder writes it back as 0; and byteArray needs an
// @endo/marshal with endojs/endo#2871, so the bytes row is skipped, with
// that reason, while the installed version refuses "*".
//
// The test needs the @endo/init and @endo/marshal dev dependencies and a
// built binyay: YAY_BIN, or rust/target/{release,debug}/yay. A local run
// without binyay skips and says why.

import { describe, it } from "node:test";
import assert from "node:assert";
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";

import "@endo/init";
import { Far, passStyleOf } from "@endo/marshal";

import {
  parseYay,
  isSymbol,
  isTagged,
  isReference,
  reference,
  ysonToCapData,
  capDataToYson,
} from "./yay.js";
import { makeSmallcapsMarshal } from "./endo-test-helper.js";

const yayBin = [
  process.env.YAY_BIN,
  fileURLToPath(new URL("../../rust/target/release/yay", import.meta.url)),
  fileURLToPath(new URL("../../rust/target/debug/yay", import.meta.url)),
].find((path) => path && existsSync(path));
const skip = yayBin
  ? undefined
  : "no binyay: set YAY_BIN or run cargo build -p binyay in rust/";
if (skip) {
  console.log(`parity.test.js: skipped: ${skip}`);
}

/** binyay, from one format to another. */
const transcode = (from, to, input) =>
  execFileSync(yayBin, ["-f", from, "-t", to], { input, encoding: "utf8" });

const read = (yay) =>
  parseYay(yay, { bytes: "immutable", decodeReference: reference });

/** Bytes, from a Uint8Array or an (immutable) ArrayBuffer, as hex. */
function hex(bytes) {
  const view =
    bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes.slice(0));
  return Array.from(view, (b) => b.toString(16).padStart(2, "0")).join("");
}

const PASS_STYLE = Symbol.for("passStyle");

/**
 * A value, from YAY or from Endo, as plain data whose deep equality is
 * OCapN's Pass Invariant Equality. A remotable is named by its URI.
 * @param {unknown} value
 * @param {Map<unknown, string>} uriOf
 */
function canon(value, uriOf) {
  switch (typeof value) {
    case "undefined":
      return ["undefined"];
    case "boolean":
      return ["boolean", value];
    case "number":
      // Object.is: -0 is not 0, and NaN is NaN
      return ["number", Object.is(value, -0) ? "-0" : String(value)];
    case "bigint":
      return ["integer", String(value)];
    case "string":
      return ["string", value];
    case "symbol":
      return ["symbol", Symbol.keyFor(value) ?? value.description];
    default:
  }
  if (value === null) return ["null"];
  if (isSymbol(value)) return ["symbol", value[Symbol.toStringTag]];
  if (isReference(value)) return ["reference", value.reference];
  if (uriOf.has(value)) return ["reference", uriOf.get(value)];
  if (value instanceof Uint8Array || value instanceof ArrayBuffer) {
    return ["bytes", hex(value)];
  }
  if (Array.isArray(value)) {
    return ["list", ...value.map((item) => canon(item, uriOf))];
  }
  if (isTagged(value) || value[PASS_STYLE] === "tagged") {
    return [
      "tagged",
      value[Symbol.toStringTag],
      canon(/** @type {{payload: unknown}} */ (value).payload, uriOf),
    ];
  }
  const keys = Object.keys(value).sort();
  assert.deepStrictEqual(
    Reflect.ownKeys(value)
      .filter((k) => typeof k === "string")
      .sort(),
    keys,
    "a record has only enumerable string keys",
  );
  return ["struct", keys.map((k) => [k, canon(value[k], uriOf)])];
}

/** A marshal whose slots are URIs, a remotable for each. */
function makeUriMarshal() {
  const byUri = new Map();
  const uriOf = new Map();
  const convertSlotToVal = (uri, iface) => {
    if (!byUri.has(uri)) {
      const remotable = Far(iface ?? "Reference", {});
      byUri.set(uri, remotable);
      uriOf.set(remotable, uri);
    }
    return byUri.get(uri);
  };
  const convertValToSlot = (val) => uriOf.get(val);
  const marshal = makeSmallcapsMarshal(convertValToSlot, convertSlotToVal);
  return { ...marshal, uriOf };
}

/**
 * The trip: YAY, YSON, CapData, a passable, CapData, YSON, YAY, and the
 * values at each end.
 * @param {string} yay
 */
function trip(yay) {
  const { fromCapData, toCapData, uriOf } = makeUriMarshal();
  const value = read(yay);
  const yson = transcode("yay", "yson", yay);
  const passable = fromCapData(
    ysonToCapData(yson, { decodeReference: (uri) => uri }),
  );
  passStyleOf(passable); // a passable, or this throws
  const ysonBack = capDataToYson(toCapData(passable));
  const back = read(transcode("yson", "yay", ysonBack));
  return {
    value: canon(value, uriOf),
    passable: canon(passable, uriOf),
    back: canon(back, uriOf),
    raw: { value, passable, back },
  };
}

const big = 2n ** 200n;

// [§ 1 row, YAY document, the value as canon gives it]
const rows = [
  ["undefined", "undefined\n", ["undefined"]],
  ["null", "null\n", ["null"]],
  ["boolean true", "true\n", ["boolean", true]],
  ["boolean false", "false\n", ["boolean", false]],
  ["a float", "1.5\n", ["number", "1.5"]],
  ["NaN", "nan\n", ["number", "NaN"]],
  ["infinity", "infinity\n", ["number", "Infinity"]],
  ["-infinity", "-infinity\n", ["number", "-Infinity"]],
  ["a 200-bit integer", `${big}\n`, ["integer", `${big}`]],
  ["a negative 200-bit integer", `-${big}\n`, ["integer", `-${big}`]],
  ["a small integer", "-7\n", ["integer", "-7"]],
  ["a string", "'hello'\n", ["string", "hello"]],
  [
    "a string with astral characters",
    '"\\u{1F600} \u{1D11E}"\n',
    ["string", "\u{1F600} \u{1D11E}"],
  ],
  ["a symbol", "(iterator)\n", ["symbol", "iterator"]],
  [
    "an array",
    "[1, 'two', null, undefined]\n",
    ["list", ["integer", "1"], ["string", "two"], ["null"], ["undefined"]],
  ],
  [
    "a record with an undefined member",
    "a: undefined\nb: 1\n",
    [
      "struct",
      [
        ["a", ["undefined"]],
        ["b", ["integer", "1"]],
      ],
    ],
  ],
  [
    "a tagged value",
    "[1, (s)] (t)\n",
    ["tagged", "t", ["list", ["integer", "1"], ["symbol", "s"]]],
  ],
  [
    "a reference through the bridge",
    "icon: <https://example.com/cat.png> (image/png)\n" +
      "again: <https://example.com/cat.png>\n",
    [
      "struct",
      [
        ["again", ["reference", "https://example.com/cat.png"]],
        [
          "icon",
          ["tagged", "image/png", ["reference", "https://example.com/cat.png"]],
        ],
      ],
    ],
  ],
];

describe("parity with OCapN and Endo: each § 1 row", { skip }, () => {
  for (const [name, yay, expected] of rows) {
    it(`${name}: exact through YSON and makeMarshal and back`, () => {
      const { value, passable, back } = trip(yay);
      assert.deepStrictEqual(value, expected, "read from YAY");
      assert.deepStrictEqual(passable, expected, "decoded by makeMarshal");
      assert.deepStrictEqual(back, expected, "read back from YAY");
    });
  }

  it("a record with an undefined member keeps the key at each end", () => {
    const { raw } = trip("a: undefined\n");
    for (const v of [raw.value, raw.passable, raw.back]) {
      assert.ok(Object.hasOwn(v, "a"));
      assert.strictEqual(v.a, undefined);
    }
  });

  it("a reference through the bridge is one remotable per URI", () => {
    const { raw } = trip(
      "icon: <https://example.com/cat.png> (image/png)\n" +
        "again: <https://example.com/cat.png>\n",
    );
    assert.strictEqual(passStyleOf(raw.passable.again), "remotable");
    assert.strictEqual(raw.passable.again, raw.passable.icon.payload);
  });

  // § 3: YAY, OCapN and Endo's passStyleOf keep -0. Smallcaps decodes the
  // -0 YSON writes as -0, but Endo's encoder writes it back as 0
  // (encodeToSmallcaps.js, "replacing -0 with 0"). When Endo preserves it
  // (endojs/endo#1602), the last assertion fails: make -0 an exact row.
  it("-0: exact into Endo; Endo's encoder brings it back as 0 (§ 3)", () => {
    const { value, passable, back } = trip("-0.0\n");
    assert.deepStrictEqual(value, ["number", "-0"], "read from YAY");
    assert.deepStrictEqual(
      passable,
      ["number", "-0"],
      "decoded by makeMarshal",
    );
    assert.deepStrictEqual(back, ["number", "0"], "Endo's encoder: -0 as 0");
  });

  // § 3: YSON writes bytes as smallcaps "*<hex>", which endojs/endo#2871
  // implements; an @endo/marshal without it refuses "*".
  it('bytes, as an immutable ArrayBuffer (bytes: "immutable")', (t) => {
    const yay = "<ff0080>\n";
    const value = read(yay);
    assert.ok(value instanceof ArrayBuffer, "bytes: immutable");
    assert.strictEqual(hex(value), "ff0080");
    let result;
    try {
      result = trip(yay);
    } catch (error) {
      if (/reserved for future use|not yet implemented/.test(`${error}`)) {
        t.skip(
          "byteArray needs @endo/marshal with endojs/endo#2871 " +
            `(installed: ${error.message})`,
        );
        return;
      }
      throw error;
    }
    const expected = ["bytes", "ff0080"];
    assert.deepStrictEqual(result.value, expected);
    assert.deepStrictEqual(result.passable, expected);
    assert.deepStrictEqual(result.back, expected);
  });

  it("every row at once, in one record", () => {
    // The one-line documents, each a member; -0 is left out (§ 3)
    const inline = rows.filter(([, doc]) => !doc.trim().includes("\n"));
    const key = (i) => `k${String(i).padStart(2, "0")}`;
    const yay = inline
      .map(([, doc], i) => `${key(i)}: ${doc.trim()}`)
      .join("\n");
    const expected = ["struct", inline.map(([, , e], i) => [key(i), e])];
    const { value, passable, back } = trip(`${yay}\n`);
    assert.deepStrictEqual(value, expected);
    assert.deepStrictEqual(passable, expected);
    assert.deepStrictEqual(back, expected);
  });
});
