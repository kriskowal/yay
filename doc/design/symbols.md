# Symbols

Status: proposed, 2026-11-24, against the 3.0.0 release branch
(`tower/pr-upstream-3-0-0` at `70f1f8e`); revised 2026-11-25 after Kris's
review. Extends [tagged-values.md](tagged-values.md) and
[references.md](references.md).

## Revision of 2026-11-25

Kris reviewed the first edition (927cbb2) on 2026-11-24 and marked two
blocks. This edition folds both in:

- **No `@@` rule.** "Omit the @ hotelling rule. We will move away from
  supporting well-known symbols." YAY gives well-known symbols no meaning:
  `(@@iterator)` is the registered symbol named `@@iterator` in every
  port, JavaScript included. § 3 drops the rule, the corpus drops its two
  cases, and the open question on it is settled. `Symbol.for(name)` stays
  the JavaScript reification, more simply than before (§ 3). The one place
  Endo's current `@@` convention still shows is the CapData bridge, which
  escapes a name that begins with `@@` so Endo does not read it as a
  well-known symbol.
- **CBOR tag 280.** "There does happen to be a tag for symbols ... in
  CBOR." There is: IANA's CBOR Tags registry has tag **280, Symbol**, over
  a string or an array, registered 2025-04-03 by Mihai Bazon. § 4 now
  transcodes a YAY symbol to and from `280("name")`, and the table there
  replaces the line that CBOR refuses a symbol.

## Problem

YAY holds ten kinds of value. Endo's passable data model and OCapN's have
one more: the **symbol**, a name distinguished from a string by type and
compared by content. Endo passes registered and well-known JavaScript
symbols (`passStyleOf` says `'symbol'`); OCapN's Model has `Symbol` as a
sequence of Unicode code points without surrogates, with Guile's native
symbols, Python's `Symbol('name')` and, for JavaScript, a proposed object
envelope (ocapn/ocapn issue 46). Smallcaps writes a symbol as the string
`%name`. Without symbols, a YAY document cannot carry a method name, a
discriminant or any other passable symbol, and YSON is not a complete
subset of smallcaps.

Kris, 2026-11-24: "I would like to extend YAY to support symbols, completing
the OCapN/Endo passable data model." The rule: reuse the tag syntax, and
regard a parenthesized tag that annotates nothing as a symbol.

## Scope

The written form in every position, the data model, the hooks and types in
each port, YSON, JSON, SHON, MEH, binyay's transcodes, the corpus, and a
plan of builder jobs. Not in scope: YAY Schema's matcher for symbols
(a schema-patterns follow-on), and a CBOR mapping for tagged values and
references, which have no registered tag to use (§ 4).

## 1. The written form

A symbol is written exactly as a tag is, `(name)`, and is a symbol when it
annotates nothing: no inline value before it and no block below it.

```yay
(method-name)            # root: the symbol method-name
type: (list)             # property: the symbol list
- (a)                    # item: the symbol a
pair: [(a), (b)]         # inline array of two symbols
op: {kind: (add)}        # inline object member
```

The same tag over a block is still a prefix. The block decides:

```yay
type: (list)             # the symbol list, since nothing follows at depth
type: (list)             # a list tagged list
  - 1
  - 2
```

