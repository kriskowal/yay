# YAY Command Line Tool

The `yay` command line tool parses, validates, formats, and converts
[YAY](README.md) files.

## Installation

### Homebrew (macOS/Linux)

```bash
brew install kriskowal/yippee/yay
```

### npm

```bash
npm install -g binyay
```

### Rust

```bash
cargo install binyay
```

### Nix

```bash
nix profile install github:kriskowal/yay
# or, without installing:
nix run github:kriskowal/yay -- --help
```

### From Source

```bash
cd rust
cargo build --release
# Binary is at rust/target/release/yay
```

## Usage

```
yay [OPTIONS] [FILE|DIR]
```

When no file is specified, reads from stdin.
When a directory is specified, processes each `.yay` file directly in it,
not in its subdirectories, and exits 1 if any of them failed.
Only one file or directory may be named.

## Options

| Option | Description |
|--------|-------------|
| `-f, --from FORMAT` | Input format (default: `meh`, or `yay` with `--check`); supported: `meh`, `yay`, `json`, `yson`, `yaml`, `toml`, `cbor`, `md`, `yd` |
| `-t, --to FORMAT` | Output format (default: `yay`); supported: `yay`, `json`, `yson`, `js`, `go`, `python`, `rust`, `c`, `java`, `scheme`, `yaml`, `toml`, `cbor`, `diag`, `md`, `yd` |
| `-w, --write` | Write output to file with inferred extension |
| `-o, --output FILE` | Write output to specified file (not valid with directory input) |
| `--check` | Without `-t`: validate without producing output (exit 0 if valid, 1 if invalid). With `-t`: also require that writing the input as `-t` leaves it unchanged. See [Validation Mode](#validation-mode) |
| `-h, --help` | Print help |
| `-V, --version` | Print version |

Format names have aliases: `javascript` for `js`, `py` for `python`, `rs`
for `rust`, `scm` for `scheme` and `yml` for `yaml`. `-t meh` writes YAY.

### Input Formats

- **`meh`** (default): Accepts loose formatting (MEH - "Meh, close enough to YAY").
  This is lenient and reformats the input as YAY.
- **`yay`**: Enforces strict YAY syntax.
  Use this to validate that files are strict YAY.
- **`json`**: Standard JSON input. Every JSON object reads as an object,
  `{"#tag": …, "payload": …}` included: only YSON reads that as a tagged value.
- **`yson`**: JSON extended with YAY features (big integers, byte arrays).
- **`md`** (Mehdown): Markdown with YAY front matter, read as an object (see
  [Markdown](#markdown)). The front matter is read leniently, as MEH.
- **`yd`** (Yaydown): The same, with strict YAY front matter.

## Output Formats

### YAY (default)

Reformats the input as YAY, in the formatter's form.
This is useful for:
- Normalizing whitespace and formatting
- Aligning comments
- Wrapping long lines
- Converting between inline and block notation

```bash
yay input.yay                # Format and print to stdout
yay input.yay -o output.yay  # Format and write to file
```

### JSON

Converts YAY to JSON.
Note that some YAY features don't have direct JSON equivalents:
- Comments are discarded
- `infinity`, `-infinity`, and `nan` become `null`

The following YAY features cannot be represented in JSON and will cause an error:
- Integers (YAY integers are BigInts, which JSON cannot represent)
- Byte arrays

Use YSON format (`-t yson`) instead if your data contains these types.

A tagged value becomes the object YSON writes for it,
`{"#tag": tag, "payload": value}`. JSON has no tags, so `-f json` reads that
object back as a plain object with the keys `#tag` and `payload`, and a tag
does not survive a round trip through JSON. The lossless round trip is YSON:
`-f yson` reads the same object as the tagged value, and `-t yson` escapes a
plain key that begins with `#` (`"!#tag"`), so a plain object never reads
back as a tag.

A reference becomes the string YSON writes for it, `"$"` and the URI
(`"$https://example.com/"`). `-f json` reads that back as a string; `-f
yson` reads it as the reference, and refuses a `"$"` without a scheme.
YAML, TOML and CBOR refuse a reference, as they refuse a tagged value.

```bash
yay -t json strings.yay
```

```bash
echo '"ff8800" (rgb)' | yay -t json | yay -f json -t yay
# Output:
# {"#tag": "rgb", payload: "ff8800"}
```

```bash
echo '"ff8800" (rgb)' | yay -t yson | yay -f yson -t yay
# Output:
# "ff8800" (rgb)
```

### YSON

YSON is JSON extended with YAY features (big integers, byte arrays, special
float values).
YSON is [Endo's smallcaps](https://endojs.org) encoding. Bytes are written
`"*<hex>"`, the form [endojs/endo#2871](https://github.com/endojs/endo/pull/2871)
gives byteArrays, which `@endo/marshal` 1.10.0 does not yet decode.

```bash
yay -t yson input.yay
```

### JavaScript

Generates JavaScript code that evaluates to the YAY value:
- Big integers use `BigInt` notation (`123n`)
- Byte arrays become `Uint8Array.from([...])`
- Objects are wrapped in parentheses for expression context

```bash
yay -t js input.yay
```

### Go

Generates Go code representing the value using `any` type.

```bash
yay -t go input.yay
```

### Python

Generates Python code representing the value.

```bash
yay -t python input.yay
```

### Rust

Generates Rust code representing the value.

```bash
yay -t rust input.yay
```

### C

Generates C code with appropriate type declarations.

```bash
yay -t c input.yay
```

### Java

Generates Java code representing the value.

```bash
yay -t java input.yay
```

### Scheme

Generates Scheme code representing the value.

```bash
yay -t scheme input.yay
```

## Markdown

binyay reads markdown with YAY front matter in two flavors, named for how
strictly they read the front matter: **Mehdown** (`md`) reads it leniently, as
MEH, and **Yaydown** (`yd`) as strict YAY.

A markdown document is an object, `{...head, content}`: its front matter holds
every property except `content`, and its body is `content`, byte for byte.
One blank line separates the front matter from the body; it is syntax, not
part of `content`.

```markdown
---
created: "2026-10-10"
author: "kris"
---

# Title
```

reads as `{author: "kris", content: "# Title\n", created: "2026-10-10"}`.

```bash
yay -f md -t md README.md        # Reformat the front matter, leave the body alone
yay -f md -t yson README.md      # {"author": ..., "content": "...", ...}
yay -f yd --check README.md      # Strict front matter
yay -f yson -t md record.yson    # An object back to markdown
```

Front matter opens with a `---` line at the very start of the document and ends
at the next line that is exactly `---`.
Its content is YAY, and must be an object.
After the closing `---` line comes one blank line, then the body, which runs
to the end of the document and ends with a newline.
A document without front matter is all body.

Mehdown and Yaydown differ in how strictly they read:

- `-f md` (Mehdown) reads front matter leniently, as MEH, and skips any blank
  lines (empty, or only spaces and tabs) between the closing `---` and the
  body: none, one or several.
- `-f yd` (Yaydown) reads front matter as strict YAY, and wants exactly one
  empty line between the closing `---` and a body, and nothing after the
  closing `---` when there is no body.
  `yay -f yd --check` refuses a document with no blank line there, with more
  than one, with spaces on it, or with a blank line and no body after it.
- A body ends with a newline. `-f yd` refuses a non-empty body that does not
  (`the content does not end with a newline; end the file with a newline, or
  put "content" in the front matter as a string`), and so does
  `yay -f yd --check`. `-f md` reads such a body and adds the missing newline
  to `content`.

The two read every document that Yaydown accepts as the same object.

Reading a document:

- Each front matter property becomes a property of the object.
- A non-empty body becomes `content`, which ends with a newline (Mehdown adds
  one if the file lacks it; Yaydown refuses the document).
  A document whose front matter has `content`, of any type, and that also has
  a non-empty body, is refused.
- An empty body adds nothing, so a document with front matter only is just its
  front matter, and an empty document is `{}`.
- Front matter that is not an object (a list or a scalar) is refused.

Writing an object (`-t md` or `-t yd`):

- `-t md` and `-t yd` write the same document. Its front matter is YAY in the
  formatter's form, so the document is both valid Mehdown and valid Yaydown.
- Only an object can be written; an array or a scalar is refused.
- When `content` is a string that ends with a newline, the front matter is
  every other property and the body is `content`, written exactly, after the
  closing `---` and one blank line.
- Otherwise, when `content` is absent, empty, not a string, or a string
  without a final newline, the front matter is the whole object and the body
  is empty.
  So `{content: ""}` writes `content: ""` in the front matter, `{content: "hi"}`
  writes `content: "hi"` there, quoted, with or without other properties, and
  an object without `content` writes front matter only, with nothing after the
  closing `---`.

```bash
yay [ --content hi ] -t md
# Output:
# ---
# content: "hi"
# ---
```

```bash
yay [ --content $'hi\n' ] -t md
# Output:
# hi
```

- A `content` whose first line is blank cannot follow front matter as a body,
  since the blank line there is the separator; when the object has other
  properties, it stays in the front matter as a string instead.
  `{content: "\nx\n", title: "t"}` writes `content: "\nx\n"` and
  `title: "t"` between the fences.
  An object with `content` alone writes no front matter, so its body keeps its
  leading blank lines.
- Front matter is written one property per line, keys in order, and only when
  there is a property to write.
  A body that would itself read as front matter (it starts with a `---` line)
  gets empty fences, `---` and `---`, and the blank line before it.
- A property named `content` below the top level is an ordinary property.

These make the mapping exact both ways: every object reads back from the
document it writes, and every document that `-t md` (or `-t yd`) writes is the
document its object writes.
`-f md -t md` normalizes a document to that form, with one blank line after
the front matter however many it read, except that it keeps the front matter's
key order and comments.
A front matter `content` that is a string a body can carry (one that ends with
a newline), with an empty body, reads the same as a body, and normalizing moves
it into the body (reformatting the front matter from its value).
A front matter `content` without a final newline stays in the front matter.

## Validation Mode

`--check` writes no converted output. For each file that passes it prints
`<file>: ok` on stdout (nothing for stdin), and for each that fails it prints
the error on stderr. What it checks depends on whether `-t` is given.

Without `-t`, `--check` checks that the input is valid. It reads strict YAY by
default; use `--from meh` for lenient MEH, or any other input format.

```bash
yay --check input.yay              # Strict validation (the default)
yay --check --from meh input.yay   # Lenient validation
yay --check directory/             # Strict validation of all .yay files
```

With `-t`, `--check` checks that the input is valid and that writing it as `-t`
would leave it unchanged, byte for byte: that it is already formatted. When it
is not, binyay names the first line that differs, and the same command without
`--check` fixes it. `-f` still defaults to strict `yay`. Only pairs whose
output can equal their input are allowed:

| `-f` | `-t` |
|------|------|
| `yay`, `meh` | `yay` |
| `md`, `yd` | `md`, `yd` |

Any other pair is refused with an error, since its output is never the same
bytes as its input (`-f json -t yay`, say). Same-format pairs such as
`-f json -t json` are refused too: binyay's JSON and YSON writers sort keys and
respell numbers, so their output is binyay's layout rather than a form a
document is kept in.

```bash
yay --check -t yay input.yay           # Strict, and formatted
yay --check -f yd -t yd README.md      # Yaydown: front matter strict, document formatted
```

This is a formatting check, like `gofmt -l`, not canonicalization: two
documents with the same value can both pass and still differ, in key order,
quoting or comments.

## Formatting in Place

`-w` writes the output beside the input, with the output format's extension:
`.yay` for `yay` and `meh`, `.py` for `python`, `.rs` for `rust`, `.scm` for
`scheme`, `.md` for both `md` and `yd`, and the format's name for the rest.
For a `.yay` file and the default `-t yay`, that is the input file itself, so
`yay -w` rewrites a file in place, as `gofmt -w` does:

```bash
yay -w config.yay              # Read lenient MEH, write canonical YAY back
yay -f yay -w config.yay       # The same, but only if it is already strict YAY
yay -w configs/                # Every .yay file in configs/
```

The rewrite is atomic. binyay writes the new text to a temporary file in the
same directory and renames it over the old one, so a reader sees the old file
or the new one, never a mix. A file that fails to parse is left untouched, and
the command exits 1. The new file keeps the old one's permissions, and a
symbolic link is followed: the file it names is replaced and the link stays.
`-w` needs a file or a directory; it refuses stdin.

MEH reads almost anything, and what it cannot read as a value it reads as a
string: `a: {` becomes `a: "{"`. To see what `-w` would change before it
changes anything, check first. `--check -t yay` writes nothing and names the
first line that differs in each file, on stderr, so with stdout discarded it
lists the files that `-w` would rewrite, as `gofmt -l` does:

```bash
yay --check -f meh -t yay configs/ >/dev/null
```

## Formatting Behavior

The YAY formatter (default output) applies several transformations.

### Line Wrapping

Lines are wrapped at the configured width (default 80, configurable via `YAY_WRAP` environment variable).

**Inline to Block Conversion**:
Inline arrays and objects that exceed the line width are automatically converted to block form:

```yay
# Input (too long)
items: ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta"]

# Output (converted to block)
items:
- "alpha"
- "beta"
- "gamma"
- "delta"
- "epsilon"
- "zeta"
- "eta"
- "theta"
```

**Preserving User Choice**:
Short inline notation is preserved when it fits within the line width.
Block notation is always preserved (never converted to inline).

### Comment Handling

The formatter intelligently handles comments in block byte arrays.

**Comment Alignment**:
Comments are aligned to a consistent column within a block:

```yay
data: >
  ca fe ba be  # First comment
  de ad        # Second comment (aligned)
```

**Comment Joining**:
Fragmented comments (continuation lines without data) are joined:

```yay
# Input
data: >
  00 11 22 33  # This is a long
               # comment that spans lines.

# Output (joined if it fits)
data: >
  00 11 22 33  # This is a long comment that spans lines.
```

**Sentence Boundary Detection**:
Comments are NOT joined across sentence boundaries.
A line ending with `.`, `!`, or `?` marks a sentence end, UNLESS followed by a capitalized word (which indicates an abbreviation like "Mr. Smith"):

```yay
# These stay separate (period followed by lowercase = sentence end)
data: >
  00 11 22 33  # First sentence ends here.
               # the next thought continues.

# These get joined (period followed by capital = abbreviation pattern)
data: >
  00 11 22 33  # Please contact Mr.
               # Smith for details.
# Becomes:
data: >
  00 11 22 33  # Please contact Mr. Smith for details.
```

**Abbreviation Pair Detection**:
When wrapping, pairs of capitalized words separated by a period (like "Mr. Smith" or "Dr. Jones") are kept together.
This pattern-based detection avoids maintaining a fragile list of honorifics:

```yay
# Input
data: >
  00 11 22 33  # Please contact Mr. Smith for details about this matter.

# Output (Mr. Smith kept together)
data: >
  00 11 22 33  # Please contact
               # Mr. Smith for details about this matter.
```

The rule is: `Capital. Capital` indicates an abbreviation pair, not a sentence boundary.
Authors should ensure sentences end with punctuation.
If the next line must stay separate, start it with a lowercase word or use `!` or `?` as the sentence terminator.

**Bullet Points**:
Comments starting with `- ` are recognized as bullet points and wrapped with hanging indent:

```yay
# Input
data: >
  00 11 22 33  # - This is a bullet item that is quite long and needs wrapping.

# Output (hanging indent on continuation)
data: >
  00 11 22 33  # - This is a bullet item that is quite long and needs
               #   wrapping.
```

### Hex Formatting

Hex content in byte arrays is normalized with consistent spacing:
- Single space between bytes
- Double space between 4-byte words

```yay
data: >
  ca fe ba be  de ad be ef
  00 11 22 33  44 55 66 77
```

### Block Strings

A block string keeps its content lines and the runs of blank lines within
them. Its trailing blank lines are dropped, since they are not part of its
value, and it is followed by exactly one blank line, unless it is the last
thing in the document:

```yay
summary: `
  First paragraph.

  Second paragraph.

author: "Ada Lovelace"
notes: `
  The last field.
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `YAY_WRAP` | Line wrap width for formatting (default: 80) |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Parse error or invalid input |

## Examples

### Format a file

```bash
yay config.yay
```

### Strictly validate the YAY files in a directory

```bash
yay --check .
```

### Leniently validate the YAY files in a directory

```bash
yay --from meh --check .
```

### Convert to YSON

```bash
yay -t yson data.yay > data.yson
```

### Convert JSON to YAY

```bash
yay -f json -t yay data.json
```

### Convert all YAY files in a directory to YSON (write to files)

```bash
yay -t yson -w ./configs/
```

### Format with custom line width

```bash
YAY_WRAP=120 yay wide-file.yay
```

### Process stdin (JSON to YAY)

```bash
echo '{"a": 1, "b": 2}' | yay -f json -t yay
# Output:
# {a: 1.0, b: 2.0}
```

### Read a SHON value from stdin

In a SHON expression (see [SHON.md](SHON.md)), `-s -` reads stdin as a
string and `-b -` reads it as bytes, so a pipe can supply one value of a
document built on the command line:

```bash
echo hi | yay [ --content -s - ] -t md
# Output:
# hi
```

Stdin can be read only once: `yay` refuses a command line that names `-`
after `-s` or `-b` more than once, or that also names `-` as its input, before
reading anything. A file named `-` is reached as `./-`.

### Generate Go code from YAY

```bash
yay -t go config.yay > config.go
```

## Error Handling

### JSON Incompatibility

When converting to JSON, the tool will report an error if the document contains
types that cannot be represented in JSON:

```bash
echo '<cafe>' | yay -t json
# Error:
```

This produces:

```
Error: Cannot convert to JSON because the document contains byte arrays.
Hint: Try using YSON format instead (-t yson), which supports these types.
```

```bash
echo '9007199254740992' | yay -t json
# Error:
```

This produces:

```
Error: Cannot convert to JSON because the document contains big integers.
Hint: Try using YSON format instead (-t yson), which supports these types.
```

Use YSON format to preserve these types:

```bash
echo '<cafe>' | yay -t yson
# Output:
# "*cafe"
```

```bash
echo '9007199254740992' | yay -t yson
# Output:
# "+9007199254740992"
```
