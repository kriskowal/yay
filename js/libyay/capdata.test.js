// References through Endo: the bridge turns binyay's YSON into CapData,
// each distinct URI a slot, and @endo/marshal's makeMarshal decodes it with
// a convertSlotToVal that makes a remotable for each URI.

import { describe, it } from "node:test";
import assert from "node:assert";

import "@endo/init";
import { makeTagged, passStyleOf, Far } from "@endo/marshal";

import {
  parseYay,
  symbol,
  isSymbol,
  isTagged,
  isReference,
  reference,
  ysonToCapData,
  capDataToYson,
} from "./yay.js";
import { makeSmallcapsMarshal } from "./endo-test-helper.js";

// A YAY document, and the YSON `yay -f yay -t yson` writes for it.
const yay = `\
counter: <ocapn://a2ef69ddd5f8.tcp-testing-only?host=127.0.0.1&port=22046> (Counter)
peers: [<ocapn://b.tcp>, <ocapn://a2ef69ddd5f8.tcp-testing-only?host=127.0.0.1&port=22046>]
name: '$not-a-reference'
`;
const yson = `{
  "counter": {
    "#tag": "Counter",
    "payload": "$ocapn://a2ef69ddd5f8.tcp-testing-only?host=127.0.0.1&port=22046"
  },
  "peers": [
    "$ocapn://b.tcp",
    "$ocapn://a2ef69ddd5f8.tcp-testing-only?host=127.0.0.1&port=22046"
  ],
  "name": "!$not-a-reference"
}`;

/** A marshal whose slots are URIs, recording each URI it is asked for. */
function makeUriMarshal() {
  const requested = [];
  const byUri = new Map();
  const uriOf = new Map();
  const convertSlotToVal = (uri, iface) => {
    requested.push(uri);
    if (!byUri.has(uri)) {
      const remotable = Far(iface ?? "Reference", {});
      byUri.set(uri, remotable);
      uriOf.set(remotable, uri);
    }
    return byUri.get(uri);
  };
  const convertValToSlot = (val) => uriOf.get(val);
  const marshal = makeSmallcapsMarshal(convertValToSlot, convertSlotToVal);
  return { ...marshal, requested };
}

describe("references: a CapData round trip", () => {
  it("decodes each URI to a remotable, and back", () => {
    const { fromCapData, toCapData, requested } = makeUriMarshal();
    const capData = ysonToCapData(yson, { decodeReference: (uri) => uri });

    // A repeated URI shares one slot
    assert.deepStrictEqual(capData.slots, [
      "ocapn://a2ef69ddd5f8.tcp-testing-only?host=127.0.0.1&port=22046",
      "ocapn://b.tcp",
    ]);

    const value = fromCapData(capData);
    assert.deepStrictEqual(requested, capData.slots);
    assert.strictEqual(value.name, "$not-a-reference");
    const [b, a] = value.peers;
    assert.strictEqual(passStyleOf(a), "remotable");
    assert.strictEqual(passStyleOf(b), "remotable");
    assert.notStrictEqual(a, b);

    // A tagged reference is makeTagged over the remotable
    assert.strictEqual(passStyleOf(value.counter), "tagged");
    assert.strictEqual(value.counter[Symbol.toStringTag], "Counter");
    assert.strictEqual(value.counter.payload, a);
    assert.deepStrictEqual(value.counter, makeTagged("Counter", a));

    // The same document as YAY reads to the same structure
    const parsed = parseYay(yay, { decodeReference: reference });
    assert.ok(isTagged(parsed.counter));
    assert.ok(isReference(parsed.counter.payload));
    assert.strictEqual(parsed.counter.payload.reference, capData.slots[0]);
    assert.deepStrictEqual(
      parsed.peers.map((r) => r.reference),
      [capData.slots[1], capData.slots[0]],
    );

    // Encoding it again gives back the YSON
    const again = toCapData(value);
    assert.deepStrictEqual(again.slots, capData.slots);
    assert.deepStrictEqual(JSON.parse(capDataToYson(again)), JSON.parse(yson));
  });
});

describe("symbols: a CapData round trip", () => {
  it("carries %name verbatim through Endo and back to the record", () => {
    const marshal = makeSmallcapsMarshal();
    const capData = ysonToCapData('"%method-name"');
    assert.deepStrictEqual(capData, {
      body: '#"%method-name"',
      slots: [],
    });

    const endoSymbol = marshal.fromCapData(capData);
    assert.strictEqual(endoSymbol, Symbol.for("method-name"));
    assert.deepStrictEqual(marshal.toCapData(endoSymbol), capData);
    assert.strictEqual(capDataToYson(capData), '"%method-name"');

    const record = parseYay("(method-name)\n");
    assert.ok(isSymbol(record));
    assert.deepStrictEqual(record, symbol("method-name"));
  });

  it("keeps @@iterator plain and leaves alternate mapping to decodeSymbol", () => {
    const capData = ysonToCapData('"%@@iterator"');
    assert.deepStrictEqual(capData, {
      body: '#"%@@iterator"',
      slots: [],
    });
    assert.strictEqual(capDataToYson(capData), '"%@@iterator"');

    const value = parseYay("(@@iterator)\n", {
      decodeSymbol: (name) => Symbol.for(name),
    });
    assert.strictEqual(value, Symbol.for("@@iterator"));
    assert.notStrictEqual(value, Symbol.iterator);
  });
});

describe("references: the bridge keeps negative zero", () => {
  // JSON.stringify writes -0 as 0; YSON and smallcaps both write -0
  it("ysonToCapData writes -0 as -0", () => {
    const { body } = ysonToCapData('{"z": -0, "l": [-0, 0, 1.5]}');
    assert.strictEqual(body, '#{"z":-0,"l":[-0,0,1.5]}');
    const value = makeSmallcapsMarshal().fromCapData({ body, slots: [] });
    assert.ok(Object.is(value.z, -0));
  });

  it("capDataToYson writes -0 as -0", () => {
    const yson = capDataToYson({
      body: '#[-0,{"#tag":"t","payload":-0}]',
      slots: [],
    });
    assert.strictEqual(yson, '[-0,{"#tag":"t","payload":-0}]');
  });
});
