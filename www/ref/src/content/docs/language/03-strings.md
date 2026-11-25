---
title: "Strings"
description: "YAY 3.0.0: strings, one example per form."
sidebar: {"label": "3. Strings"}
---

Four ways to write a string: double-quoted with escapes, single-quoted without, concatenated from quoted lines, and the block string.

## Double-quoted

<p>Double quotes, on one line.</p><div class="case yay" id="yay-string-inline-doublequote-basic"><div class="name">string-inline-doublequote-basic</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-inline-doublequote-basic.yay" data-case="test/yay/string-inline-doublequote-basic.yay">test/yay/string-inline-doublequote-basic.yay</a></div><pre><code>&quot;This will all end in tears.&quot;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-inline-doublequote-basic.js" data-case="test/js/string-inline-doublequote-basic.js">test/js/string-inline-doublequote-basic.js</a></div><pre><code>&quot;This will all end in tears.&quot;&#10;</code></pre></div></div></div>

## Escapes

<p>Inside double quotes, a backslash escapes a quote, a backslash, a slash, the control characters <code>b</code>, <code>f</code>, <code>n</code>, <code>r</code> and <code>t</code>, and a code point as <code>\u{...}</code>.</p><div class="case yay" id="yay-string-inline-doublequote-escapes"><div class="name">string-inline-doublequote-escapes</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-inline-doublequote-escapes.yay" data-case="test/yay/string-inline-doublequote-escapes.yay">test/yay/string-inline-doublequote-escapes.yay</a></div><pre><code>&quot;\&quot;\\\/\b\f\n\r\t\u{263A}&quot;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-inline-doublequote-escapes.js" data-case="test/js/string-inline-doublequote-escapes.js">test/js/string-inline-doublequote-escapes.js</a></div><pre><code>&#x27;&quot;\\/\b\f\n\r\t☺&#x27;&#10;</code></pre></div></div></div>

## Single-quoted

<p>Single quotes, with no escapes but <code>\&#x27;</code>.</p><div class="case yay" id="yay-string-inline-singlequote-basic"><div class="name">string-inline-singlequote-basic</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-inline-singlequote-basic.yay" data-case="test/yay/string-inline-singlequote-basic.yay">test/yay/string-inline-singlequote-basic.yay</a></div><pre><code>&#x27;Are you suggesting coconuts migrate?&#x27;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-inline-singlequote-basic.js" data-case="test/js/string-inline-singlequote-basic.js">test/js/string-inline-singlequote-basic.js</a></div><pre><code>&quot;Are you suggesting coconuts migrate?&quot;&#10;</code></pre></div></div></div>

## Concatenated

