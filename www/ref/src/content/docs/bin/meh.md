---
title: "Reformatting MEH to YAY"
description: "Turning loose MEH into canonical YAY with yay."
sidebar: {"label": "Reformatting MEH to YAY"}
---

MEH, for "Meh, close enough to YAY", is the lenient reading of YAY. It accepts what strict YAY refuses, such as extra spaces inside brackets and after commas, trailing spaces, uppercase hexadecimal digits and exponents, and a tag without its space, and `yay` reads it by default. Written back, it is canonical YAY. The corpus pairs each loose spelling, `test/meh/NAME.VARIANT.meh`, with the YAY it becomes, `test/meh/NAME.yay`; [Transcoding](/yay/3.0.0/ref/transcoding/#meh) walks through the normalization rules, and [All cases](/yay/3.0.0/ref/cases/#meh) lists them all.

## A loose file

<div><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>items: [1,  2,  3]&#10;</code></pre><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.yay" data-case="test/meh/space-after-comma.yay">test/meh/space-after-comma.yay</a></div><pre><code>items: [1, 2, 3]&#10;</code></pre></div>

## To stdout

MEH is the default input format, so no `-f` is needed to read the loose file. `--check` is the exception: there the default is strict YAY, and checking MEH takes `-f meh`, as below.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay loose.yay&#10;items: [1, 2, 3]</code></pre><div class="label status">exit status 0</div></div>


## To another file

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay -o canonical.yay loose.yay</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ cat canonical.yay&#10;items: [1, 2, 3]</code></pre><div class="label status">exit status 0</div></div>


## Is it formatted?

Strict YAY refuses the loose file outright. To ask whether a file is already canonical, check it as MEH against YAY output: that names the first line that differs.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay --check loose.yay&#10;<span class="err">loose.yay: Unexpected space after &quot;,&quot; at 1:12 of &lt;loose.yay&gt;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay --check -f meh -t yay loose.yay&#10;<span class="err">loose.yay: not formatted at line 1: expected &quot;items: [1, 2, 3]&quot;, found &quot;items: [1,  2,  3]&quot;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><pre><code>$ yay --check -f meh -t yay canonical.yay&#10;canonical.yay: ok</code></pre><div class="label status">exit status 0</div></div>


## In place

`-w` writes the output beside the input with the output format's extension, so a `.yay` file is rewritten as itself, atomically.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>$ yay -w loose.yay</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ cat loose.yay&#10;items: [1, 2, 3]</code></pre><div class="label status">exit status 0</div></div>


## Across a directory

First list what would change, with stdout discarded so that only the files that differ are named, then rewrite them all. Each `.yay` file directly in the directory is read; subdirectories are not, so `configs/sub/deep.yay` keeps its loose spacing.

<div class="run"><div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a> <a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yay/object-multiline.yay" data-case="test/yay/object-multiline.yay">test/yay/object-multiline.yay</a></div><pre><code>$ yay --check -f meh -t yay configs &gt;/dev/null&#10;<span class="err">configs/items.yay: not formatted at line 1: expected &quot;items: [1, 2, 3]&quot;, found &quot;items: [1,  2,  3]&quot;&#10;</span></code></pre><div class="label status">exit status 1</div></div>

<div class="run"><pre><code>$ yay -w configs</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ yay --check -f meh -t yay configs &gt;/dev/null &amp;&amp; echo formatted&#10;formatted</code></pre><div class="label status">exit status 0</div></div>

<div class="run"><pre><code>$ cat configs/items.yay configs/sub/deep.yay&#10;items: [1, 2, 3]&#10;items: [1,  2,  3]</code></pre><div class="label status">exit status 0</div></div>


## A caution

MEH reads almost anything, and what it cannot read as another value it reads as a string. A broken file is not refused but rewritten: `a: {` becomes `a: "{"`. Check first, and read the diff, or rewrite with `-f yay -w`, which only reformats files that are already strict YAY and leaves any other untouched.

<div class="run"><pre><code>$ printf &#x27;a: {\n&#x27; &gt; typo.yay &amp;&amp; yay typo.yay&#10;a: &quot;{&quot;</code></pre><div class="label status">exit status 0</div></div>

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
