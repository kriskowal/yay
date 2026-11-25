// Lone surrogates at every boundary: YAY strings, keys, tags and symbol
// names are Unicode scalar values, as OCapN's are, so a string with an
// unpaired UTF-16 surrogate is refused wherever one could come in: the
// constructors, the YSON-to-CapData transcode and the CapData bridge, at any
// depth, including the names a value carries in non-enumerable properties
// (a tagged value's tag and a symbol record's name, Symbol.toStringTag).
// The parser's refusal is the shared corpus's (test/nay).

import { describe, it } from "node:test";
import assert from "node:assert";
import { execFileSync } from "node:child_process";

import "@endo/init";
import { makeTagged } from "@endo/marshal";

import * as yay from "./yay.js";

// Through the namespace, so that the rest of the file still runs against a
// tree without the helper.
const {
  symbol,
  tagged,
  reference,
  isWellFormedString,
  ysonToCapData,
  capDataToYson,
} = yay;

const LONE = [
  ["a high surrogate", "\uD800"],
  ["a low surrogate", "\uDC00"],
];

const refused = (f, label) =>
  assert.throws(
    f,
    /^(?:Type)?Error: Illegal surrogate|Illegal surrogate/,
    label,
  );

/**
 * A symbol record built by hand, in the shape Endo's reified symbols use,
 * so that its name never passes through this library's constructor.
 */
const symbolRecord = (name) =>
  Object.freeze(
    Object.create(Object.prototype, {
      [Symbol.for("passStyle")]: { value: "symbol" },
      [Symbol.toStringTag]: { value: name },
    }),
  );

/**
 * A tagged value built by hand in the shape of Endo's makeTagged, which
 * this @endo/marshal would refuse to build over a symbol record.
 */
const taggedRecord = (tag, payload) =>
  Object.freeze(
    Object.create(Object.prototype, {
      [Symbol.for("passStyle")]: { value: "tagged" },
      [Symbol.toStringTag]: { value: tag },
      payload: { value: payload, enumerable: true },
    }),
  );

/** Each way a bad name may be nested: in a tagged value, array and record. */
const nestings = [
  ["in a tagged value", (v) => taggedRecord("inner", v)],
  ["in an array", (v) => [v]],
  ["in a record", (v) => ({ a: v })],
  ["two deep", (v) => [{ a: taggedRecord("inner", [v]) }]],
];

describe("isWellFormedString", () => {
  it("accepts well-formed strings, astral characters included", () => {
    for (const s of ["", "a", "\u{1F600}", "😀", "é"]) {
      assert.equal(isWellFormedString(s), true, JSON.stringify(s));
    }
  });

  it("refuses lone surrogates anywhere in the string", () => {
    for (const s of [
      "\uD800",
      "\uDC00",
      "a\uD800",
      "\uDC00b",
      "\uDE00\uD83D",
    ]) {
      assert.equal(isWellFormedString(s), false, JSON.stringify(s));
    }
  });

  it("refuses a non-string that coerces to a well-formed string", () => {
    for (const v of [{ toString: () => "a" }, ["a"], 1, null, undefined]) {
      assert.equal(isWellFormedString(v), false, String(v));
    }
  });

  it("agrees without String.prototype.isWellFormed", () => {
    // @endo/init has frozen String.prototype here, so the fallback runs in
    // a child Node without it.
    const script = `
      delete String.prototype.isWellFormed;
      const { isWellFormedString: ok, symbol } = await import(${JSON.stringify(
        new URL("./yay.js", import.meta.url).href,
      )});
      const results = [
        ok("\\u{1F600}"), ok("a\\uD800"), ok("\\uDC00"),
        ok({ toString: () => "a" }),
      ];
      let threw = false;
      try { symbol("\\uD800"); } catch (e) { threw = /Illegal surrogate/.test(e.message); }
      console.log(JSON.stringify([typeof String.prototype.isWellFormed, ...results, threw]));
    `;
    const out = execFileSync(
      process.execPath,
      ["--input-type=module", "-e", script],
      { encoding: "utf8" },
    );
    assert.deepStrictEqual(JSON.parse(out), [
      "undefined",
      true,
      false,
      false,
      false,
      true,
    ]);
  });
});