<p>Quoted strings on the lines under a key join into one string.</p><div class="case yay" id="yay-string-multiline-concat"><div class="name">string-multiline-concat</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-multiline-concat.yay" data-case="test/yay/string-multiline-concat.yay">test/yay/string-multiline-concat.yay</a></div><pre><code>confession:&#10;  &quot;I&#x27;m not dead yet. &quot;&#10;  &quot;I feel happy!&quot;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-multiline-concat.js" data-case="test/js/string-multiline-concat.js">test/js/string-multiline-concat.js</a></div><pre><code>({ &quot;confession&quot;: &quot;I&#x27;m not dead yet. I feel happy!&quot; })&#10;</code></pre></div></div></div>

## Block string at the root

<p>A backtick starts a block string: the text after it and on the indented lines below, each line ending with a newline.</p><div class="case yay" id="yay-string-block-root-same-line"><div class="name">string-block-root-same-line</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-block-root-same-line.yay" data-case="test/yay/string-block-root-same-line.yay">test/yay/string-block-root-same-line.yay</a></div><pre><code>` I think you ought to know I&#x27;m feeling very depressed.&#10;  This will all end in tears.&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-block-root-same-line.js" data-case="test/js/string-block-root-same-line.js">test/js/string-block-root-same-line.js</a></div><pre><code>&quot;I think you ought to know I&#x27;m feeling very depressed.\nThis will all end in tears.\n&quot;&#10;</code></pre></div></div></div>

## Block string under a key

<p>Under a key, the backtick ends the line and the text is indented below it.</p><div class="case yay" id="yay-string-block-property"><div class="name">string-block-property</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/string-block-property.yay" data-case="test/yay/string-block-property.yay">test/yay/string-block-property.yay</a></div><pre><code>message: `&#10;  By Grabthar&#x27;s hammer, we live to tell the tale.&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/string-block-property.js" data-case="test/js/string-block-property.js">test/js/string-block-property.js</a></div><pre><code>({&#10;  &quot;message&quot;: &quot;By Grabthar&#x27;s hammer, we live to tell the tale.\n&quot;,&#10;})&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Strings in GRAMMAR.md</summary><div class="grammar"><h4>Strings</h4><h4>Double-Quoted Strings</h4><pre><code>double-quoted = &#x27;&quot;&#x27; { dq-char } &#x27;&quot;&#x27; ;&#10;&#10;dq-char       = dq-literal | dq-escape ;&#10;&#10;dq-literal    = char - LF - &#x27;&quot;&#x27; - &#x27;\&#x27; ;&#10;&#10;dq-escape     = &#x27;\&quot;&#x27; | &#x27;\\&#x27; | &#x27;\/&#x27; | &#x27;\b&#x27; | &#x27;\f&#x27;&#10;              | &#x27;\n&#x27; | &#x27;\r&#x27; | &#x27;\t&#x27;&#10;              | unicode-escape ;&#10;&#10;unicode-escape = &#x27;\u{&#x27; hex-digits-1-to-6 &#x27;}&#x27; ;&#10;&#10;hex-digits-1-to-6 = hex-digit { hex-digit }  /* 1 to 6 digits */ ;&#10;&#10;hex-digit     = &quot;0&quot;..&quot;9&quot; | &quot;a&quot;..&quot;f&quot; | &quot;A&quot;..&quot;F&quot; ;</code></pre>
<p>The <code>\u{...}</code> escape accepts 1 to 6 hex digits representing a Unicode scalar value. Surrogates (U+D800..U+DFFF) and code points above U+10FFFF are forbidden. The four-digit <code>\uXXXX</code> form (without braces) is not supported.</p><h4>Single-Quoted Strings</h4><p>Single-quoted strings are literal. Only <code>\&#x27;</code> and <code>\\</code> are recognized as escapes; all other backslash sequences are literal content.</p>
<pre><code>single-quoted = &quot;&#x27;&quot; { sq-char } &quot;&#x27;&quot; ;&#10;&#10;sq-char       = char - LF - &quot;&#x27;&quot; - &#x27;\&#x27;&#10;              | &quot;\&#x27;&quot; | &quot;\\&quot; ;</code></pre><h4>Block Strings</h4><p>Block strings use the backtick (<code></code> <code> </code>`) as an introducer. The block string body consists of subsequent lines at deeper indent.</p>
<p><strong>At root level or as an array item:</strong></p>
<pre><code>block-string-open⟨n⟩ = &quot;`&quot; [ SP text-to-eol ] LF&#10;                        block-string-body⟨n⟩ ;</code></pre>
<p>When content follows <code></code> <code> </code>` on the same line, it becomes the first line of the string (no leading newline). When the backtick is alone, the result begins with a leading newline.</p>
<p><strong>As a property value:</strong></p>
<pre><code>block-string-prop⟨n⟩ = &quot;`&quot; LF&#10;                        block-string-body⟨n⟩ ;</code></pre>
<p>The backtick must be alone on the line. There is no implicit leading newline.</p>
<p><strong>Body:</strong></p>
<pre><code>block-string-body⟨n⟩ = { block-string-line⟨n⟩ } ;&#10;&#10;block-string-line⟨n⟩ = INDENT(m) text-to-eol LF   /* where m &gt; n */&#10;                      | blank-line ;</code></pre>
<p>Semantics:</p>
<ul><li>The minimum indentation of non-blank body lines is stripped; additional indentation is preserved.</li><li>Empty lines within the block are preserved as newlines.</li><li>Trailing empty lines collapse to a single trailing newline.</li><li>No escape sequences are recognized; backslash and <code>#</code> are literal content.</li><li>Tab characters are forbidden.</li></ul>
<p><strong>Formatted form:</strong></p>
<p>In the formatter&#x27;s form, a block string is followed by exactly one blank line, unless it is the last thing in the document, which then ends at the string&#x27;s last line. The rule holds at every depth and whatever follows the string: a sibling property, a key at a lesser indent, or the next list item.</p>
<pre><code>notes:&#10;  summary: `&#10;    First paragraph.&#10;&#10;    Second paragraph.&#10;&#10;  author: &quot;Ada Lovelace&quot;&#10;items:&#10;- ` One.&#10;&#10;- title: &quot;two&quot;&#10;  body: `&#10;    Two.&#10;&#10;end: `&#10;  The last thing in the document.</code></pre>
<p>The blank line never changes a value. Trailing empty lines are not content (they collapse to the single trailing newline), so a reader cannot take the separating blank line for part of the string, and reads a document the same with or without it. Readers accept both forms. <code>yay -t yay</code> writes the formatted one, and <code>yay --check -t yay</code> refuses a document that is not in it.</p>
<p>It follows that a block string&#x27;s value always ends in exactly one newline, after a line that is not empty. A string whose last line is empty (<code>&quot;a\n\n&quot;</code>), or that does not end in a newline (<code>&quot;a\nb&quot;</code>), cannot be written as a block string; the formatter writes it as a double-quoted string with <code>\n</code> escapes.</p><h4>Concatenated Strings</h4><p>Multiple quoted strings on consecutive lines at the same deeper indent are concatenated into a single string. At least two lines are required.</p>
<pre><code>concatenated-string⟨n⟩ = INDENT(m) quoted-string LF&#10;                          INDENT(m) quoted-string LF&#10;                          { INDENT(m) quoted-string LF }   /* where m &gt; n */ ;&#10;&#10;quoted-string = double-quoted | single-quoted ;</code></pre>
<p>Each line must contain exactly one complete quoted string.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
