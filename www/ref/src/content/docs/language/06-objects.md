---
title: "Objects"
description: "YAY 3.0.0: objects, one example per form."
sidebar: {"label": "6. Objects"}
---

An object maps string keys to values, inline between braces or as a block of `key: value` lines.

## Inline object

<p>Properties separated by a comma and one space.</p><div class="case yay" id="yay-object-inline-integers"><div class="name">object-inline-integers</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-inline-integers.yay" data-case="test/yay/object-inline-integers.yay">test/yay/object-inline-integers.yay</a></div><pre><code>{answer: 42, error: 404}&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/object-inline-integers.js" data-case="test/js/object-inline-integers.js">test/js/object-inline-integers.js</a></div><pre><code>({ &quot;answer&quot;: 42n, &quot;error&quot;: 404n })&#10;</code></pre></div></div></div>

## Empty object

<p><code>{}</code> is the empty object.</p><div class="case yay" id="yay-object-inline-empty"><div class="name">object-inline-empty</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-inline-empty.yay" data-case="test/yay/object-inline-empty.yay">test/yay/object-inline-empty.yay</a></div><pre><code>empty: {}&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/object-inline-empty.js" data-case="test/js/object-inline-empty.js">test/js/object-inline-empty.js</a></div><pre><code>({ &quot;empty&quot;: {} })&#10;</code></pre></div></div></div>

## Block object

<p>One property to a line.</p><div class="case yay" id="yay-object-multiline"><div class="name">object-multiline</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>answer: 42&#10;error: 404&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/object-multiline.js" data-case="test/js/object-multiline.js">test/js/object-multiline.js</a></div><pre><code>({ &quot;answer&quot;: 42n, &quot;error&quot;: 404n })&#10;</code></pre></div></div></div>

## Nested block objects

<p>A property whose value is a block object.</p><div class="case yay" id="yay-object-multiline-nested"><div class="name">object-multiline-nested</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline-nested.yay" data-case="test/yay/object-multiline-nested.yay">test/yay/object-multiline-nested.yay</a></div><pre><code>parrot:&#10;  status: &quot;pining for the fjords&quot;&#10;  plumage: &quot;beautiful&quot;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/object-multiline-nested.js" data-case="test/js/object-multiline-nested.js">test/js/object-multiline-nested.js</a></div><pre><code>({&#10;  &quot;parrot&quot;: { &quot;plumage&quot;: &quot;beautiful&quot;, &quot;status&quot;: &quot;pining for the fjords&quot; },&#10;})&#10;</code></pre></div></div></div>

## Quoted keys

<p>A key that is not a plain name is quoted.</p><div class="case yay" id="yay-object-multiline-doublequote-key"><div class="name">object-multiline-doublequote-key</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline-doublequote-key.yay" data-case="test/yay/object-multiline-doublequote-key.yay">test/yay/object-multiline-doublequote-key.yay</a></div><pre><code>&quot;key name&quot;: 1&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/object-multiline-doublequote-key.js" data-case="test/js/object-multiline-doublequote-key.js">test/js/object-multiline-doublequote-key.js</a></div><pre><code>({ &quot;key name&quot;: 1n })&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Objects in GRAMMAR.md</summary><div class="grammar"><h4>Objects</h4><h4>Inline Objects</h4><pre><code>inline-object    = &quot;{&quot; [ inline-entries ] &quot;}&quot; ;&#10;&#10;inline-entries   = inline-entry { &quot;,&quot; SP inline-entry } ;&#10;&#10;inline-entry     = inline-key &quot;:&quot; SP inline-value ;</code></pre>
<p>Spacing rules:</p>
<ul><li>No space after <code>{</code></li><li>No space before <code>}</code></li><li>Exactly one space after each <code>,</code></li><li>No space before <code>,</code></li><li>Exactly one space after <code>:</code></li><li>Must be closed on the same line</li></ul><h4>Block Objects</h4><p>Block objects are sequences of properties at the same indent level.</p>
<p><strong>As the root document:</strong></p>
<pre><code>root-object⟨0⟩ = root-property⟨0⟩ { root-property⟨0⟩ } ;&#10;&#10;root-property⟨0⟩ = key &quot;:&quot; property-value⟨0⟩ LF ;</code></pre>
<p><strong>As nested content (inside a property or array item):</strong></p>
<pre><code>nested-object⟨n⟩ = nested-property⟨n⟩ { nested-property⟨n⟩ } ;&#10;&#10;nested-property⟨n⟩ = INDENT(n) key &quot;:&quot; property-value⟨n⟩ LF ;</code></pre>
<p><strong>Property values:</strong></p>
<pre><code>property-value⟨n⟩ = SP inline-value [ inline-comment ]&#10;                   | SP block-string-prop⟨n⟩&#10;                   | SP block-bytes-prop⟨n⟩&#10;                   | SP &quot;{}&quot; [ inline-comment ]&#10;                   | [ inline-comment ] LF nested-content⟨n⟩&#10;                   | SP prefix SP block-string-prop⟨n⟩&#10;                   | SP prefix SP block-bytes-prop⟨n⟩&#10;                   | SP prefix [ inline-comment ] LF nested-content⟨n⟩ ;</code></pre>
<p>When the value is absent after the colon, the property&#x27;s value is determined by nested content at deeper indent on subsequent lines:</p>
<pre><code>nested-content⟨n⟩ = block-array⟨m⟩            /* where m &gt; n */&#10;                   | nested-object⟨m⟩          /* where m &gt; n */&#10;                   | block-string-open⟨m⟩      /* where m &gt; n */&#10;                   | concatenated-string⟨n⟩ ;</code></pre>
<p>A property with no value (<code>key:</code> at end of document or followed by a property at the same or lesser indent) is invalid.</p><h4>Keys</h4><pre><code>key        = bare-key | double-quoted | single-quoted ;&#10;&#10;bare-key   = key-char { key-char } ;&#10;&#10;key-char   = &quot;a&quot;..&quot;z&quot; | &quot;A&quot;..&quot;Z&quot; | &quot;0&quot;..&quot;9&quot; | &quot;_&quot; | &quot;-&quot; ;&#10;&#10;inline-key = bare-key | double-quoted | single-quoted ;</code></pre>
<p>Bare keys support letters, digits, underscores, and hyphens. Keys containing spaces or other characters must be quoted. No space is permitted before the colon in a property.</p>
<p>An object holds each key once. A key is its text, however it is written, so <code>a</code>, <code>&quot;a&quot;</code> and <code>&#x27;a&#x27;</code> are one key. A second property or entry with a key its object already has is refused, <code>Duplicate key &quot;a&quot; (first at 1:1)</code>, at the second key, in YAY and in MEH alike: neither chooses which value to keep. The same key may appear in different objects, a nested object&#x27;s key included (<code>a:</code> over <code>  a: 1</code>).</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
