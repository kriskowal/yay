---
title: "Symbols"
description: "YAY 3.0.0: symbols, one example per form."
sidebar: {"label": "9. Symbols"}
---

A symbol is a name distinguished from a string by type. Parentheses hold its name wherever there is no payload for them to tag.

## Root symbol

<p>A parenthesized name at the root is a symbol.</p><div class="case yay" id="yay-symbol-root"><div class="name">symbol-root</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-root.yay" data-case="test/yay/symbol-root.yay">test/yay/symbol-root.yay</a></div><pre><code>(method-name)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-root.js" data-case="test/js/symbol-root.js">test/js/symbol-root.js</a></div><pre><code>symbol(&quot;method-name&quot;)&#10;</code></pre></div></div></div>

## Empty symbol

<p>Empty parentheses hold the empty symbol name.</p><div class="case yay" id="yay-symbol-empty"><div class="name">symbol-empty</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-empty.yay" data-case="test/yay/symbol-empty.yay">test/yay/symbol-empty.yay</a></div><pre><code>()&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-empty.js" data-case="test/js/symbol-empty.js">test/js/symbol-empty.js</a></div><pre><code>symbol(&quot;&quot;)&#10;</code></pre></div></div></div>

## Escaped symbol

<p>Symbol names use the tag escape rules.</p><div class="case yay" id="yay-symbol-escaped"><div class="name">symbol-escaped</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-escaped.yay" data-case="test/yay/symbol-escaped.yay">test/yay/symbol-escaped.yay</a></div><pre><code>(a\)b)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-escaped.js" data-case="test/js/symbol-escaped.js">test/js/symbol-escaped.js</a></div><pre><code>symbol(&quot;a)b&quot;)&#10;</code></pre></div></div></div>

## Property value

