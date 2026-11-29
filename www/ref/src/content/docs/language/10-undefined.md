---
title: "Undefined"
description: "YAY 3.0.0: undefined, one example per form."
sidebar: {"label": "10. Undefined"}
---

The keyword `undefined` is absence distinct from `null`. It is a value, so an object member holding it remains present.

## Root

<p>At the root, the keyword is the undefined value.</p><div class="case yay" id="yay-undefined-root"><div class="name">undefined-root</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-root.yay" data-case="test/yay/undefined-root.yay">test/yay/undefined-root.yay</a></div><pre><code>undefined&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-root.js" data-case="test/js/undefined-root.js">test/js/undefined-root.js</a></div><pre><code>undefined&#10;</code></pre></div></div></div>

## Property value

<p>An object member may hold undefined.</p><div class="case yay" id="yay-undefined-property"><div class="name">undefined-property</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-property.yay" data-case="test/yay/undefined-property.yay">test/yay/undefined-property.yay</a></div><pre><code>a: undefined&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-property.js" data-case="test/js/undefined-property.js">test/js/undefined-property.js</a></div><pre><code>({ &quot;a&quot;: undefined })&#10;</code></pre></div></div></div>

## Array item

<p>A block-array item may be undefined.</p><div class="case yay" id="yay-undefined-item"><div class="name">undefined-item</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-item.yay" data-case="test/yay/undefined-item.yay">test/yay/undefined-item.yay</a></div><pre><code>- undefined&#10;- null&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-item.js" data-case="test/js/undefined-item.js">test/js/undefined-item.js</a></div><pre><code>[undefined, null]&#10;</code></pre></div></div></div>

## Inline

<p>Undefined may appear in inline containers.</p><div class="case yay" id="yay-undefined-inline"><div class="name">undefined-inline</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-inline.yay" data-case="test/yay/undefined-inline.yay">test/yay/undefined-inline.yay</a></div><pre><code>[undefined, {a: undefined}]&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-inline.js" data-case="test/js/undefined-inline.js">test/js/undefined-inline.js</a></div><pre><code>[undefined, { &quot;a&quot;: undefined }]&#10;</code></pre></div></div></div>

## Tagged

<p>Undefined may carry a tag like any value.</p><div class="case yay" id="yay-undefined-tagged"><div class="name">undefined-tagged</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-tagged.yay" data-case="test/yay/undefined-tagged.yay">test/yay/undefined-tagged.yay</a></div><pre><code>undefined (t)&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-tagged.js" data-case="test/js/undefined-tagged.js">test/js/undefined-tagged.js</a></div><pre><code>tagged(&quot;t&quot;, undefined)&#10;</code></pre></div></div></div>

## String key

<p>Before a colon, <code>undefined</code> remains a string key.</p><div class="case yay" id="yay-undefined-as-key"><div class="name">undefined-as-key</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/undefined-as-key.yay" data-case="test/yay/undefined-as-key.yay">test/yay/undefined-as-key.yay</a></div><pre><code>undefined: 1&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/undefined-as-key.js" data-case="test/js/undefined-as-key.js">test/js/undefined-as-key.js</a></div><pre><code>({ &quot;undefined&quot;: 1n })&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Undefined in GRAMMAR.md</summary><div class="grammar"><h4>Undefined</h4><p>The keyword <code>undefined</code> denotes absence, distinct from null.</p>
<pre><code>undefined = &quot;undefined&quot; ;</code></pre>
<p>Wherever <code>null</code> may stand as a value, <code>undefined</code> may stand too: at the root, as a property value, as an array item, inside an inline container and as a tagged value&#x27;s payload. As a key, <code>undefined: 1</code> has the string key <code>&quot;undefined&quot;</code>, just as <code>null: 1</code> has the string key <code>&quot;null&quot;</code>.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