describe("lone surrogates through the constructors", () => {
  for (const [what, lone] of LONE) {
    it(`refuses ${what} as a direct tag, name, string or reference`, () => {
      refused(() => tagged(lone, null), "tag");
      refused(() => symbol(lone), "symbol name");
      refused(() => tagged("t", `a${lone}`), "payload string");
      refused(() => reference(`https://example.com/${lone}`), "reference");
    });

    for (const [where, nest] of nestings) {
      it(`refuses ${what} as an Endo tagged value's tag ${where}`, () => {
        refused(() => tagged("outer", nest(makeTagged(lone, null))));
      });
      it(`refuses ${what} as a symbol name ${where}`, () => {
        refused(() => tagged("outer", nest(symbolRecord(lone))));
      });
      it(`refuses ${what} as a record key ${where}`, () => {
        refused(() => tagged("outer", nest({ [lone]: 1 })));
      });
      it(`refuses ${what} as a string ${where}`, () => {
        refused(() => tagged("outer", nest(`x${lone}`)));
      });
    }

    it(`refuses ${what} as the tag of a tagged value in a tagged value`, () => {
      refused(() => tagged("outer", makeTagged(lone, null)));
    });
  }

  it("accepts well-formed names at every depth", () => {
    const ok = tagged("outer", [
      { "\u{1F600}": taggedRecord("in\u{1F600}", symbolRecord("s\u{1F600}")) },
    ]);
    assert.equal(ok[Symbol.toStringTag], "outer");
  });
});

/** The smallcaps body of a plain JSON value. */
const body = (value) => `#${JSON.stringify(value)}`;

/** Each way a bad name may sit in a smallcaps body, nested. */
const bodies = (lone) => [
  [
    "a tag in a tagged value",
    { "#tag": "outer", payload: { "#tag": lone, payload: null } },
  ],
  ["a tag in an array", [{ "#tag": lone, payload: null }]],
  ["a tag in a record", { a: { "#tag": lone, payload: null } }],
  ["a symbol in a tagged value", { "#tag": "outer", payload: `%${lone}` }],
  ["a symbol in an array", [`%${lone}`]],
  ["a symbol in a record", { a: `%${lone}` }],
  ["a record key", { a: { [lone]: 1 } }],
  [
    "a record key in a tagged value",
    { "#tag": "outer", payload: { [lone]: 1 } },
  ],
  ["a string in an array", [`x${lone}`]],
];

describe("lone surrogates through the CapData bridge", () => {
  for (const [what, lone] of LONE) {
    for (const [where, value] of bodies(lone)) {
      it(`capDataToYson refuses ${what} as ${where}`, () => {
        refused(() => capDataToYson({ body: body(value), slots: [] }));
      });
      it(`ysonToCapData refuses ${what} as ${where}`, () => {
        refused(() => ysonToCapData(JSON.stringify(value)));
      });
    }

    it(`capDataToYson refuses ${what} in a slot's URI`, () => {
      refused(() =>
        capDataToYson({ body: body(["$0"]), slots: [`https://a/${lone}`] }),
      );
    });
  }

  it("still carries well-formed astral names", () => {
    const value = {
      "\u{1F600}": {
        "#tag": "t\u{1F600}",
        payload: ["%s\u{1F600}", "x\u{1F600}"],
      },
    };
    const yson = capDataToYson({ body: body(value), slots: [] });
    assert.deepStrictEqual(JSON.parse(yson), value);
    assert.deepStrictEqual(ysonToCapData(JSON.stringify(value)), {
      body: body(value),
      slots: [],
    });
  });
});
