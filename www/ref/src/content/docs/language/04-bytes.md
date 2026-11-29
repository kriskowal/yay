---
title: "Byte arrays"
description: "YAY 3.0.0: byte arrays, one example per form."
sidebar: {"label": "4. Byte arrays"}
---

Bytes are hexadecimal digits, two to a byte.

## Inline bytes

<p>Between angle brackets, on one line.</p><div class="case yay" id="yay-bytearray-inline-even"><div class="name">bytearray-inline-even</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-inline-even.yay" data-case="test/yay/bytearray-inline-even.yay">test/yay/bytearray-inline-even.yay</a></div><pre><code>&lt;b0b5c0ffeefacade&gt;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/bytearray-inline-even.js" data-case="test/js/bytearray-inline-even.js">test/js/bytearray-inline-even.js</a></div><pre><code>Uint8Array.from([0xb0, 0xb5, 0xc0, 0xff, 0xee, 0xfa, 0xca, 0xde])&#10;</code></pre></div></div></div>

## Empty bytes

<p><code>&lt;&gt;</code> holds no bytes.</p><div class="case yay" id="yay-bytearray-inline-empty"><div class="name">bytearray-inline-empty</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-inline-empty.yay" data-case="test/yay/bytearray-inline-empty.yay">test/yay/bytearray-inline-empty.yay</a></div><pre><code>&lt;&gt;&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/bytearray-inline-empty.js" data-case="test/js/bytearray-inline-empty.js">test/js/bytearray-inline-empty.js</a></div><pre><code>new Uint8Array(0)&#10;</code></pre></div></div></div>

## Block bytes

<p><code>&gt;</code> starts bytes that go on over indented lines.</p><div class="case yay" id="yay-bytearray-block-basic"><div class="name">bytearray-block-basic</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-block-basic.yay" data-case="test/yay/bytearray-block-basic.yay">test/yay/bytearray-block-basic.yay</a></div><pre><code>&gt; b0b5&#10;  c0ff&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/bytearray-block-basic.js" data-case="test/js/bytearray-block-basic.js">test/js/bytearray-block-basic.js</a></div><pre><code>Uint8Array.from([0xb0, 0xb5, 0xc0, 0xff])&#10;</code></pre></div></div></div>

## Block bytes under a key

<p>Under a key, the same block.</p><div class="case yay" id="yay-bytearray-block-property"><div class="name">bytearray-block-property</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/bytearray-block-property.yay" data-case="test/yay/bytearray-block-property.yay">test/yay/bytearray-block-property.yay</a></div><pre><code>data: &gt;&#10;  b0b5 c0ff&#10;  eefa cade&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/bytearray-block-property.js" data-case="test/js/bytearray-block-property.js">test/js/bytearray-block-property.js</a></div><pre><code>({&#10;  &quot;data&quot;: Uint8Array.from([0xb0, 0xb5, 0xc0, 0xff, 0xee, 0xfa, 0xca, 0xde]),&#10;})&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Byte arrays in GRAMMAR.md</summary><div class="grammar"><h4>Byte Arrays</h4><h4>Inline Byte Arrays</h4><pre><code>inline-bytes = &quot;&lt;&quot; [ hex-body ] &quot;&gt;&quot; ;&#10;&#10;hex-body     = hex-pair { [ SP ] hex-pair } ;&#10;&#10;hex-pair     = hex-lc hex-lc ;&#10;&#10;hex-lc       = &quot;0&quot;..&quot;9&quot; | &quot;a&quot;..&quot;f&quot; ;</code></pre>
<ul><li><code>&lt;&gt;</code> is an empty byte array.</li><li>Uppercase hex digits are forbidden.</li><li>An odd number of hex digits is forbidden.</li><li>No space after <code>&lt;</code> or before <code>&gt;</code>.</li><li>Must be closed on the same line.</li></ul><h4>Block Byte Arrays</h4><p>Block byte arrays use the <code>&gt;</code> introducer.</p>
<p><strong>At root level or as an array item:</strong></p>
<pre><code>block-bytes-open⟨n⟩ = &quot;&gt;&quot; SP ( hex-line | comment ) LF&#10;                       { block-hex-line⟨n⟩ } ;</code></pre>
<p>Hex or a comment must appear on the same line as <code>&gt;</code>. A bare <code>&gt;</code> alone at root level is invalid.</p>
<p><strong>As a property value:</strong></p>
<pre><code>block-bytes-prop⟨n⟩ = &quot;&gt;&quot; [ SP comment ] LF&#10;                       block-hex-line⟨n⟩&#10;                       { block-hex-line⟨n⟩ } ;</code></pre>
<p>In property context, <code>&gt;</code> must be followed only by an optional comment and a newline. Hex content starts on the following indented lines.</p>
<p><strong>Hex lines:</strong></p>
<pre><code>block-hex-line⟨n⟩ = INDENT(m) ( hex-line [ inline-comment ]&#10;                               | comment ) LF       /* where m &gt; n */ ;&#10;&#10;hex-line       = hex-body ;&#10;&#10;inline-comment = SP SP comment ;&#10;&#10;comment        = &quot;#&quot; { char - LF } ;</code></pre>
<p>Spaces within hex content are for readability and are ignored.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
