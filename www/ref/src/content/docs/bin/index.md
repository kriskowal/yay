---
title: "The yay command"
description: "The YAY 3.0.0 command line, option by option."
sidebar: {"label": "The yay command"}
---

`yay` is the YAY command, built from [Rust's `binyay`](https://github.com/kriskowal/yay/tree/main/rust/binyay). It reads one document in one format and writes it in another, formats YAY, checks that files are valid or already formatted, and builds values from command-line words (SHON). It is the only command-line tool among the ports: `npm install -g binyay` and `brew install kriskowal/tap/yay` install the same native binary, and `cargo install binyay` builds it. My tools wrote this page for yay 3.0.0 from the source, `rust/binyay/src/main.rs`, and ran each example below on copies of corpus files, capturing its output as it is.

```
yay [OPTIONS] [FILE|DIR|-]
yay [OPTIONS] SHON-EXPRESSION
```

## Options

| Option | Long form | Argument | What it does |
|---|---|---|---|
| `-f` | `--from` | a format | The input format. Default `meh`, or `yay` with `--check`. |
| `-t` | `--to` | a format | The output format. Default `yay`. |
| `-w` | `--write` | | Write the output beside the input, named with the output format's extension. For a `.yay` input written as YAY, that is the input file: see [In place](#in-place-like-gofmt--w). |
| `-o` | `--output` | a file | Write the output to that file instead of stdout. Not with `-w`, not with a directory. |
| | `--check` | | Write no converted output; check the input. Without `-t`, that it is valid; with `-t`, that it is already formatted as `-t`. |
| `-h` | `--help` | | Print the help and exit 0. |
| `-V` | `--version` | | Print `yay 3.0.0` and exit 0. |
| `-` | | | Read stdin, which is also what happens with no path at all. |

An option is recognized wherever it stands on the command line, before or after the path. Each option is its own word: `-fmeh` and `-wt` are unknown options. One path at most may be named; a second is an error. `-h` and `-V` act as soon as they are read, so `yay -V --bogus` prints the version.

The help, `yay --help`:

<pre><code>yay - YAY command-line tool&#10;&#10;USAGE:&#10;    yay [OPTIONS] [FILE|DIR]&#10;&#10;ARGS:&#10;    [FILE|DIR]    Input file or directory (reads from stdin if not provided)&#10;                  When a directory is given, processes all .yay files in it&#10;&#10;OPTIONS:&#10;    -f, --from &lt;FORMAT&gt;    Input format [default: meh, or yay when --check]&#10;                           Supported: meh, yay, json, yson, yaml, toml, cbor,&#10;                           md (Mehdown: markdown, front matter read as MEH),&#10;                           yd (Yaydown: markdown, strict YAY front matter)&#10;                           &#10;                           &#x27;meh&#x27; (default) accepts loose formatting and reformats&#10;                           it as YAY. &#x27;yay&#x27; enforces strict YAY syntax&#10;                           before transformation.&#10;                           &#10;                           When --check is used, the default flips to &#x27;yay&#x27;&#10;                           (strict). Use --from meh to check lenient syntax.&#10;    &#10;    -t, --to &lt;FORMAT&gt;      Output format&#10;                           Supported: yay, json, yson, js, go, python, rust, c,&#10;                                      java, scheme, yaml, toml, cbor, diag, md, yd&#10;    &#10;    -w, --write            Write output to file with inferred extension&#10;    &#10;    -o, --output &lt;FILE&gt;    Write output to specified file (not valid with directory input)&#10;    &#10;    --check                What it checks depends on whether -t is given.&#10;                           Without -t: check that input is valid (exit 0 if&#10;                           valid, 1 if invalid). Defaults to strict YAY input;&#10;                           use --from meh for lenient.&#10;                           With -t: check that input is valid and that writing&#10;                           it as -t would leave it unchanged, byte for byte; on&#10;                           a difference, report the first line that differs.&#10;                           Takes -f yay or meh with -t yay, and -f md or yd&#10;                           with -t md or yd; refuses any other pair.&#10;    &#10;    -h, --help             Print help&#10;    &#10;    -V, --version          Print version&#10;&#10;EXAMPLES:&#10;    # Reformat a MEH file as YAY (default behavior)&#10;    yay config.meh&#10;    &#10;    # Strictly validate a YAY file (--check defaults to strict)&#10;    yay --check config.yay&#10;    &#10;    # Validate with lenient parsing (meh)&#10;    yay --check --from meh config.yay&#10;    &#10;    # Validate all YAY files in a directory strictly&#10;    yay --check ./configs/&#10;&#10;    # Check that a YAY file is valid and in the formatter&#x27;s form:&#10;    # that -t yay would write it unchanged&#10;    yay --check -t yay config.yay&#10;&#10;    # The same for a Yaydown document&#10;    yay --check -f yd -t yd notes.md&#10;    &#10;    # Convert YAY to JSON (lenient input)&#10;    yay -t json config.yay&#10;    &#10;    # Convert YAY to JSON (strict input)&#10;    yay -f yay -t json config.yay&#10;    &#10;    # Convert JSON to YAY&#10;    yay -f json -t yay data.json&#10;    &#10;    # Convert YAY to YAML&#10;    yay -t yaml config.yay&#10;    &#10;    # Convert YAML to YAY&#10;    yay -f yaml -t yay config.yaml&#10;    &#10;    # Convert YAY to TOML&#10;    yay -t toml config.yay&#10;    &#10;    # Convert TOML to YAY&#10;    yay -f toml -t yay config.toml&#10;    &#10;    # Convert YAY to CBOR (binary)&#10;    yay -t cbor config.yay -o config.cbor&#10;    &#10;    # Convert CBOR to YAY&#10;    yay -f cbor -t yay config.cbor&#10;    &#10;    # View CBOR in diagnostic notation (RFC 8949 §8)&#10;    yay -f cbor -t diag config.cbor&#10;    &#10;    # Generate Go code from YAY&#10;    yay -t go config.yay &gt; config.go&#10;    &#10;    # Convert all YAY files in a directory to JSON&#10;    yay -t json -w ./configs/&#10;    &#10;    # Convert YAY to YSON (JSON with YAY extensions)&#10;    yay -t yson config.yay -o config.yson&#10;    &#10;    # SHON: construct data from command-line arguments&#10;    yay [ --name hello --count 42 ]&#10;    yay -t json [ --x 1.0 --y 2.0 ]&#10;    yay -t yson -x cafe&#10;    yay -b image.png -o image.yay&#10;    yay -s message.txt&#10;    echo hi | yay [ --content -s - ] -t md   # -s - and -b - read stdin&#10;&#10;</code></pre>

## Formats

`-f` and `-t` take the same names, and the option parser accepts each for both, but `yay` cannot read every format. A writable but unreadable name, such as `-f js`, is accepted by the option parser and refused when the input is read.

| Name | Aliases | `-f` reads | `-t` writes | `-w` extension |
|---|---|---|---|---|
| `meh` | | MEH, lenient YAY (the default input) | YAY | `.yay` |
| `yay` | | strict YAY | YAY (the default output) | `.yay` |
| `json` | | JSON | JSON | `.json` |
| `yson` | | YSON, JSON with YAY's types | YSON | `.yson` |
| `yaml` | `yml` | YAML | YAML | `.yaml` |
| `toml` | | TOML | TOML | `.toml` |
| `cbor` | | CBOR, binary | CBOR, binary | `.cbor` |
| `diag` | | no | CBOR diagnostic notation | `.diag` |
| `md` | | Mehdown: Markdown with loose YAY front matter | Markdown | `.md` |
| `yd` | | Yaydown: Markdown with strict YAY front matter | Markdown | `.md` |
| `js` | `javascript` | no | JavaScript code | `.js` |
| `go` | | no | Go code | `.go` |
| `python` | `py` | no | Python code | `.py` |
| `rust` | `rs` | no | Rust code | `.rs` |
| `c` | | no | C code | `.c` |
| `java` | | no | Java code | `.java` |
| `scheme` | `scm` | no | Scheme code | `.scm` |

The same object as YAY, JSON's neighbour YSON, and a language target:

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay object.yay&#10;answer: 42&#10;error: 404</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t yson object.yay&#10;{&#10;  &quot;answer&quot;: &quot;+42&quot;,&#10;  &quot;error&quot;: &quot;+404&quot;&#10;}</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t js object.yay&#10;({ &quot;answer&quot;: 42n, &quot;error&quot;: 404n })</code></pre><div class="label status">exit status 0</div></div>


JSON has no integers, only numbers, and no tags: `-t json` refuses an integer and suggests YSON, which has both.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t json object.yay&#10;<span class="err">Error: Cannot convert to JSON because the document contains integers (YAY integers are BigInts).&#10;Hint: Try using YSON format instead (-t yson), which supports these types.&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/tagged-inline-root.yay" data-case="test/yay/tagged-inline-root.yay">test/yay/tagged-inline-root.yay</a></div><pre><code>$ yay -t yson tagged.yay&#10;{&#10;  &quot;#tag&quot;: &quot;com.example/rgb-string&quot;,&#10;  &quot;payload&quot;: &quot;ffffff&quot;&#10;}</code></pre><div class="label status">exit status 0</div></div>


Reading JSON, a number with a fraction or an exponent is a float and the rest are integers:

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/json/number-float-avogadro.json" data-case="test/json/number-float-avogadro.json">test/json/number-float-avogadro.json</a></div><pre><code>$ yay -f json data.json&#10;602200000000000000000000.0</code></pre><div class="label status">exit status 0</div></div>


CBOR is binary, so `-t cbor` writes raw bytes; `-t diag` writes the same as text:

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-block-basic.yay" data-case="test/yay/bytearray-block-basic.yay">test/yay/bytearray-block-basic.yay</a></div><pre><code>$ yay -t diag bytes.yay&#10;h&#x27;b0b5c0ff&#x27;</code></pre><div class="label status">exit status 0</div></div>


## Input: a file, stdin or a directory

With no path, or with `-`, `yay` reads stdin. A file named `-` is `./-`.

<div class="run"><pre><code>$ printf &#x27;%s\n&#x27; &#x27;answer:   42&#x27; | yay &#10;answer: 42</code></pre><div class="label status">exit status 0</div></div>


A directory is read one level deep: each file directly in it whose name ends in `.yay`, in the order the system lists them, and never its subdirectories. Below, `yay` reads neither `dir/notes.txt` nor `dir/sub/c.yay`. `-f` applies to each file, and other files are skipped. The command goes on after a failing file and exits 1 if any failed. `-o` is refused with a directory; `-w` and `--check` work across it.

<div class="run"><pre><code>$ yay --check dir&#10;dir/a.yay: ok</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ yay -o out.yay dir&#10;<span class="err">Error: --output cannot be used with directory input&#10;</span></code></pre><div class="label status">exit status 1</div></div>


## Output: stdout, `-o` and `-w`

Output goes to stdout unless `-o FILE` names a file or `-w` writes beside the input. Text output to stdout always ends with a newline. `-w` and `-o` together are an error, and `-w` needs a file: it refuses stdin.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t yson -o object.yson object.yay</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ cat object.yson&#10;{&#10;  &quot;answer&quot;: &quot;+42&quot;,&#10;  &quot;error&quot;: &quot;+404&quot;&#10;}</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t yson -w object.yay</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ ls&#10;bad.yay&#10;bytes.yay&#10;data.json&#10;dir&#10;doc.md&#10;loose.yay&#10;object.yay&#10;object.yson&#10;tagged.yay</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ printf &#x27;%s\n&#x27; &#x27;a: 1&#x27; | yay -w&#10;<span class="err">Error: --write requires an input file&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -w -o x.yay object.yay&#10;<span class="err">Error: --write and --output are mutually exclusive&#10;</span></code></pre><div class="label status">exit status 1</div></div>


Writes are atomic: the new text goes to a temporary file in the same directory, which is renamed over the target, so a reader sees the old file or the new one and never a part. A symbolic link is followed and kept, and an existing file keeps its permissions. A device such as `/dev/stdout` is written directly.

## `--check`

`--check` writes no converted output. For each file that passes it prints `FILE: ok` on stdout, and for each that fails, the error on stderr. It prints nothing for stdin that passes, and it exits 1 if any input failed. Its input default is strict `yay`, not `meh`.

Without `-t`, it checks that the input is valid:

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay --check object.yay&#10;object.yay: ok</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nay/array-as-key.nay" data-case="test/nay/array-as-key.nay">test/nay/array-as-key.nay</a></div><pre><code>$ yay --check bad.yay&#10;<span class="err">bad.yay: Unexpected character &quot;:&quot; at 1:4 of &lt;bad.yay&gt;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay --check loose.yay&#10;<span class="err">loose.yay: Unexpected space after &quot;,&quot; at 1:12 of &lt;loose.yay&gt;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay --check -f meh loose.yay&#10;loose.yay: ok</code></pre><div class="label status">exit status 0</div></div>


With `-t`, it checks that writing the input as `-t` would leave it unchanged, byte for byte: that it is already formatted. It names the first line that differs. Only pairs whose output can equal their input are allowed: `-f yay` or `meh` with `-t yay`, and `-f md` or `yd` with `-t md` or `yd`.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay --check -f meh -t yay loose.yay&#10;<span class="err">loose.yay: not formatted at line 1: expected &quot;items: [1, 2, 3]&quot;, found &quot;items: [1,  2,  3]&quot;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay --check -t yay object.yay&#10;object.yay: ok</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay --check -t json object.yay&#10;<span class="err">Error: --check -f yay -t json: json output is never the same bytes as yay input&#10;Hint: --check with -t compares the output with the input; it takes -f yay or meh with -t yay, and -f md or yd with -t md or yd. Without -t, --check checks validity.&#10;</span></code></pre><div class="label status">exit status 1</div></div>


## Markdown with front matter: `md` and `yd`

`-f md` (Mehdown) and `-f yd` (Yaydown) read a Markdown document whose front matter, between `---` lines, is YAY, loose or strict. The document is an object: the front matter's properties, and the body as `content`. `-t md` and `-t yd` write that object back as a document, and with `-w` write `.md`. Any other `-t` writes the object.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-empty-key.md" data-case="test/from-md/array-item-empty-key.md">test/from-md/array-item-empty-key.md</a></div><pre><code>$ yay -f md doc.md&#10;items:&#10;  - {&quot;&quot;: &quot;The empty key opens this item&quot;, b: 2}</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-empty-key.md" data-case="test/from-md/array-item-empty-key.md">test/from-md/array-item-empty-key.md</a></div><pre><code>$ yay -f md -t md doc.md&#10;---&#10;items:&#10;  - &quot;&quot;: &quot;The empty key opens this item&quot;&#10;    b: 2&#10;---</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-empty-key.md" data-case="test/from-md/array-item-empty-key.md">test/from-md/array-item-empty-key.md</a></div><pre><code>$ yay --check -f md -t md doc.md&#10;doc.md: ok</code></pre><div class="label status">exit status 0</div></div>


## SHON: values from command-line words

A SHON expression is the whole input, so it takes no path and no `-f`. It starts at `[`, `[]`, `[--]`, `-x`, `-b` or `-s`; the options after it are read as usual. `-s -` and `-b -` read a string or bytes from stdin, which can be read only once. `SHON.md` in the repository is SHON's reference.

<div class="run"><pre><code>$ yay &#x27;[&#x27; --name hello --count 42 --tags &#x27;[&#x27; a b &#x27;]&#x27; &#x27;]&#x27;&#10;count: 42&#10;name: &quot;hello&quot;&#10;tags: [&quot;a&quot;, &quot;b&quot;]</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ yay -x c0ff -t yson&#10;&quot;*c0ff&quot;</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ printf &#x27;%s\n&#x27; &#x27;from stdin&#x27; | yay -s -&#10;&quot;from stdin&quot;</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ printf &#x27;%s\n&#x27; &#x27;x&#x27; | yay -s - -&#10;<span class="err">Error: stdin can be read only once, but both -s/-b - and the input - read it&#10;</span></code></pre><div class="label status">exit status 1</div></div>


## In place, like `gofmt -w`

`yay -w file.yay` reformats a file in place, as `gofmt -w` does: `-w` writes beside the input with the output format's extension, the default output is YAY, so a `.yay` input is rewritten as itself. Across a directory, `yay -w dir` rewrites each `.yay` file in it, one level deep. The rewrite is atomic, by a temporary file and a rename, and a file that fails to parse is left as it was. There is no list-only flag like `gofmt -l`: `yay --check -f meh -t yay dir >/dev/null` lists on stderr each file that `-w` would change, and exits 1 if there is one. [Reformatting MEH to YAY](/yay/3.0.0/ref/bin/meh/) works an example.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nay/array-as-key.nay" data-case="test/nay/array-as-key.nay">test/nay/array-as-key.nay</a></div><pre><code>$ yay -f yay -w bad.yay&#10;<span class="err">bad.yay: Unexpected character &quot;:&quot; at 1:4 of &lt;bad.yay&gt;&#10;</span></code></pre><div class="label status">exit status 1 · bad.yay is unchanged</div></div>


## Environment

`YAY_WRAP` sets the width YAY output wraps at, 80 by default.

## Exit status

`yay` exits 0 on success and 1 on any failure: invalid input, a failed check, a conversion the output format cannot hold, an unreadable or unwritable file, and a wrong command line: an unknown option or format, a missing argument, two paths, or `-w` with `-o`. It never exits 2. Every message goes to stderr, starting `Error: ` for a command-line or conversion error, `FILE: ` for a parse error in a named file, and `Parse error: ` for one in stdin. Some add a `Hint: ` line.

<div class="run"><pre><code>$ yay --bogus&#10;<span class="err">Error: Unknown option: --bogus&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay -t xml object.yay&#10;<span class="err">Error: Unknown format: xml&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><pre><code>$ yay -f&#10;<span class="err">Error: -f requires a format argument&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a> <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-block-basic.yay" data-case="test/yay/bytearray-block-basic.yay">test/yay/bytearray-block-basic.yay</a></div><pre><code>$ yay object.yay bytes.yay&#10;<span class="err">Error: Multiple input paths not supported&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><pre><code>$ yay missing.yay&#10;<span class="err">Error reading missing.yay: No such file or directory (os error 2)&#10;</span></code></pre><div class="label status">exit status 1</div></div>


## What `CLI.md` said that the source does not

- A directory is read one level deep, not recursively.
- `--check` is not silent: it prints `FILE: ok` for each file that passes.
- `yay --check .` is strict, not lenient: `--check` reads `yay` by default.
- `-f` also reads `yaml`, `toml` and `cbor`, and `-t` also writes `yaml`, `toml`, `cbor` and `diag`; the format names have aliases.
- Only one path may be named, and an option may follow it.
- `-w` writes `.md` for both `-t md` and `-t yd`.

The `tower/yay-fmt-in-place` branch corrects `CLI.md` on each, and makes `-w` atomic.

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
