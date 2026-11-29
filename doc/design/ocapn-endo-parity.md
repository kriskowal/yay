# Data model parity with OCapN and Endo

Status: resolved, 2026-11-25, for the 3.0.0 release, including Kris's
negative-zero ruling. Stacked on the
symbols design ([symbols.md](symbols.md), third edition, `857a704`), which
is stacked on the 3.0.0 release branch (`tower/pr-upstream-3-0-0` at
`70f1f8e`). Extends [tagged-values.md](tagged-values.md),
[references.md](references.md) and [symbols.md](symbols.md).

## Problem

Kris, 2026-11-25: "I would like to just go all the way for YAY 3.0.0 so we
can claim that YAY has data model parity with OCapN and Endo." Symbols are
being added for that claim. This design audits every other kind of value
against the two models, finds what else is missing, designs the smallest
addition for each, and states what the claim can honestly cover.

The models compared:

- **YAY**: `GRAMMAR.md` § Data Model at `70f1f8e` (ten kinds) plus the
  symbol of [symbols.md](symbols.md).
- **Endo**: `passStyleOf` in `@endo/pass-style`, read on
  [endojs/endo](https://github.com/endojs/endo) `master` (`356d6e70a`) and
  [endojs/endo-but-for-bots](https://github.com/endojs/endo-but-for-bots)
  `llm` (`204033b39`), and the smallcaps codec in `@endo/marshal` on both.
  The pass styles: `undefined`, `null`, `boolean`, `number`, `bigint`,
  `string`, `symbol`, `byteArray`, `copyArray`, `copyRecord`, `tagged`,
  `remotable`, `promise`, `error`.
- **OCapN**: the abstract data model in
  [`draft-specifications/Model.md`](https://github.com/ocapn/ocapn/blob/main/draft-specifications/Model.md)
  at `ebf6874`: Atoms (Undefined, Null, Boolean, Integer, Float64, String,
  ByteArray, Symbol), Containers (List, Struct, Tagged), References
  (Target, Promise) and Error.

## Scope and non-goals

In scope: every kind of value in either model; the written form, model,
hooks, YSON, JSON, CBOR and SHON for each addition; the corpus; builder
parts; the README sentence. Not in scope: capabilities themselves
(dereferencing, enlivening, promise pipelining), which no data notation
carries, and the wire formats (Syrup, CapTP).

## 1. The parity table

"Exact" means a value read from YAY, carried to the other model and back,
is equal by OCapN's Pass Invariant Equality. The ports: JavaScript reads
YAY and carries YSON and CapData (it has no YAY writer); Rust (libyay and
binyay) reads, writes and transcodes; Python and Go read and write; C,
Java and Scheme read.

| Endo | OCapN | YAY 3.0.0 + symbols | Exact? | Ports |
|---|---|---|---|---|
| `undefined` | Undefined | **missing** (§ 2.1) | no | none: CBOR's `undefined` is refused |
| `null` | Null | `null` | yes, except Scheme once symbols land (§ 2.3) | all |
| `boolean` | Boolean | `true`, `false` | yes | all |
| `number` | Float64 | float: binary64, `-0.0`, `nan`, `infinity`, `-infinity` | yes; Endo's smallcaps writes `-0` as `0` (§ 3) | all |
| `bigint` | Integer | integer, arbitrary precision | yes; binyay's CBOR refuses past 64 bits (§ 2.2) | all |
| `string` | String | Unicode scalar values, UTF-8 | yes for well-formed strings (§ 3) | all; Python's writer passes a lone surrogate (§ 2.4) |
| `symbol` | Symbol | symbol (symbols.md) | yes, once built | none yet: the seven parked symbol builds |
| `byteArray` | ByteArray | bytes | yes; JavaScript gives Endo's immutable `ArrayBuffer` with `bytes: "immutable"`; smallcaps `*hex` is on `llm`, not `master` (§ 3) | all |
| `copyArray` | List | array | yes | all |
| `copyRecord` | Struct | object: string keys, unordered, a duplicate refused | yes | all |
| `tagged` | Tagged | tagged value: a string tag and any payload | yes | all |
| `remotable` | Target | reference, by URI; the CapData bridge makes it a slot | the name, yes; the capability is the caller's (§ 4) | JavaScript bridge |
| `promise` | Promise | none (Kris, 2026-11-03) | out of scope (§ 4) | none |
| `error` | Error | none | out of scope (§ 4) | none |

So, beyond symbols, one kind is missing (undefined), and three defects
stand between the model and an exact round trip in some port or transcode:
CBOR's integer range, Scheme's null, and Python's writer on a lone
surrogate.

## 2. The gaps

### 2.1 Undefined

Both models have it, and OCapN explains why it must stay distinct from
null (§ JSON Invariants): coercing either to the other breaks either
idiomatic JSON (`{"key": null}`) or idiomatic JavaScript options objects
(`{key: undefined}`). A struct that has a key whose value is undefined
still has that key.

**The written form: the keyword `undefined`**, wherever `null` may stand:

```yay
timeout: undefined        # the key is present; its value is undefined
args: [1, undefined, 3]
- undefined
undefined (reason)        # a tagged value whose payload is undefined
```

- At the root, `undefined` alone is the document's value.
- As a key, `undefined: 1` is the string key `undefined`, as `null: 1` is
  the key `null` today.
- In a block or inline object, `a: undefined` is a member: `{a: undefined}`
  is not equal to `{}`.
- Every form this gives a meaning is an error in 3.0.0 (`Unexpected
  character "u"`), so no valid document changes.

**The model.** One value, equal only to itself; never `null`, never the
symbol `(undefined)`, never the string `'undefined'`. Hash a kind marker.
Ordering, where a port orders values, puts undefined last, after symbols:
both the appended-kind precedent and Endo's `rankOrder`, which already
sorts `undefined` after every other pass style. The data model table gains
a twelfth row:

| Type | Description |
|------|-------------|
| Undefined | The `undefined` keyword: absence, distinct from null |

**Hooks and types:**

| Target | Undefined as |
|---|---|
| `js` | `undefined`; an object member holding it is an own property |
| `rust` | `Value::Undefined` |
| `python` | `libyay.UNDEFINED`, a singleton of class `Undefined`; `None` stays null |
| `go` | `yay.Undefined{}`, a zero-size comparable struct; `nil` stays null |
| `c` | `YAY_UNDEFINED` in the kind enumeration |
| `java` | `Undefined.INSTANCE`; Java `null` stays YAY null |
| `scheme` | the record value `yay-undefined` (`yay-undefined?`) |

**Mappings:**

- **YSON** `"#undefined"`, as smallcaps writes it; the reader reads it back.
  A string `#undefined` is already escaped, `"!#undefined"`.
- **JSON** `"#undefined"`, the smallcaps spelling, as `yay -t json` already
  writes a tagged value, a reference and a symbol (resolved question 2).
- **CBOR** simple value 23, `undefined` (RFC 8949 § 3.3), both ways:
  binyay's reader refuses it today ("no YAY equivalent").
- **YAML and TOML** refuse it, as they refuse a tagged value.
- **SHON** `-u` (free; `-n` is null).
- **MEH** the same keyword.
- **CapData bridge**: nothing to add; smallcaps carries `#undefined`.

### 2.2 CBOR integers past 64 bits

YAY integers, Endo bigints and OCapN Integers are all arbitrary precision,
and every port holds them so. binyay's CBOR transcode refuses an integer
outside −2^64 to 2^64−1 ("exceeds CBOR's native integer range") and says
it does so "rather than using bignum tags". CBOR's own tags 2 and 3
(RFC 8949 § 3.4.3, unsigned and negative bignum over a byte string) carry
them. **Write tags 2 and 3 for an integer outside the native range, and
read them in any position**; within the range, the native encoding, as
now (RFC 8949 § 4.2.1's preferred serialization). Tags 2 and 3 become, with
280, the tags binyay's CBOR reads and writes; a byte string with leading
zero bytes under tag 2 or 3 is accepted on read, as RFC 8949 allows.

### 2.3 Scheme's null and Scheme's symbols collide

The Scheme port reads YAY `null` as the Scheme symbol `'null`
(`scm/README.md`). The symbols design reifies a YAY symbol as a native
interned Scheme symbol, so the YAY symbol `(null)` would read as `'null`
too, and `null` and `(null)` would be equal in Scheme. **Reify null as a
distinct value, `yay-null` (`yay-null?`), a record the port exports**, as
OCapN's Guile mapping uses an imported `json-null`, and keep native
symbols for symbols. The change is in the reader's output, so it belongs
in 3.0.0, the major. (The alternative, a record for symbols, leaves Scheme
the one port whose symbols are not its language's symbols; Guile's OCapN
uses native symbols.)

### 2.4 Writers that accept a string YAY cannot hold

YAY strings, like OCapN's, are Unicode scalar values: no surrogate code
point. Python's `libyay.dumper.dumps("a\ud800b")` writes `'a\ud800b'`,
text that no UTF-8 encoder accepts, rather than refusing. **Each writer
refuses a string, key, tag or symbol name with a lone surrogate (Python)
or invalid UTF-8 (Go, which was not probed: no Go toolchain in this run)**,
with the message the readers use ("Illegal surrogate"). Rust's `String`
cannot hold one; JavaScript has no writer; a CapData-to-YSON bridge input
from Endo with a lone surrogate is refused there (§ 3).

## 3. Differences that stay, and why

- **Lone surrogates.** Endo passes any JavaScript string unless
  `ONLY_WELL_FORMED_STRINGS_PASSABLE=enabled` (`string.js`); OCapN admits
  only well-formed Unicode (decided 2024-01-09). YAY sides with OCapN, and
  cannot do otherwise in UTF-8. Parity with Endo holds under that option,
  which is the direction OCapN set; `capDataToYson` refuses a string, key,
  tag or symbol name that is not well formed.
- **Negative zero through Endo's marshal.** YAY, OCapN and Endo's
  `passStyleOf` all keep `-0` distinct. Endo's smallcaps encoder writes
  `-0` as `0` (`encodeToSmallcaps.js`: "replacing -0 with 0", on `master`
  and `llm`), although Agoric committed to preserving it
  ([endojs/endo#1602](https://github.com/endojs/endo/issues/1602)). YAY's
  YSON writes `-0`, which smallcaps decodes as `-0`; the loss is on Endo's
  encoding side, and libyay's `smallcaps.test.js` already pins it. Nothing
  for YAY to change.
- **Negative zero in keys and sorting.** Endo's `@endo/patterns` accepts
  `-0` as an atom and therefore as a `Key`. Both `compareRank` and
  `compareKeys` put it in the same equivalence class as positive zero using
  SameValueZero/`compareNumerics`. This is explicit on
  `endo-but-for-bots` `llm` (`204033b39`) and `endojs/endo` `master`
  (`356d6e70a`). Kris's ruling differs deliberately: YAY keeps `-0.0`
  expressible but excludes it from the comparable subset. A YAY port must
  refuse it as a key or sorting operand rather than normalize it. The refusal
  is recursive: an array, object or tagged value that contains negative zero
  is not comparable either. This is an API-level rule because the corpus has
  no generic key or sorting position; YAY object keys remain strings.
- **NaN.** YAY has one NaN, written `nan`, and OCapN one abstract NaN; Endo
  compares numbers with `Object.is`, under which all NaNs are equal. Match.
- **Byte arrays.** Endo's `byteArray` is an immutable `ArrayBuffer`;
  libyay gives one with `bytes: "immutable"` and a `Uint8Array` by default.
  Smallcaps `*hex`, which YSON writes, is implemented on `llm`
  ([endojs/endo#2871](https://github.com/endojs/endo/pull/2871)); `master`'s
  encoder still throws "marsal of byteArray not yet implemented". Parity is
  with `llm` and with OCapN, and with `master` once #2871 lands.
- **Record keys.** All three: strings only, unordered, no duplicates (YAY
  refuses a duplicate; the JSON, YSON and CBOR readers do so in the parked
  `build-yay-json-yson-cbor-duplicate-keys`). Endo's smallcaps sorts keys on
  write, which is a canonical order, not a model difference.
- **Tagged payloads.** Any value in all three, nesting included; Endo's
  `copySet`, `copyBag`, `copyMap` and pattern tags are tagged values in the
  pass-style model and round-trip as such.

## 4. What is outside, and the claim

- **Remotables and targets.** A YAY reference is a *name* (a URI) of an
  object at rest. The CapData bridge turns each distinct URI into a slot
  and the caller's `convertSlotToVal` decides what capability it becomes
  (references.md § 3). YAY carries the name exactly; the capability is
  the application's. That is the slot mechanism, not a passable remotable.
- **Promises.** Out, by Kris's ruling of 2026-11-03: a promise is not data
  at rest. OCapN does not keep Pass Invariant Equality for promises.
- **Errors.** Out. OCapN has "not yet converged on consensus for any
  particular details about the modeling of errors" (Model.md § Error,
  [ocapn/ocapn#142](https://github.com/ocapn/ocapn/issues/142)) and
  tentatively exempts errors from Pass Invariant Equality. A YAY form now
  would freeze contents OCapN may still change; one later would be
  additive (resolved question 4).

**The claim** (for `README.md`, after the paragraph that lists the root's
value types):

> YAY has data model parity with OCapN and Endo for data: every
> pass-invariant copy data value of OCapN's data model and of Endo's
> passable pass styles (undefined, null, booleans, integers of any size,
> IEEE 754 binary64 floats with −0, NaN and the infinities, strings of
> Unicode scalar values, symbols, byte arrays, lists, string-keyed records
> and tagged values) has exactly one YAY form and round-trips without
> loss. YAY's references stand where capabilities do, as names that
> Endo's CapData bridge carries in its slots; live capabilities, promises
> and errors are not data at rest and stay outside the notation.

Three footnotes the README carries beside it, so the claim is not read wider
than it is: strings are well-formed Unicode, as OCapN requires and Endo
enforces with `ONLY_WELL_FORMED_STRINGS_PASSABLE`; negative zero is
expressible but outside YAY's comparable subset; and Endo's smallcaps
currently writes −0 as 0.

## 5. Corpus

Valid (`test/yay`, expected in all seven ports):

| Case | Document | Value |
|---|---|---|
| `undefined-root` | `undefined` | undefined |
| `undefined-property` | `a: undefined` | `{a: undefined}`, the key present |
| `undefined-item` | `- undefined` then `- null` | `[undefined, null]` |
| `undefined-inline` | `[undefined, {a: undefined}]` | the same |
| `undefined-tagged` | `undefined (t)` | `tagged("t", undefined)` |
| `undefined-as-key` | `undefined: 1` | `{"undefined": 1}` |
| `symbol-named-keyword` | `[(null), (undefined), (true), (nan)]` | four symbols, none equal to a keyword's value |

Invalid (`test/nay`): `undefined-glued` (`undefinedx`), `undefined-capital`
(`Undefined`), `undefined-negative` (`-undefined`).

CBOR: `undefined` ↔ `f7`; `2^64` ↔ `c2 49 01 00…00`; `−2^64−1` ↔
`c3 49 01 00…00`; a 200-bit integer both ways; from CBOR, tag 2 over a
non-byte-string refused. YSON: `"#undefined"` both ways, `"!#undefined"`
for the string. SHON: `-u`. JavaScript: a parity suite that runs every
row of § 1 through YAY, YSON, `makeMarshal` and back, asserting OCapN
equality, with the −0 and byteArray rows marked as § 3 says. Python and Go:
the writer refusals of § 2.4.

## 6. Plan

Builder parts are parked behind the symbol parts they share files with,
each on a branch stacked on the matching symbols branch, version 3.0.0:

1. `build-yay-parity-spec-corpus`: `GRAMMAR.md` (the keyword, the twelfth
   row, ordering), `SHON.md` (`-u`), `CHANGELOG.md`, the corpus of § 5.
2. `build-yay-parity-rust`: `Value::Undefined` through lexer, parser,
   writer, MEH, YSON, SHON and every `-t` generator; CBOR simple 23 and
   tags 2 and 3.
3. `build-yay-parity-js`: the parser, YSON, the bridge's well-formedness
   refusal, and the parity suite.
4. `build-yay-parity-ports`: Python, Go, C, Java and Scheme's undefined;
   Scheme's `yay-null`; Python's and Go's writer refusals; then the
   README claim of § 4.

## Alternatives

- Considered and rejected: undefined as a tag or symbol convention,
  `(undefined)`. Reason: it would make a symbol mean something, which the
  symbols design forbids, and it would not be its own kind.
- Considered and rejected: reading undefined as null, or dropping an
  undefined member. Reason: OCapN's JSON Invariants rule out both.
- Considered and rejected: errors as a YAY kind now. Reason: § 4.
- Considered and rejected: promises as references with a marker. Reason:
  Kris, 2026-11-03.
- Considered and rejected: refusing big integers in CBOR as a documented
  limit. Reason: CBOR has standard tags for them; parity is about the
  model, and a transcode that cannot carry the model is a defect.
- Considered and rejected: Scheme symbols as records. Reason: § 2.3.

## Test plan

The corpus of § 5 in every port's runner; binyay's CBOR tests for 23, 2
and 3; `codec.test.js` and the Rust YSON tests for `#undefined`; the
JavaScript parity suite against `@endo/marshal`; `yay --check` on every new
`.yay`.

## Rollout

Ships in 3.0.0 with symbols, after the symbol parts. Undefined and CBOR
bignums are additive; Scheme's null is a change in reader output, which
3.0.0 as a major permits.

## Resolved questions

Kris accepted every recommendation on 2026-11-25.

1. **Undefined's keyword.** Use `undefined`.
2. **Undefined in JSON.** Write `"#undefined"`.
3. **Scheme's null.** Use a `yay-null` record; keep native Scheme symbols
   for YAY symbols.
4. **Errors.** Keep them out of 3.0.0 and out of the parity claim.
5. **CBOR bignums.** Read and write tags 2 and 3 outside the native integer
   range.
6. **The claim's footnotes.** Put the lone-surrogate and −0 notes in the
   README.
