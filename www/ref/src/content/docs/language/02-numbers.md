---
title: "Numbers"
description: "YAY 3.0.0: numbers, one example per form."
sidebar: {"label": "2. Numbers"}
---

Integers and floats are distinct types. An integer has no decimal point and arbitrary precision; a float has a decimal point or an exponent and is an IEEE 754 binary64.

## Integer

<p>Digits with no decimal point are an integer.</p><div class="case yay" id="yay-integer-big-basic"><div class="name">integer-big-basic</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/integer-big-basic.yay" data-case="test/yay/integer-big-basic.yay">test/yay/integer-big-basic.yay</a></div><pre><code>42&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/integer-big-basic.js" data-case="test/js/integer-big-basic.js">test/js/integer-big-basic.js</a></div><pre><code>42n&#10;</code></pre></div></div></div>

## Negative integer

<p>A minus sign comes right before the digits.</p><div class="case yay" id="yay-integer-big-negative"><div class="name">integer-big-negative</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/integer-big-negative.yay" data-case="test/yay/integer-big-negative.yay">test/yay/integer-big-negative.yay</a></div><pre><code>-42&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/integer-big-negative.js" data-case="test/js/integer-big-negative.js">test/js/integer-big-negative.js</a></div><pre><code>-42n&#10;</code></pre></div></div></div>

## Float

<p>A decimal point makes a float.</p><div class="case yay" id="yay-number-float"><div class="name">number-float</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float.yay" data-case="test/yay/number-float.yay">test/yay/number-float.yay</a></div><pre><code>6.283185307179586&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float.js" data-case="test/js/number-float.js">test/js/number-float.js</a></div><pre><code>6.283185307179586&#10;</code></pre></div></div></div>

## Exponent