**Suffix tags.** A symbol is an inline value, so it takes a suffix like any
other: `(symbol) (tag)` is the symbol `symbol` tagged `tag`, and
`(a) (b) (c)` is `c` around `b` around the symbol `a`. The first tag on the
line is the symbol; the rest are its suffix, innermost first, as every
suffix is read. A line of tags with a block below is a prefix, outermost
first, as today. So `(outer) (inner)` over a block and `(a) (b)` alone read
the same characters two ways, and the block is the only thing that tells
them apart. That is the price of reusing the syntax, and this design
accepts it (Kris's rule); the writer's normal form never produces a
confusable document, since a symbol is always inline.

**A symbol is never tagged by a prefix.** A prefix needs a block below it,
and a symbol is an inline value, so `a: (t)` over an indented `(s)` is
refused as a prefix over an inline value is today: write `a: (s) (t)`.

**Root.** `(tag)` alone on the first content line, with a block at column 0
below, tags the root block (as today). With nothing below but blank lines,
it is a root symbol; with suffix tags, a tagged root symbol. `(a)` on the
first line and `(b)` at column 0 on the next is refused: a prefix over an
inline value.

**End of a block.** `- (rgb)` as the last line of a document, `- a: (t)`
followed by a sibling item or property, and `- - (d)` followed by a
sibling, all errors in 3.0.0 ("A tag before a value needs a block below
it"), each read a symbol. The rule is one rule: tags with a block at the
expected indent on the next content line are a prefix; otherwise they are a
symbol and its suffix.

**The empty symbol.** `()` is the empty tag today, so `()` alone is the
symbol with the empty name, `symbol("")`. Nothing special is needed; Endo
accepts `Symbol.for("")` as passable.

**Characters and escapes** are a tag's: inside the parentheses the name
reads as a double-quoted string does, `\)` in the place of `\"`, spaces
literal anywhere, tabs, line breaks, unknown escapes and surrogates
refused. `(a\)b)` is the symbol `a)b`.

**Spacing.** Between a symbol and its tags, and between tags, YAY has
exactly one space; MEH accepts any run, or none: `(a)(b)`, `(a)   (b)`.
After the last tag come the end of the line, `,`, `]`, `}` or the two
spaces of an inline comment; `(a)b` and `(a)(b)` are refused in YAY.

**Never a key.** Keys stay strings; `(a): 1` is refused, as `<u:x>: 1` is.

**Normal form.** The writer puts a symbol inline in every position, `(name)`
with a tag's escapes, one space before each suffix tag.

### Grammar changes

In `GRAMMAR.md` § Values, one alternative:

```
value⟨n⟩ = ... | symbol ;

symbol   = tag ;    /* a tag with no inline value before it and no block below */
```

In § Tagged Values, replace "a prefix with no block below is refused" with
the disambiguation rule above, and add after "Several tags":

```
tag-line = tag { tag-space tag } ;
           /* with a block below at the expected indent: prefix, outermost
              first; otherwise: symbol suffix, the first tag the symbol,
              the rest innermost first */
```

`inline-value` (§ Inline Values) admits `symbol`, so inline arrays and
objects hold symbols. § Document: "A tag alone on the first content line
tags the root block below it" gains "or, with no block below, is the root
value, a symbol". The Whitespace Summary row "Before a tag" covers the
space before a symbol's suffix. § Data Model gains the row below.

## 2. The model

- **A symbol is a name, a string.** Any string a tag can hold, the empty
  string included: Unicode code points, no surrogates (YAY's escapes
  already refuse them), expressible in UTF-8 as OCapN requires.
- **Interned.** Two symbols are equal when their names are equal, code
  point for code point. A symbol never equals a string, a tag or any value
  of another kind: `(list)` is not `'list'`. Hash the name with a kind
  marker.
- **Ordering**, where a port orders values, puts symbols after references,
  by name. (References were appended after tagged values in the same way.)
- **Round trip.** YAY symbol ↔ Endo passable symbol ↔ smallcaps `%name` ↔
  OCapN Symbol, for every name.

| Type | Description |
|------|-------------|
| Symbol | A name (a string); distinguished from a string by type, compared by content |

## 3. Hooks and types

As for tagged values and references, each port reifies a symbol through
its language's natural type, and `yay -t <lang>` writes code that builds
it.

| Target | Symbol as |
|---|---|
| `js` | `symbol(name)`: `Symbol.for(name)` for every name; a `decodeSymbol(name)` option overrides it, as `decodeReference` does for references |
| `rust` | `Value::Symbol(String)` |
| `python` | a frozen dataclass `Symbol(name: str)`, `__eq__` and `__hash__` by name, as OCapN's Python has `Symbol('name')` |
| `go` | `type Symbol struct { Name string }`, comparable |
| `c` | `YAY_SYMBOL`, with `name` in the value union; `yay_symbol(const char *name)` |
| `java` | `record Symbol(String name)` |
| `scheme` | a native interned symbol, `(string->symbol name)`; `'method-name` in `-t scheme` when the name is a plain identifier, `(string->symbol "…")` otherwise; the empty name is `(string->symbol "")` |
| `md`, `yd` | front matter holds symbols as YAY does |

**JavaScript.** `symbol(name)` returns the registered symbol `Symbol.for(name)`,
which is `===` to every other symbol of that name, is what Endo's
`passStyleOf` calls `'symbol'` today, and is what CBOR tag 280's
specification says a JavaScript decoder makes of its string form (§ 4).
Every name is plain: `(@@iterator)` is `Symbol.for("@@iterator")`, never
`Symbol.iterator`, and no name is reserved or refused. `isSymbol(v)` is
`typeof v === "symbol" && Symbol.keyFor(v) !== undefined`, and the writer
refuses a symbol with no registered key (a well-known symbol or one from
`Symbol()`) as it refuses any value outside the model. Dropping the `@@`
rule leaves this choice standing and simpler: registered symbols intern by
name, as YAY's model does, and the writer's inverse is `Symbol.keyFor`
alone. The alternative, OCapN's
proposed envelope `{[Symbol.for('passStyle')]: 'symbol', [Symbol.toStringTag]: name}`,
is what libyay's `tagged()` already does for tagged values, avoids the
registry-stuffing hazard of `Symbol.for` on untrusted input, and is the
direction Kris and Mark Miller wrote into the OCapN draft; but Endo does
not pass it today, so a document would not round-trip through
`makeMarshal`. The hook lets a caller choose it now, and libyay switches
when Endo does, as a major version. The parser's own hazard, interning
every name in an untrusted document, is the caller's to bound through
`decodeSymbol`; the design note says so.

**YSON** writes a symbol as smallcaps does, the string `%name` with the
name verbatim, and reads `%name` back as a symbol. A string that begins with `%` takes the `!`
escape, which the YSON reader and writer in Rust and the JavaScript bridge
must add to their special set if it is missing (`yson.rs` handles `#`, `+`,
`-`, `*`, `$` and `!` today). `ysonToCapData` and `capDataToYson` carry
`%name` unchanged, with one exception while Endo keeps its `@@`
convention (`passableSymbolForName` in `@endo/pass-style`, which reads
`%@@x` as the well-known `Symbol.x` and `%@@@@x` as `Symbol.for("@@x")`):
`ysonToCapData` writes a name that begins with `@@` with a second `@@`,
`%@@@@iterator`, and `capDataToYson` removes it, so Endo's `fromCapData`
decodes `(@@iterator)` as `Symbol.for("@@iterator")`. A smallcaps `%@@x`
that is not so escaped is an Endo well-known symbol, which YAY cannot hold,
and `capDataToYson` refuses it. When Endo drops well-known symbols, the
escape goes with them, in the bridge alone.

**JSON** cannot hold a symbol. `yay -t json` writes the smallcaps string
`"%name"`, as it writes a tagged value as the smallcaps object; `-f json`
reads it back as a string. The lossless round trip is YSON.

**SHON** gains `-S name`: the next token is a symbol's name
(`yay [ --type -S list ]`). `-S` is free (`-s` is file to string; flags
are case-sensitive).

## 4. binyay and MEH

**Transcodes.** YAML and TOML refuse a symbol as they refuse a tagged
value and a reference. Markdown and Yaydown front matter carry symbols as
YAY. CBOR carries a symbol through its registered symbol tag.

**CBOR tag 280.** IANA's registry, [Concise Binary Object Representation
(CBOR) Tags](https://www.iana.org/assignments/cbor-tags/), lists tag 280,
data item "string or array", semantics "Symbol", registered 2025-04-03,
reference Mihai Bazon's ["CBOR extensions for Lisp and other dynamic
languages"](https://github.com/mishoo/cbor.lisp/blob/e1428a5/clext-spec.txt)
(by Mihai Bazon and Eugene Zaikonnikov, reviewed by Carsten Bormann and
Christian Amsüss; it registers 280 to 283, Symbol, Linked list, Character
and Object, for Lisp and other dynamic languages, Scheme among them). Its
data item has three forms:

- a text string, the name of a symbol in the language's central registry
  (Common Lisp's keywords, JavaScript's `Symbol.for`, Scheme's keyword
  symbols): "a decoder should produce what is most sensible for the target
  language";
- `[NAME]` or `[null, NAME]`, an uninterned symbol;
- `[PACKAGE, NAME]`, a symbol interned in a named package.

A YAY symbol is the first form exactly: one registry, interned by name.

| Direction | Rule |
|---|---|
| YAY to CBOR | a symbol is tag 280 over a determinate text string of its name: `(method-name)` is `280("method-name")`, bytes `d9 0118 6b` then the 11 bytes of the name; `()` is `280("")` |
| CBOR to YAY | tag 280 over a text string is the symbol of that name, in any position a value takes |
| CBOR to YAY | tag 280 over an array is refused: YAY has no uninterned or packaged symbol ("CBOR tag 280 over an array names an uninterned or packaged symbol; YAY symbols are interned by name") |
| CBOR to YAY | tag 280 over anything else is refused ("CBOR tag 280 needs a text string") |
| CBOR to YAY | a map key of tag 280 is refused, as any key that is not a text string is today |

**With tagged values.** binyay's CBOR refuses every CBOR tag on read and
every YAY tagged value and reference on write (`cbor.rs`); tag 280 becomes
the one tag it reads and writes, and the rest stand. A YAY tag's name is a
string and is never read as a CBOR tag number: `(280) "x"` is a tagged
value, refused as before, never `280("x")`. A tagged symbol, `(s) (t)`, is
a tagged value and is refused with them; the symbol inside it would be
`280("s")` once tagged values have a CBOR mapping. That mapping, when it is
designed, needs a tag of its own over a name and a value (CBOR's tags are
numbers, and no registered tag takes a string name); it nests tag 280
unchanged, and nothing here constrains it. Tag 280 under any other CBOR
tag is refused with the outer tag. Syrup, OCapN's binary, has its own
symbol type, which matches.

**MEH.** `Item::Tags` over the root and the prefix split in property and
item context (`meh.rs` lines 237, 308, 393) today refuse tags without a
block; each instead yields a symbol value with its suffix, with MEH's loose
spacing, and `yay -f meh -t yay` normalizes `(a)(b)` to `(a) (b)`.

## 5. Compatibility and version

Every form this design gives a meaning is an error in 3.0.0: a tag with no
block below (`A tag before a value needs a block below it`), a `(` where an
inline value begins in an inline array or object, and `()` alone. No valid
3.0.0 document changes meaning, no output changes for an existing document,
and no API is removed. So symbols are additive: a minor version, **3.1.0**,
by the project's rule (a removal or a changed meaning is a major, at once).

**Recommendation: ship 3.0.0 as it stands, then 3.1.0 with symbols.** The
release PR is complete, reviewed and waiting only on Kris's push; symbols
touch seven ports, the corpus, YSON, SHON and MEH, and would reopen the
review. Being additive, they need no major. The cost is that seven nay
cases become valid in 3.1 and are rewritten; that is corpus work either
way.

## 6. Corpus

The tag lexer is shared with tagged values and is tested there: no symbol
case repeats a tag-character case (escapes, tabs, surrogates, unknown
escapes). Symbol cases test positions, the block rule and the model. Each
valid case has `test/yay/<name>.yay` and expected `test/{js,py,rs,go,c,
java,scm}/<name>.<ext>`; a nay case has `.nay` and `.error`.

Valid:

| Case | Document | Value |
|---|---|---|
| `symbol-root` | `(method-name)` | `symbol("method-name")` |
| `symbol-root-tagged` | `(symbol) (tag)` | `tagged("tag", symbol("symbol"))` |
| `symbol-root-tagged-twice` | `(a) (b) (c)` | `tagged("c", tagged("b", symbol("a")))` |
| `symbol-root-comment` | `(a)  # note`, then a blank line | `symbol("a")` |
| `symbol-property` | `type: (list)` | `{type: symbol("list")}` |
| `symbol-beside-tagged-block` | `a: (list)` then `b: (list)` over `- 1` | `{a: symbol("list"), b: tagged("list", [1])}` |
| `symbol-item` | `- (a)` then `- (b) (t)` | `[symbol("a"), tagged("t", symbol("b"))]` |
| `symbol-item-last-line` | `- 1` then `- (rgb)` | `[1, symbol("rgb")]` (was nay `tagged-prefix-at-end-of-document`) |
| `symbol-item-property-sibling-item` | `- a: (t)` then `- 1` | `[{a: symbol("t")}, 1]` (was nay) |
| `symbol-item-property-sibling-property` | `- a: (t)` then `  b: 1` | `[{a: symbol("t"), b: 1}]` (was nay) |
| `symbol-nested-item-sibling` | `- - (d)` then `  - e` | `[[symbol("d"), "e"]]` (was nay `tagged-prefix-nested-bullet-sibling`) |
| `symbol-inline-array` | `[(a), (b) (t), 1]` | `[symbol("a"), tagged("t", symbol("b")), 1]` |
| `symbol-inline-object` | `{kind: (add), n: 2}` | `{kind: symbol("add"), n: 2}` |
| `symbol-empty` | `()` | `symbol("")` |
| `symbol-empty-property` | `a: ()` | `{a: symbol("")}` |
| `symbol-escaped` | `(a\)b)` | `symbol("a)b")` |
| `symbol-spaces` | `( a b )` | `symbol(" a b ")` |
| `symbol-unicode` | `(méthode)` | `symbol("méthode")` |

Invalid (`test/nay`):

| Case | Document | Error |
|---|---|---|
| `symbol-glued-tag` | `(a)(b)` | one space before a tag |
| `symbol-then-text` | `(a)b` | unexpected text after a tag |
| `symbol-as-key` | `(a): 1` | a key is a string |
| `symbol-prefix-over-symbol` | `a: (t)` over `  (s)` | a prefix over an inline value; write `a: (s) (t)` |
| `symbol-root-then-root-symbol` | `(a)` then `(b)` at column 0 | the same |
| `symbol-item-prefix-over-symbol` | `- (t)` over `  (s)` | the same |

Rewritten: `tagged-prefix-at-end-of-document`, `tagged-item-property-sibling-item`,
`tagged-item-property-sibling-property` and `tagged-prefix-nested-bullet-sibling`
leave `test/nay` for the valid cases above; `reference-prefix-on-inline`,
`tagged-prefix-on-inline-value` and `tagged-prefix-on-item-inline` stay
nay, and their message changes to name the symbol reading
("a tag before an inline value is refused; a tag alone is a symbol").

MEH: `symbol-loose-tags.loose.meh` (`a:(s)(t)`, root `(a)(b)`) with its
`.yay`. YSON: `%name` both ways and `!%literal` for the string, in the Rust
YSON tests and `codec.test.js`. CapData: `capdata.test.js` round-trips
`(method-name)` through `makeMarshal` to `Symbol.for("method-name")`, and
the bridge's escape: a YAY symbol named `@@iterator` to `%@@@@iterator` and
`Symbol.for("@@iterator")` and back, and Endo's `%@@iterator` refused.
SHON: `-S list`, `-S ""`.

CBOR (`test/cbor`, `.cbor` and `.diag` from YAY): `symbol-root`
(`280("method-name")`), `symbol-empty` (`280("")`), and an object and array
holding symbols. `test/from-cbor`: `symbol.cbor` to `.yay`, and `.error`
cases for tag 280 over `["a"]`, `[null, "a"]`, `["pkg", "a"]`, an integer,
and as a map key. The YAY-to-CBOR refusal of `(s) (t)` sits beside the
existing tagged-value refusal.

## 7. Plan

Builder jobs, each with checks, parked on Kris's acceptance of this
design; the spec and corpus land first and the ports fan out from it.

1. `build-yay-symbols-spec-corpus`: `GRAMMAR.md`, `SHON.md`, `CHANGELOG.md`
   (3.1.0), `test/yay`, `test/nay`, `test/meh`, `test/cbor`,
   `test/from-cbor`, and every port's expected
   files, written by hand from the tables above; the generators
   (`c/gen_fixtures.py`, `go/cmd/gen_fixtures`, `java/gen_fixtures.sh`)
   rerun. Checks: `--check` on every `.yay`; no duplicated case.
2. `build-yay-symbols-rust`: `Value::Symbol`, lexer and parser, writer,
   MEH, YSON, SHON `-S`, CBOR tag 280 both ways, YAML and TOML refusing,
   every `-t <lang>` generator.
3. `build-yay-symbols-js`: parser, `symbol`, `isSymbol`, `decodeSymbol`,
   YSON and the CapData bridge with its `@@` escape, Endo tests.
4. `build-yay-symbols-python`, 5. `-go`, 6. `-c`, 7. `-java`,
   8. `-scheme`: each port's type, parser and writer where it has one.
9. `build-yay-symbols-release-3-1-0`: README, GUIDE, the release kit,
   version bumps, on the ports being in.

## Alternatives

- Considered and rejected: a sigil, `'name` or `:name`. Reason: Kris's
  rule reuses the tag syntax; a new sigil adds a lexer form and `'` is
  taken by strings.
- Considered and rejected: refusing `()` as a symbol. Reason: a special
  case for no gain; the empty tag already exists and the empty name is
  passable.
- Considered and rejected: the OCapN envelope as libyay's default.
  Reason: Endo does not pass it today; it is the hook's option and a
  later major.
- Considered and rejected: symbols in 3.0.0 before the push. Reason:
  § 5.
- Considered and rejected: the `@@` rule, following Endo's
  `passableSymbolForName` in libyay. Reason: Kris, 2026-11-24: "We will
  move away from supporting well-known symbols."
- Considered and rejected: CBOR tag 39, Identifier (Lucas Clemente,
  2014). Reason: it marks any data item as an identifier (an integer key
  not meant for arithmetic), not a name distinct from a string; tag 280 is
  registered as Symbol.
- Considered and rejected: refusing symbols in CBOR until tagged values
  have a mapping. Reason: a registered tag exists for symbols alone, and
  tagged values need one of their own either way.
- Considered and rejected: tag 280's array forms for anything. Reason:
  YAY has one registry and no packages; a `[PACKAGE, NAME]` read as a name
  would conflate symbols that the source keeps apart.

## Test plan

The corpus of § 6 in every port's runner; `codec.test.js`,
`capdata.test.js` and the Rust YSON tests for `%name`; `yay --check -t yay`
on each MEH case; `yay -f shon` for `-S`; the examples page regenerated.

## Rollout

3.0.0 pushed as it stands; then part 1, the seven ports, then 3.1.0. No
document valid today changes.

## Open questions

1. **JavaScript reification.** Should libyay's `symbol(name)` return the
   registered symbol `Symbol.for(name)` (recommended: `===` interning,
   passable in Endo today, what smallcaps decodes `%name` to, with a
   `decodeSymbol` hook for the OCapN envelope), or the envelope object from
   the OCapN draft, which Endo does not yet pass?
2. **Version.** 3.1.0 after the 3.0.0 push (recommended, § 5), or fold
   symbols into 3.0.0 before it?
3. **The empty symbol.** Accept `()` as `symbol("")` (recommended, one
   rule), or refuse it?
4. **JSON.** Write `"%name"` in `yay -t json` (recommended, the tagged
   precedent), or refuse a symbol there as YAML and TOML do?
5. **SHON.** `-S name` (recommended; `-S` is free) or another letter?
6. **Ordering.** Symbols after references, by name (recommended, the
   appended-kind precedent), or among the scalars, as Endo's `rankOrder`
   places symbols after strings?
7. **The CapData bridge's `@@` escape.** While Endo still reads `%@@x` as
   a well-known symbol, should `ysonToCapData` write a YAY symbol named
   `@@x` as `%@@@@x` and `capDataToYson` refuse an unescaped `%@@x`
   (recommended: YAY's own formats stay plain and Endo still decodes the
   symbol YAY meant; the escape leaves with Endo's rule), or should YSON
   itself carry Endo's escape?
8. **CBOR tag 280's array forms.** Refuse `[NAME]`, `[null, NAME]` and
   `[PACKAGE, NAME]` on read (recommended: YAY symbols are interned by name
   and have no package), or read `[NAME]` as the symbol `NAME`?