<p>A property may hold a symbol.</p><div class="case yay" id="yay-symbol-property"><div class="name">symbol-property</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-property.yay" data-case="test/yay/symbol-property.yay">test/yay/symbol-property.yay</a></div><pre><code>type: (list)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-property.js" data-case="test/js/symbol-property.js">test/js/symbol-property.js</a></div><pre><code>({ &quot;type&quot;: symbol(&quot;list&quot;),&#10;})&#10;</code></pre></div></div></div>

## Array item

<p>A block-array item may be a symbol.</p><div class="case yay" id="yay-symbol-item"><div class="name">symbol-item</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-item.yay" data-case="test/yay/symbol-item.yay">test/yay/symbol-item.yay</a></div><pre><code>- (a)&#10;- (b) (t)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-item.js" data-case="test/js/symbol-item.js">test/js/symbol-item.js</a></div><pre><code>[symbol(&quot;a&quot;), tagged(&quot;t&quot;, symbol(&quot;b&quot;))]&#10;</code></pre></div></div></div>

## Inline array

<p>Symbols may appear in inline arrays.</p><div class="case yay" id="yay-symbol-inline-array"><div class="name">symbol-inline-array</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-inline-array.yay" data-case="test/yay/symbol-inline-array.yay">test/yay/symbol-inline-array.yay</a></div><pre><code>[(a), (b) (t), 1]&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-inline-array.js" data-case="test/js/symbol-inline-array.js">test/js/symbol-inline-array.js</a></div><pre><code>[symbol(&quot;a&quot;), tagged(&quot;t&quot;, symbol(&quot;b&quot;)), 1n]&#10;</code></pre></div></div></div>

## Inline object

<p>Symbols may appear as object values.</p><div class="case yay" id="yay-symbol-inline-object"><div class="name">symbol-inline-object</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-inline-object.yay" data-case="test/yay/symbol-inline-object.yay">test/yay/symbol-inline-object.yay</a></div><pre><code>{kind: (add), n: 2}&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-inline-object.js" data-case="test/js/symbol-inline-object.js">test/js/symbol-inline-object.js</a></div><pre><code>({ &quot;kind&quot;: symbol(&quot;add&quot;), &quot;n&quot;: 2n,&#10;})&#10;</code></pre></div></div></div>

## Tagged symbol

<p>A symbol may itself carry a suffix tag.</p><div class="case yay" id="yay-symbol-root-tagged"><div class="name">symbol-root-tagged</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/symbol-root-tagged.yay" data-case="test/yay/symbol-root-tagged.yay">test/yay/symbol-root-tagged.yay</a></div><pre><code>(symbol) (tag)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/symbol-root-tagged.js" data-case="test/js/symbol-root-tagged.js">test/js/symbol-root-tagged.js</a></div><pre><code>tagged(&quot;tag&quot;, symbol(&quot;symbol&quot;))&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Symbols in GRAMMAR.md</summary><div class="grammar"><h4>Tagged Values</h4><p>A tagged value is a tag, which is a string, and one payload, which is any value. A tag is always written in parentheses: after an inline value, one space and then the tag; before a block, the tag where the block is introduced, with the block below.</p>
<pre><code>tag         = &quot;(&quot; { tag-char } &quot;)&quot; ;&#10;tag-char    = tag-literal | tag-escape ;&#10;tag-literal = char - LF - TAB - &quot;)&quot; - &quot;\&quot; ;&#10;tag-escape  = &quot;\)&quot; | &quot;\\&quot; | &quot;\/&quot; | &quot;\b&quot; | &quot;\f&quot;&#10;            | &quot;\n&quot; | &quot;\r&quot; | &quot;\t&quot;&#10;            | unicode-escape ;&#10;&#10;suffix      = { tag-space tag } ;            /* innermost first */&#10;prefix      = tag { tag-space tag } ;        /* outermost first */&#10;symbol      = tag ;&#10;tag-line    = tag { tag-space tag } ;&#10;              /* with a block below at the expected indent: prefix, outermost&#10;                 first; otherwise: symbol suffix, the first tag the symbol,&#10;                 the rest innermost first */&#10;tag-space   = SP ;                           /* YAY; MEH: { SP } */</code></pre>
<p>Inside the parentheses a tag reads as a double-quoted string does, with <code>(</code> and <code>)</code> for its quotes and <code>\)</code> in the place of <code>\&quot;</code>. <code>()</code> is the empty tag, and spaces are literal anywhere, at the edges included. A tab, a line break and an unknown escape are refused; <code>\(</code> and <code>\&quot;</code> are unknown escapes, since <code>(</code> and <code>&quot;</code> need none. <code>unicode-escape</code> refuses surrogates and code points above U+10FFFF as it does in a string.</p>
<p><strong>Inline.</strong> Every inline value takes a suffix, inside inline arrays and objects too:</p>
<pre><code>count: 10 (s)&#10;color: &lt;ff8800ff&gt; (rgba)&#10;sku: &#x27;X-1&#x27; (com.example/sku)&#10;odd: 3 (a\)b)&#10;pair: [1 (x), &#x27;y&#x27; (z)]</code></pre>
<p>After a suffix, the next character is the end of the line, <code>,</code>, <code>]</code>, <code>}</code>, or the two spaces of an inline comment, so <code>1 (t)s</code> and <code>3 (a)b)</code> are refused.</p>
<p><strong>Before a block.</strong> <code>key: (tag)</code>, <code>- (tag)</code> and, at the root, <code>(tag)</code> alone on the first content line introduce a tagged block: an object, an array, a concatenated string of two or more quoted lines, a block string or block bytes. A comment may follow the tags.</p>
<pre><code>color: (rgb)&#10;  - 255&#10;  - 136&#10;  - 0&#10;doc: (markdown) `&#10;  Some *text*.&#10;- (outer) (inner)&#10;  name: &#x27;x&#x27;</code></pre>
<p>An inline value never takes a prefix (<code>a: (rgb) [255, 136, 0]</code> is refused), and a prefix over a single quoted line is refused, as <code>key:</code> over one quoted line is. A <code>tag-line</code> with a block below at the expected indent is a prefix, outermost first. Otherwise its first tag is a symbol and any remaining tags are its suffix, innermost first. A symbol is an inline value, so a prefix over a symbol is refused: write <code>a: (s) (t)</code>, not <code>a: (t)</code> over an indented <code>(s)</code>.</p>
<p><strong>Several tags.</strong> The tag nearest the payload is innermost, both ways: <code>&#x27;x&#x27; (a) (b)</code> is <code>b</code> around <code>a</code> around <code>&#x27;x&#x27;</code>, and <code>- (outer) (inner)</code> is <code>outer</code> around <code>inner</code> around the block.</p>
<p>With no block below, the first tag on a tag line is instead a symbol and the rest are its suffix: <code>(a) (b) (c)</code> is <code>c</code> around <code>b</code> around the symbol <code>a</code>.</p>
<p><strong>Spacing.</strong> In YAY there is exactly one space between a value and its tag and between two tags. MEH accepts any run of spaces, or none, in those places: <code>&#x27;X-1&#x27;(sku)</code>, <code>1(a)(b)</code>, <code>1   (t)</code>.</p>
<p><strong>Normal form.</strong> The writer puts one space before each tag, writes a tag&#x27;s characters as they are but <code>)</code> as <code>\)</code>, <code>\</code> as <code>\\</code> and the control characters as the double-quoted writer escapes them, and uses the block form exactly when it would write the payload as a block in that position.</p>
<p>YAY gives no tag a meaning. Tag names in these examples are examples.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