<p>An exponent also makes a float.</p><div class="case yay" id="yay-number-float-exponent"><div class="name">number-float-exponent</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-exponent.yay" data-case="test/yay/number-float-exponent.yay">test/yay/number-float-exponent.yay</a></div><pre><code>scientific: 1.5e10&#10;negative-exp: 3.14e-5&#10;positive-exp: 2.71e+8&#10;no-decimal: 6e23&#10;leading-dot: .5e2&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-exponent.js" data-case="test/js/number-float-exponent.js">test/js/number-float-exponent.js</a></div><pre><code>({&#10;  &quot;leading-dot&quot;: 50,&#10;  &quot;negative-exp&quot;: 0.0000314,&#10;  &quot;no-decimal&quot;: 600000000000000000000000,&#10;  &quot;positive-exp&quot;: 271000000,&#10;  &quot;scientific&quot;: 15000000000,&#10;})&#10;</code></pre></div></div></div>

## Leading decimal point

<p>A float may start at its decimal point.</p><div class="case yay" id="yay-number-float-leading-dot"><div class="name">number-float-leading-dot</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-leading-dot.yay" data-case="test/yay/number-float-leading-dot.yay">test/yay/number-float-leading-dot.yay</a></div><pre><code>.5&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-leading-dot.js" data-case="test/js/number-float-leading-dot.js">test/js/number-float-leading-dot.js</a></div><pre><code>0.5&#10;</code></pre></div></div></div>

## Trailing decimal point

<p>A float may end at its decimal point.</p><div class="case yay" id="yay-number-float-trailing-dot"><div class="name">number-float-trailing-dot</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-trailing-dot.yay" data-case="test/yay/number-float-trailing-dot.yay">test/yay/number-float-trailing-dot.yay</a></div><pre><code>1.&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-trailing-dot.js" data-case="test/js/number-float-trailing-dot.js">test/js/number-float-trailing-dot.js</a></div><pre><code>1&#10;</code></pre></div></div></div>

## Grouped digits

<p>Single spaces may group the digits of a number.</p><div class="case yay" id="yay-number-float-grouped"><div class="name">number-float-grouped</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-grouped.yay" data-case="test/yay/number-float-grouped.yay">test/yay/number-float-grouped.yay</a></div><pre><code>6.283 185 307 179 586&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-grouped.js" data-case="test/js/number-float-grouped.js">test/js/number-float-grouped.js</a></div><pre><code>6.283185307179586&#10;</code></pre></div></div></div>

## Infinity

<p><code>infinity</code> is the positive infinite float.</p><div class="case yay" id="yay-number-float-infinity"><div class="name">number-float-infinity</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-infinity.yay" data-case="test/yay/number-float-infinity.yay">test/yay/number-float-infinity.yay</a></div><pre><code>infinity&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-infinity.js" data-case="test/js/number-float-infinity.js">test/js/number-float-infinity.js</a></div><pre><code>Infinity&#10;</code></pre></div></div></div>

## Negative infinity

<p><code>-infinity</code> is the negative one.</p><div class="case yay" id="yay-number-float-negative-infinity"><div class="name">number-float-negative-infinity</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-negative-infinity.yay" data-case="test/yay/number-float-negative-infinity.yay">test/yay/number-float-negative-infinity.yay</a></div><pre><code>-infinity&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-negative-infinity.js" data-case="test/js/number-float-negative-infinity.js">test/js/number-float-negative-infinity.js</a></div><pre><code>-Infinity&#10;</code></pre></div></div></div>

## Not a number

<p><code>nan</code> is the float that is not a number.</p><div class="case yay" id="yay-number-float-nan"><div class="name">number-float-nan</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-nan.yay" data-case="test/yay/number-float-nan.yay">test/yay/number-float-nan.yay</a></div><pre><code>nan&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-nan.js" data-case="test/js/number-float-nan.js">test/js/number-float-nan.js</a></div><pre><code>NaN&#10;</code></pre></div></div></div>

## Negative zero

<p><code>-0.0</code> is distinct from <code>0.0</code>.</p><div class="case yay" id="yay-number-float-negative-zero"><div class="name">number-float-negative-zero</div><div class="pair"><div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/number-float-negative-zero.yay" data-case="test/yay/number-float-negative-zero.yay">test/yay/number-float-negative-zero.yay</a></div><pre><code>-0.0&#10;</code></pre></div><div><div class="label">JavaScript value: <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/js/number-float-negative-zero.js" data-case="test/js/number-float-negative-zero.js">test/js/number-float-negative-zero.js</a></div><pre><code>-0&#10;</code></pre></div></div></div>

## The grammar

<details><summary>Numbers in GRAMMAR.md</summary><div class="grammar"><h4>Integers</h4><p>Integers are arbitrary-precision.</p>
<pre><code>integer = [ &quot;-&quot; ] digit { digit | SP-between-digits } ;&#10;&#10;digit   = &quot;0&quot;..&quot;9&quot; ;&#10;&#10;SP-between-digits = /* a SP that is both preceded and followed by a digit */ ;</code></pre>
<p>The minus must be immediately followed by a digit (no intervening space). Digit-grouping spaces are valid only between two digits.</p><h4>Floats</h4><p>Floats are IEEE 754 binary64. A decimal point or exponent distinguishes a float from an integer.</p>
<pre><code>float         = decimal-float | special-float ;&#10;&#10;decimal-float = [ &quot;-&quot; ] mantissa [ exponent ] ;&#10;&#10;mantissa      = int-digits &quot;.&quot; [ frac-digits ]&#10;              | [ int-digits ] &quot;.&quot; frac-digits&#10;              | int-digits /* when followed by exponent */ ;&#10;&#10;exponent      = &quot;e&quot; [ &quot;+&quot; | &quot;-&quot; ] int-digits ;&#10;&#10;int-digits    = digit { digit | SP-between-digits } ;&#10;&#10;frac-digits   = digit { digit | SP-between-digits } ;&#10;&#10;special-float = &quot;nan&quot; | &quot;infinity&quot; | &quot;-infinity&quot; ;</code></pre>
<p>The exponent marker must be lowercase <code>e</code>. Uppercase <code>E</code> is rejected. <code>-infinity</code> is a single keyword.</p>
<p><code>&quot;.&quot;</code> alone and <code>&quot;-.&quot;</code> alone are not valid floats.</p></div></details>

Every case for these rules is in [All cases](/yay/3.0.0/ref/cases/), and the invalid ones are in [Errors](/yay/3.0.0/ref/errors/).

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
