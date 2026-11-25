import { describe, it } from "node:test";
import assert from "node:assert";
import { isDeepStrictEqual } from "node:util";

import { isSymbol, isTagged, parseYay, symbol, tagged } from "./yay.js";

const PASS_STYLE = Symbol.for("passStyle");

describe("symbols: the model", () => {
  it("has exactly the frozen symbol-record shape", () => {
    const value = symbol("method-name");
    assert.strictEqual(Object.getPrototypeOf(value), Object.prototype);
    assert.ok(Object.isFrozen(value));
    assert.deepStrictEqual(Reflect.ownKeys(value), [
      PASS_STYLE,
      Symbol.toStringTag,
    ]);
    assert.deepStrictEqual(Object.getOwnPropertyDescriptors(value), {
      [PASS_STYLE]: {
        value: "symbol",
        enumerable: false,
        writable: false,
        configurable: false,
      },
      [Symbol.toStringTag]: {
        value: "method-name",
        enumerable: false,
        writable: false,
        configurable: false,
      },
    });
    assert.ok(isSymbol(value));
    assert.ok(!isTagged(value));
  });

  it("requires a string name and accepts the empty name", () => {
    assert.throws(() => symbol(1), TypeError);
    assert.strictEqual(symbol("")[Symbol.toStringTag], "");
    assert.deepStrictEqual(parseYay("()\n"), symbol(""));
  });

  it("recognizes exactly the symbol-record shape", () => {
    const withThirdKey = Object.freeze(
      Object.create(Object.prototype, {
        [PASS_STYLE]: { value: "symbol" },
        [Symbol.toStringTag]: { value: "x" },
        extra: { value: true },
      }),
    );
    const enumerableName = Object.freeze(
      Object.create(Object.prototype, {
        [PASS_STYLE]: { value: "symbol" },
        [Symbol.toStringTag]: { value: "x", enumerable: true },
      }),
    );
    const unfrozen = Object.create(Object.prototype, {
      [PASS_STYLE]: { value: "symbol" },
      [Symbol.toStringTag]: { value: "x" },
    });
    assert.ok(!isSymbol(withThirdKey));
    assert.ok(!isSymbol(enumerableName));
    assert.ok(!isSymbol(unfrozen));
    assert.ok(!isSymbol(tagged("x", null)));
    assert.ok(!isSymbol(Symbol.for("x")));
    assert.ok(!isTagged(symbol("x")));
  });

  it("compares deeply by name and never as a string or tag", () => {
    assert.ok(isDeepStrictEqual(symbol("list"), symbol("list")));
    assert.ok(!isDeepStrictEqual(symbol("list"), symbol("map")));
    assert.notDeepStrictEqual(symbol("list"), "list");
    assert.notDeepStrictEqual(symbol("list"), tagged("list", 1n));
    assert.deepStrictEqual(parseYay("(list)\n"), parseYay("(list)\n"));
  });

  it("uses decodeSymbol for every name, including @@ names", () => {
    const names = [];
    const value = parseYay("[(method-name), (@@iterator), ()]\n", {
      decodeSymbol(name) {
        names.push(name);
        return Symbol.for(name);
      },
    });
    assert.deepStrictEqual(names, ["method-name", "@@iterator", ""]);
    assert.deepStrictEqual(value, [
      Symbol.for("method-name"),
      Symbol.for("@@iterator"),
      Symbol.for(""),
    ]);
    assert.notStrictEqual(value[1], Symbol.iterator);
    assert.throws(
      () => parseYay("(x)\n", { decodeSymbol: "symbol" }),
      /decodeSymbol must be a function/,
    );
  });
});
