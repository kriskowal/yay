---
title: "Tagged values"
description: "YAY 3.0.0: tagged values, one example per form."
sidebar: {"label": "7. Tagged values"}
---

A tag pairs any string with one payload, which is any value. The tag is written in parentheses, `(name)`: after an inline value, with one space, or where a block is introduced.

## Inline tag

<p>After an inline value, one space, then the tag.</p><div class="case yay" id="yay-tagged-inline-root"><div class="name">tagged-inline-root</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/tagged-inline-root.yay" data-case="test/yay/tagged-inline-root.yay">test/yay/tagged-inline-root.yay</a></div><pre><code>&#x27;ffffff&#x27; (com.example/rgb-string)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/tagged-inline-root.js" data-case="test/js/tagged-inline-root.js">test/js/tagged-inline-root.js</a></div><pre><code>tagged(&quot;com.example/rgb-string&quot;, &quot;ffffff&quot;)&#10;</code></pre></div></div></div>

## Block tag

<p>Alone on the first line, over the block it tags.</p><div class="case yay" id="yay-tagged-block-root-object"><div class="name">tagged-block-root-object</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/tagged-block-root-object.yay" data-case="test/yay/tagged-block-root-object.yay">test/yay/tagged-block-root-object.yay</a></div><pre><code>(point)&#10;x: 1&#10;y: 2&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/tagged-block-root-object.js" data-case="test/js/tagged-block-root-object.js">test/js/tagged-block-root-object.js</a></div><pre><code>tagged(&quot;point&quot;, { &quot;x&quot;: 1n, &quot;y&quot;: 2n })&#10;</code></pre></div></div></div>

## Several tags

<p>The tag nearest the payload is innermost.</p><div class="case yay" id="yay-tagged-nested-inline-innermost-first"><div class="name">tagged-nested-inline-innermost-first</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/tagged-nested-inline-innermost-first.yay" data-case="test/yay/tagged-nested-inline-innermost-first.yay">test/yay/tagged-nested-inline-innermost-first.yay</a></div><pre><code>a: &#x27;2026-11-01T15:00:00&#x27; (datetime) (utc)&#10;b: [1, 2] (inner) (outer)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/tagged-nested-inline-innermost-first.js" data-case="test/js/tagged-nested-inline-innermost-first.js">test/js/tagged-nested-inline-innermost-first.js</a></div><pre><code>({&#10;  &quot;a&quot;: tagged(&quot;utc&quot;, tagged(&quot;datetime&quot;, &quot;2026-11-01T15:00:00&quot;)),&#10;  &quot;b&quot;: tagged(&quot;outer&quot;, tagged(&quot;inner&quot;, [1n, 2n])),&#10;})&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Tagged values in GRAMMAR.md</summary><div class="grammar"><h4>Tagged Values</h4><p>A tagged value is a tag, which is a string, and one payload, which is any value. A tag is always written in parentheses: after an inline value, one space and then the tag; before a block, the tag where the block is introduced, with the block below.</p>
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
