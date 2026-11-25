---
title: "Arrays"
description: "YAY 3.0.0: arrays, one example per form."
sidebar: {"label": "5. Arrays"}
---

An array is inline, between square brackets, or a block of items, each introduced by `- `.

## Inline array

<p>Items separated by a comma and one space.</p><div class="case yay" id="yay-array-inline-integers"><div class="name">array-inline-integers</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/array-inline-integers.yay" data-case="test/yay/array-inline-integers.yay">test/yay/array-inline-integers.yay</a></div><pre><code>[42, 404, 418]&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/array-inline-integers.js" data-case="test/js/array-inline-integers.js">test/js/array-inline-integers.js</a></div><pre><code>[42n, 404n, 418n]&#10;</code></pre></div></div></div>

## Empty array

<p><code>[]</code> is the empty array.</p><div class="case yay" id="yay-nesting-L1-empty-arr"><div class="name">nesting-L1-empty-arr</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/nesting-L1-empty-arr.yay" data-case="test/yay/nesting-L1-empty-arr.yay">test/yay/nesting-L1-empty-arr.yay</a></div><pre><code>[]&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/nesting-L1-empty-arr.js" data-case="test/js/nesting-L1-empty-arr.js">test/js/nesting-L1-empty-arr.js</a></div><pre><code>[]&#10;</code></pre></div></div></div>

## Block array

<p>One item to a line.</p><div class="case yay" id="yay-array-multiline"><div class="name">array-multiline</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/array-multiline.yay" data-case="test/yay/array-multiline.yay">test/yay/array-multiline.yay</a></div><pre><code>- 5&#10;- 3&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/array-multiline.js" data-case="test/js/array-multiline.js">test/js/array-multiline.js</a></div><pre><code>[5n, 3n]&#10;</code></pre></div></div></div>

## Nested block arrays

<p>An item that is itself a block array.</p><div class="case yay" id="yay-array-multiline-nested"><div class="name">array-multiline-nested</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/array-multiline-nested.yay" data-case="test/yay/array-multiline-nested.yay">test/yay/array-multiline-nested.yay</a></div><pre><code>- - &quot;a&quot;&#10;  - &quot;b&quot;&#10;- - 1&#10;  - 2&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/array-multiline-nested.js" data-case="test/js/array-multiline-nested.js">test/js/array-multiline-nested.js</a></div><pre><code>[[&quot;a&quot;, &quot;b&quot;], [1n, 2n]]&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Arrays in GRAMMAR.md</summary><div class="grammar"><h4>Arrays</h4><h4>Inline Arrays</h4><pre><code>inline-array = &quot;[&quot; [ inline-items ] &quot;]&quot; ;&#10;&#10;inline-items = inline-value { &quot;,&quot; SP inline-value } ;</code></pre>
<p>Spacing rules:</p>
<ul><li>No space after <code>[</code></li><li>No space before <code>]</code></li><li>Exactly one space after each <code>,</code></li><li>No space before <code>,</code></li><li>Must be closed on the same line</li></ul><h4>Block Arrays</h4><p>Block arrays are sequences of list items at the same indent level.</p>
<pre><code>block-array⟨n⟩ = block-array-item⟨n⟩ { block-array-item⟨n⟩ } ;&#10;&#10;block-array-item⟨n⟩ = INDENT(n) &quot;- &quot; item-value⟨n⟩ LF ;</code></pre>
<p>Each item begins with <code>&quot;- &quot;</code> (dash + space), which is the two-character list-item leader.</p>
<p><strong>Item values:</strong></p>
<pre><code>item-value⟨n⟩ = inline-value&#10;              | block-string-open⟨n+2⟩&#10;              | block-bytes-open⟨n+2⟩&#10;              | nested-bullet⟨n+2⟩&#10;              | key-value-then-object⟨n+2⟩&#10;              | prefix SP block-string-open⟨n+2⟩&#10;              | prefix SP block-bytes-open⟨n+2⟩&#10;              | prefix [ inline-comment ] LF item-content⟨n⟩&#10;              | /* empty: nested content on subsequent lines at indent &gt; n */ ;&#10;&#10;item-content⟨n⟩ = /* nested content on subsequent lines at indent &gt; n,&#10;                     as an empty item takes */ ;</code></pre>
<p>When the value is empty after <code>&quot;- &quot;</code>, the item&#x27;s value comes from subsequent lines at deeper indent: a nested block array, block object, block string, or block bytes.</p>
<p><strong>Nested bullets</strong> may appear inline:</p>
<pre><code>nested-bullet⟨n⟩ = &quot;- &quot; item-value⟨n+2⟩ ;</code></pre>
<p>This allows <code>- - - &quot;value&quot;</code> for arbitrarily nested single-element arrays.</p>
<p><strong>Key-value on a list item line</strong> creates an object:</p>
<pre><code>key-value-then-object⟨n⟩ = key &quot;:&quot; SP value⟨n⟩ ;</code></pre>
<p>Additional properties at deeper indent are merged into the same object.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
