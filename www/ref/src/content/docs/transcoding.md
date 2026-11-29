---
title: "Transcoding"
description: "YAY 3.0.0: reading and writing other formats, case by case."
---

<p>The <code>yay</code> command reads and writes YAY as other formats. YSON and the language targets are on the <a href="/yay/3.0.0/ref/bin/">command-line page</a>; each group below is a corpus directory, case by case.</p>
<ul class="toc"><li><a href="#meh">MEH</a></li><li><a href="#cbor">CBOR, from YAY</a></li><li><a href="#from-cbor">CBOR, to YAY</a></li><li><a href="#json">JSON</a></li><li><a href="#yaml">YAML, from YAY</a></li><li><a href="#from-yaml">YAML, to YAY</a></li><li><a href="#toml">TOML, from YAY</a></li><li><a href="#from-toml">TOML, to YAY</a></li><li><a href="#to-md">Markdown, from YAY</a></li><li><a href="#from-md">Markdown, to YAY</a></li><li><a href="#md">Markdown, loose spellings</a></li><li><a href="#nmd">Markdown that is not Mehdown</a></li></ul>
<h2 id="meh">MEH</h2><p>MEH, short for &ldquo;Meh, close enough to YAY&rdquo;, is the lenient reading the command-line tool uses by default. Each <code>name.variant.meh</code> file is a loose spelling, and <code>name.yay</code> is the formatted YAY it becomes; <code>.error</code> files are what even MEH refuses.</p><p class="dim">67 cases in <code>test/meh/</code>.</p>
<div class="case yay" id="meh-blank-lines"><div class="name">blank-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/blank-lines.multiple.meh" data-case="test/meh/blank-lines.multiple.meh">test/meh/blank-lines.multiple.meh</a></div><pre><code>section1:&#10;  a: 1&#10;&#10;&#10;&#10;section2:&#10;  b: 2&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/blank-lines.yay" data-case="test/meh/blank-lines.yay">test/meh/blank-lines.yay</a></div><pre><code>section1:&#10;  a: 1&#10;&#10;section2:&#10;  b: 2&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-bytes"><div class="name">block-bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-bytes.basic.meh" data-case="test/meh/block-bytes.basic.meh">test/meh/block-bytes.basic.meh</a></div><pre><code>data: &gt;&#10;  f33df4ce&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-bytes.basic.yay" data-case="test/meh/block-bytes.basic.yay">test/meh/block-bytes.basic.yay</a></div><pre><code>data: &gt;&#10;  f3 3d f4 ce&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-bytes.yay" data-case="test/meh/block-bytes.yay">test/meh/block-bytes.yay</a></div><pre><code>data: &gt;&#10;  f3 3d f4 ce&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-bytes-leader-next-line"><div class="name">block-bytes-leader-next-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-bytes-leader-next-line.leader-next-line.meh" data-case="test/meh/block-bytes-leader-next-line.leader-next-line.meh">test/meh/block-bytes-leader-next-line.leader-next-line.meh</a></div><pre><code>i:&#10;  &gt;&#10;    cafe&#10;    babe&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-bytes-leader-next-line.yay" data-case="test/meh/block-bytes-leader-next-line.yay">test/meh/block-bytes-leader-next-line.yay</a></div><pre><code>i: &gt;&#10;  ca fe&#10;  ba be&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-preserve"><div class="name">block-preserve</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-preserve.block.meh" data-case="test/meh/block-preserve.block.meh">test/meh/block-preserve.block.meh</a></div><pre><code>items:&#10;- 1&#10;- 2&#10;- 3&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-preserve.yay" data-case="test/meh/block-preserve.yay">test/meh/block-preserve.yay</a></div><pre><code>items:&#10;- 1&#10;- 2&#10;- 3&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-string"><div class="name">block-string</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string.basic.meh" data-case="test/meh/block-string.basic.meh">test/meh/block-string.basic.meh</a></div><pre><code>message: `&#10;  Hello&#10;  World&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string.basic.yay" data-case="test/meh/block-string.basic.yay">test/meh/block-string.basic.yay</a></div><pre><code>message: `&#10;  Hello&#10;  World&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string.yay" data-case="test/meh/block-string.yay">test/meh/block-string.yay</a></div><pre><code>message: `&#10;  Hello&#10;  World&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-string-blank-run"><div class="name">block-string-blank-run</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-blank-run.loose.meh" data-case="test/meh/block-string-blank-run.loose.meh">test/meh/block-string-blank-run.loose.meh</a></div><pre><code>notes:&#10;    body: `&#10;        - a&#10;&#10;&#10;        * b&#10;&#10;    list:&#10;      - `&#10;            ---&#10;&#10;&#10;            -x&#10;      - body: `&#10;              # Heading&#10;&#10;&#10;              * c&#10;        end: 1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-blank-run.yay" data-case="test/meh/block-string-blank-run.yay">test/meh/block-string-blank-run.yay</a></div><pre><code>notes:&#10;  body: `&#10;    - a&#10;&#10;&#10;    * b&#10;&#10;  list:&#10;    - `&#10;      ---&#10;&#10;&#10;      -x&#10;&#10;    - body: `&#10;        # Heading&#10;&#10;&#10;        * c&#10;&#10;      end: 1&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-string-leader-next-line"><div class="name">block-string-leader-next-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-leader-next-line.leader-next-line.meh" data-case="test/meh/block-string-leader-next-line.leader-next-line.meh">test/meh/block-string-leader-next-line.leader-next-line.meh</a></div><pre><code>i:&#10;  `&#10;    Should&#10;    not&#10;    be.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-leader-next-line.yay" data-case="test/meh/block-string-leader-next-line.yay">test/meh/block-string-leader-next-line.yay</a></div><pre><code>i: `&#10;  Should&#10;  not&#10;  be.&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-string-separator"><div class="name">block-string-separator</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-separator.joined.meh" data-case="test/meh/block-string-separator.joined.meh">test/meh/block-string-separator.joined.meh</a></div><pre><code>title: &quot;separator&quot;&#10;body: `&#10;  First paragraph.&#10;&#10;  Second paragraph.&#10;nested:&#10;  note: `&#10;    deep&#10;  after: 1&#10;dedent:&#10;  inner:&#10;    text: `&#10;      two levels in&#10;list:&#10;- `&#10;    bare&#10;- ` same line&#10;- key: `&#10;    in a list item&#10;  other: 2&#10;- &quot;last&quot;&#10;end: `&#10;  at the end of the file&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-separator.spaced.meh" data-case="test/meh/block-string-separator.spaced.meh">test/meh/block-string-separator.spaced.meh</a></div><pre><code>title: &quot;separator&quot;&#10;body: `&#10;  First paragraph.&#10;&#10;  Second paragraph.&#10;&#10;&#10;&#10;nested:&#10;  note: `&#10;    deep&#10;&#10;&#10;  after: 1&#10;dedent:&#10;  inner:&#10;    text: `&#10;      two levels in&#10;&#10;&#10;list:&#10;- `&#10;    bare&#10;&#10;&#10;- ` same line&#10;&#10;- key: `&#10;    in a list item&#10;&#10;&#10;&#10;  other: 2&#10;- &quot;last&quot;&#10;end: `&#10;  at the end of the file&#10;&#10;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-string-separator.yay" data-case="test/meh/block-string-separator.yay">test/meh/block-string-separator.yay</a></div><pre><code>title: &quot;separator&quot;&#10;body: `&#10;  First paragraph.&#10;&#10;  Second paragraph.&#10;&#10;nested:&#10;  note: `&#10;    deep&#10;&#10;  after: 1&#10;dedent:&#10;  inner:&#10;    text: `&#10;      two levels in&#10;&#10;list:&#10;- `&#10;  bare&#10;&#10;- ` same line&#10;&#10;- key: `&#10;    in a list item&#10;&#10;  other: 2&#10;- &quot;last&quot;&#10;end: `&#10;  at the end of the file&#10;</code></pre>
</div>
<div class="case yay" id="meh-block-to-inline"><div class="name">block-to-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-to-inline.block.meh" data-case="test/meh/block-to-inline.block.meh">test/meh/block-to-inline.block.meh</a></div><pre><code>items:&#10;- 1&#10;- 2&#10;- 3&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/block-to-inline.yay" data-case="test/meh/block-to-inline.yay">test/meh/block-to-inline.yay</a></div><pre><code>items:&#10;- 1&#10;- 2&#10;- 3&#10;</code></pre>
</div>
<div class="case yay" id="meh-bytes-balanced"><div class="name">bytes-balanced</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-balanced.unbalanced.meh" data-case="test/meh/bytes-balanced.unbalanced.meh">test/meh/bytes-balanced.unbalanced.meh</a></div><pre><code>magic: &gt;&#10;  ca fe ba be  # Java class file magic&#10;  de ad be ef&#10;  00 00 00 34  # Version 52.0&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-balanced.yay" data-case="test/meh/bytes-balanced.yay">test/meh/bytes-balanced.yay</a></div><pre><code>magic: &gt;&#10;  ca fe ba be  # Java class file magic&#10;  de ad be ef&#10;  00 00 00 34  # Version 52.0&#10;</code></pre>
</div>
<div class="case yay" id="meh-bytes-comment"><div class="name">bytes-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-comment.inline.meh" data-case="test/meh/bytes-comment.inline.meh">test/meh/bytes-comment.inline.meh</a></div><pre><code>data: &lt;cafebabe deadbeef 00112233 44556677 8899aabb ccddeeff&gt;  # magic bytes&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-comment.yay" data-case="test/meh/bytes-comment.yay">test/meh/bytes-comment.yay</a></div><pre><code>data: &lt;ca fe ba be  de ad be ef  00 11 22 33  44 55 66 77  88 99 aa bb  cc dd ee ff&gt;  # magic bytes&#10;</code></pre>
</div>
<div class="case yay" id="meh-bytes-long"><div class="name">bytes-long</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-long.inline.meh" data-case="test/meh/bytes-long.inline.meh">test/meh/bytes-long.inline.meh</a></div><pre><code>data: &lt;cafebabe deadbeef 00112233 44556677 8899aabb ccddeeff&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-long.nospaces.meh" data-case="test/meh/bytes-long.nospaces.meh">test/meh/bytes-long.nospaces.meh</a></div><pre><code>data: &lt;cafebabedeadbeef00112233445566778899aabbccddeeff&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-long.yay" data-case="test/meh/bytes-long.yay">test/meh/bytes-long.yay</a></div><pre><code>data: &lt;ca fe ba be  de ad be ef  00 11 22 33  44 55 66 77  88 99 aa bb  cc dd ee ff&gt;&#10;</code></pre>
</div>
<div class="case yay" id="meh-bytes-short"><div class="name">bytes-short</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-short.tight.meh" data-case="test/meh/bytes-short.tight.meh">test/meh/bytes-short.tight.meh</a></div><pre><code>data: &lt;cafebabe&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/bytes-short.yay" data-case="test/meh/bytes-short.yay">test/meh/bytes-short.yay</a></div><pre><code>data: &lt;ca fe ba be&gt;&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-alignment"><div class="name">comment-alignment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-alignment.unaligned.meh" data-case="test/meh/comment-alignment.unaligned.meh">test/meh/comment-alignment.unaligned.meh</a></div><pre><code># Header comment&#10;name: &quot;Alice&quot; # inline comment&#10;age: 30 # another comment&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-alignment.wide.meh" data-case="test/meh/comment-alignment.wide.meh">test/meh/comment-alignment.wide.meh</a></div><pre><code># Header comment&#10;name: &quot;Alice&quot;      # inline comment&#10;age: 30                # another comment&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-alignment.yay" data-case="test/meh/comment-alignment.yay">test/meh/comment-alignment.yay</a></div><pre><code># Header comment&#10;name: &quot;Alice&quot;  # inline comment&#10;age: 30        # another comment&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-bullet-join"><div class="name">comment-bullet-join</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-bullet-join.fragmented.meh" data-case="test/meh/comment-bullet-join.fragmented.meh">test/meh/comment-bullet-join.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # - First bullet that&#10;               #   spans lines.&#10;  aa bb cc dd  # - Second bullet.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-bullet-join.yay" data-case="test/meh/comment-bullet-join.yay">test/meh/comment-bullet-join.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # - First bullet that spans lines.&#10;  aa bb cc dd  # - Second bullet.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-bullet-wrap"><div class="name">comment-bullet-wrap</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-bullet-wrap.long.meh" data-case="test/meh/comment-bullet-wrap.long.meh">test/meh/comment-bullet-wrap.long.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # - This is a bullet item that is quite long and should wrap with a hanging indent on continuation.&#10;  aa bb cc dd  # - Short bullet.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-bullet-wrap.yay" data-case="test/meh/comment-bullet-wrap.yay">test/meh/comment-bullet-wrap.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # - This is a bullet item that is quite long and should wrap with&#10;               #   a hanging indent on continuation.&#10;  aa bb cc dd  # - Short bullet.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-honorific-at-boundary"><div class="name">comment-honorific-at-boundary</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-honorific-at-boundary.long.meh" data-case="test/meh/comment-honorific-at-boundary.long.meh">test/meh/comment-honorific-at-boundary.long.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # For additional information about this matter, please contact Mr. Smith directly.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-honorific-at-boundary.yay" data-case="test/meh/comment-honorific-at-boundary.yay">test/meh/comment-honorific-at-boundary.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # For additional information about this matter, please contact&#10;               # Mr. Smith directly.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-initialism-no-break"><div class="name">comment-initialism-no-break</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-initialism-no-break.long.meh" data-case="test/meh/comment-initialism-no-break.long.meh">test/meh/comment-initialism-no-break.long.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # The NASA and ESA programs collaborated on the ISS project successfully.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-initialism-no-break.yay" data-case="test/meh/comment-initialism-no-break.yay">test/meh/comment-initialism-no-break.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # The NASA and ESA programs collaborated on the ISS project&#10;               # successfully.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-join-honorific"><div class="name">comment-join-honorific</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-honorific.fragmented.meh" data-case="test/meh/comment-join-honorific.fragmented.meh">test/meh/comment-join-honorific.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # Please contact Mr. Smith for more details.&#10;  aa bb cc dd  # Done.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-honorific.yay" data-case="test/meh/comment-join-honorific.yay">test/meh/comment-join-honorific.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # Please contact Mr. Smith for more details.&#10;  aa bb cc dd  # Done.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-join-remove-empty"><div class="name">comment-join-remove-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-remove-empty.fragmented.meh" data-case="test/meh/comment-join-remove-empty.fragmented.meh">test/meh/comment-join-remove-empty.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This comment spans&#10;               # multiple lines and the&#10;               # continuation lines have no data.&#10;  aa bb cc dd  # Next item.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-remove-empty.yay" data-case="test/meh/comment-join-remove-empty.yay">test/meh/comment-join-remove-empty.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This comment spans multiple lines and the continuation lines&#10;               # have no data.&#10;  aa bb cc dd  # Next item.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-join-sentences"><div class="name">comment-join-sentences</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-sentences.fragmented.meh" data-case="test/meh/comment-join-sentences.fragmented.meh">test/meh/comment-join-sentences.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This is the first&#10;               # sentence that continues.&#10;  aa bb cc dd  # Second sentence here.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-join-sentences.yay" data-case="test/meh/comment-join-sentences.yay">test/meh/comment-join-sentences.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This is the first sentence that continues.&#10;  aa bb cc dd  # Second sentence here.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-no-join-after-period"><div class="name">comment-no-join-after-period</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-no-join-after-period.fragmented.meh" data-case="test/meh/comment-no-join-after-period.fragmented.meh">test/meh/comment-no-join-after-period.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # First sentence ends here.&#10;               # Second sentence is separate.&#10;  aa bb cc dd  # Third.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-no-join-after-period.yay" data-case="test/meh/comment-no-join-after-period.yay">test/meh/comment-no-join-after-period.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # First sentence ends here.&#10;               # Second sentence is separate.&#10;  aa bb cc dd  # Third.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-no-join-sentence-end"><div class="name">comment-no-join-sentence-end</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-no-join-sentence-end.fragmented.meh" data-case="test/meh/comment-no-join-sentence-end.fragmented.meh">test/meh/comment-no-join-sentence-end.fragmented.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # Contact Smith.&#10;               # he knows the details.&#10;  aa bb cc dd  # Done.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-no-join-sentence-end.yay" data-case="test/meh/comment-no-join-sentence-end.yay">test/meh/comment-no-join-sentence-end.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # Contact Smith.&#10;               # he knows the details.&#10;  aa bb cc dd  # Done.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-prose-capital"><div class="name">comment-prose-capital</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-capital.reflowed.meh" data-case="test/meh/comment-prose-capital.reflowed.meh">test/meh/comment-prose-capital.reflowed.meh</a></div><pre><code>data: &gt;&#10;  aa bb cc dd  # First line of comment. Second line starts with Capital.&#10;  ee ff 00 11  # Third line here.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-capital.yay" data-case="test/meh/comment-prose-capital.yay">test/meh/comment-prose-capital.yay</a></div><pre><code>data: &gt;&#10;  aa bb cc dd  # First line of comment. Second line starts with Capital.&#10;  ee ff 00 11  # Third line here.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-prose-honorific"><div class="name">comment-prose-honorific</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-honorific.split.meh" data-case="test/meh/comment-prose-honorific.split.meh">test/meh/comment-prose-honorific.split.meh</a></div><pre><code>config: &gt;&#10;  # Note that Rickman appeared over the 80th column.&#10;  00 11 22 33  # Please, if possible, expediently contact the honourable Mr. Rickman for details.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-honorific.yay" data-case="test/meh/comment-prose-honorific.yay">test/meh/comment-prose-honorific.yay</a></div><pre><code>config: &gt;&#10;  # Note that Rickman appeared over the 80th column.&#10;  00 11 22 33  # Please, if possible, expediently contact the honourable&#10;               # Mr. Rickman for details.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-prose-sentence"><div class="name">comment-prose-sentence</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-sentence.joined.meh" data-case="test/meh/comment-prose-sentence.joined.meh">test/meh/comment-prose-sentence.joined.meh</a></div><pre><code>data: &gt;&#10;  ca fe ba be  # First sentence ends here. Second sentence starts fresh.&#10;  de ad be ef  # More data follows.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-sentence.yay" data-case="test/meh/comment-prose-sentence.yay">test/meh/comment-prose-sentence.yay</a></div><pre><code>data: &gt;&#10;  ca fe ba be  # First sentence ends here. Second sentence starts fresh.&#10;  de ad be ef  # More data follows.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-prose-wrap"><div class="name">comment-prose-wrap</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-wrap.long.meh" data-case="test/meh/comment-prose-wrap.long.meh">test/meh/comment-prose-wrap.long.meh</a></div><pre><code>data: &gt;&#10;  ca fe ba be  # This is a short comment&#10;  de ad be ef  # Another comment here that is very long and should wrap to the next line properly&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-prose-wrap.yay" data-case="test/meh/comment-prose-wrap.yay">test/meh/comment-prose-wrap.yay</a></div><pre><code>data: &gt;&#10;  ca fe ba be  # This is a short comment&#10;  de ad be ef  # Another comment here that is very long and should wrap to the&#10;               # next line properly&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-rewrap-long"><div class="name">comment-rewrap-long</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-rewrap-long.joined.meh" data-case="test/meh/comment-rewrap-long.joined.meh">test/meh/comment-rewrap-long.joined.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This is a very long comment that was previously on one line and needs to be wrapped to fit within the column limit properly.&#10;  aa bb cc dd  # Short.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-rewrap-long.yay" data-case="test/meh/comment-rewrap-long.yay">test/meh/comment-rewrap-long.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # This is a very long comment that was previously on one line and&#10;               # needs to be wrapped to fit within the column limit properly.&#10;  aa bb cc dd  # Short.&#10;</code></pre>
</div>
<div class="case yay" id="meh-comment-sentence-break"><div class="name">comment-sentence-break</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-sentence-break.long.meh" data-case="test/meh/comment-sentence-break.long.meh">test/meh/comment-sentence-break.long.meh</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # First sentence here. The NASA program achieved great success in space exploration.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/comment-sentence-break.yay" data-case="test/meh/comment-sentence-break.yay">test/meh/comment-sentence-break.yay</a></div><pre><code>config: &gt;&#10;  00 11 22 33  # First sentence here.&#10;               # The NASA program achieved great success in space exploration.&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-inline-object"><div class="name">duplicate-key-inline-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-inline-object.error" data-case="test/meh/duplicate-key-inline-object.error">test/meh/duplicate-key-inline-object.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 1:6) at 1:10&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-inline-object.spaced.meh" data-case="test/meh/duplicate-key-inline-object.spaced.meh">test/meh/duplicate-key-inline-object.spaced.meh</a></div><pre><code>x: { a:1,a:2 }&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-list-item"><div class="name">duplicate-key-list-item</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-list-item.error" data-case="test/meh/duplicate-key-list-item.error">test/meh/duplicate-key-list-item.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 1:3) at 2:3&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-list-item.spaced.meh" data-case="test/meh/duplicate-key-list-item.spaced.meh">test/meh/duplicate-key-list-item.spaced.meh</a></div><pre><code>- a:  1&#10;  a: 2&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-nested"><div class="name">duplicate-key-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-nested.error" data-case="test/meh/duplicate-key-nested.error">test/meh/duplicate-key-nested.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 2:3) at 3:3&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-nested.spaced.meh" data-case="test/meh/duplicate-key-nested.spaced.meh">test/meh/duplicate-key-nested.spaced.meh</a></div><pre><code>x:&#10;  a:  1&#10;  a: 2&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-quoted"><div class="name">duplicate-key-quoted</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-quoted.error" data-case="test/meh/duplicate-key-quoted.error">test/meh/duplicate-key-quoted.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 1:1) at 2:1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-quoted.spaced.meh" data-case="test/meh/duplicate-key-quoted.spaced.meh">test/meh/duplicate-key-quoted.spaced.meh</a></div><pre><code>&quot;a&quot;:  1&#10;&#x27;a&#x27;: 2&#10;a: 3&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-root"><div class="name">duplicate-key-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-root.error" data-case="test/meh/duplicate-key-root.error">test/meh/duplicate-key-root.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 1:1) at 2:1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-root.spaced.meh" data-case="test/meh/duplicate-key-root.spaced.meh">test/meh/duplicate-key-root.spaced.meh</a></div><pre><code>a:   1&#10;a:  2&#10;</code></pre>
</div>
<div class="case nay" id="meh-duplicate-key-three"><div class="name">duplicate-key-three</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-three.error" data-case="test/meh/duplicate-key-three.error">test/meh/duplicate-key-three.error</a></div><pre><code>Duplicate key &quot;a&quot; (first at 1:1) at 3:1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/duplicate-key-three.spaced.meh" data-case="test/meh/duplicate-key-three.spaced.meh">test/meh/duplicate-key-three.spaced.meh</a></div><pre><code>a:  1&#10;b:  2&#10;a:  3&#10;a:  4&#10;</code></pre>
</div>
<div class="case yay" id="meh-inline-keywords"><div class="name">inline-keywords</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-keywords.basic.meh" data-case="test/meh/inline-keywords.basic.meh">test/meh/inline-keywords.basic.meh</a></div><pre><code>[null, true, false]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-keywords.basic.yay" data-case="test/meh/inline-keywords.basic.yay">test/meh/inline-keywords.basic.yay</a></div><pre><code>[null, true, false]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-keywords.yay" data-case="test/meh/inline-keywords.yay">test/meh/inline-keywords.yay</a></div><pre><code>[null, true, false]&#10;</code></pre>
</div>
<div class="case yay" id="meh-inline-to-block"><div class="name">inline-to-block</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-to-block.inline.meh" data-case="test/meh/inline-to-block.inline.meh">test/meh/inline-to-block.inline.meh</a></div><pre><code>items: [&quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot;, &quot;delta&quot;, &quot;epsilon&quot;]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-to-block.yay" data-case="test/meh/inline-to-block.yay">test/meh/inline-to-block.yay</a></div><pre><code>items: [&quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot;, &quot;delta&quot;, &quot;epsilon&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="meh-inline-to-block-long"><div class="name">inline-to-block-long</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-to-block-long.inline.meh" data-case="test/meh/inline-to-block-long.inline.meh">test/meh/inline-to-block-long.inline.meh</a></div><pre><code>items: [&quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot;, &quot;delta&quot;, &quot;epsilon&quot;, &quot;zeta&quot;, &quot;eta&quot;, &quot;theta&quot;, &quot;iota&quot;, &quot;kappa&quot;]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/inline-to-block-long.yay" data-case="test/meh/inline-to-block-long.yay">test/meh/inline-to-block-long.yay</a></div><pre><code>items:&#10;- &quot;alpha&quot;&#10;- &quot;beta&quot;&#10;- &quot;gamma&quot;&#10;- &quot;delta&quot;&#10;- &quot;epsilon&quot;&#10;- &quot;zeta&quot;&#10;- &quot;eta&quot;&#10;- &quot;theta&quot;&#10;- &quot;iota&quot;&#10;- &quot;kappa&quot;&#10;</code></pre>
</div>
<div class="case yay" id="meh-key-order"><div class="name">key-order</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/key-order.yay" data-case="test/meh/key-order.yay">test/meh/key-order.yay</a></div><pre><code>zebra: 1&#10;apple: 2&#10;mango: 3&#10;</code></pre>
</div>
<div class="case yay" id="meh-nested-inline-to-block"><div class="name">nested-inline-to-block</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/nested-inline-to-block.inline.meh" data-case="test/meh/nested-inline-to-block.inline.meh">test/meh/nested-inline-to-block.inline.meh</a></div><pre><code>outer:&#10;  items: [&quot;alpha&quot;, &quot;beta&quot;, &quot;gamma&quot;, &quot;delta&quot;, &quot;epsilon&quot;, &quot;zeta&quot;, &quot;eta&quot;, &quot;theta&quot;, &quot;iota&quot;, &quot;kappa&quot;]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/nested-inline-to-block.yay" data-case="test/meh/nested-inline-to-block.yay">test/meh/nested-inline-to-block.yay</a></div><pre><code>outer:&#10;  items:&#10;  - &quot;alpha&quot;&#10;  - &quot;beta&quot;&#10;  - &quot;gamma&quot;&#10;  - &quot;delta&quot;&#10;  - &quot;epsilon&quot;&#10;  - &quot;zeta&quot;&#10;  - &quot;eta&quot;&#10;  - &quot;theta&quot;&#10;  - &quot;iota&quot;&#10;  - &quot;kappa&quot;&#10;</code></pre>
</div>
<div class="case yay" id="meh-nested-object-inline-to-block"><div class="name">nested-object-inline-to-block</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/nested-object-inline-to-block.inline.meh" data-case="test/meh/nested-object-inline-to-block.inline.meh">test/meh/nested-object-inline-to-block.inline.meh</a></div><pre><code>outer:&#10;  config: {name: &quot;Alice&quot;, age: 30, city: &quot;New York&quot;, country: &quot;USA&quot;, occupation: &quot;Engineer&quot;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/nested-object-inline-to-block.yay" data-case="test/meh/nested-object-inline-to-block.yay">test/meh/nested-object-inline-to-block.yay</a></div><pre><code>outer:&#10;  config:&#10;    name: &quot;Alice&quot;&#10;    age: 30&#10;    city: &quot;New York&quot;&#10;    country: &quot;USA&quot;&#10;    occupation: &quot;Engineer&quot;&#10;</code></pre>
</div>
<div class="case yay" id="meh-number-spacing-tight"><div class="name">number-spacing-tight</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/number-spacing-tight.extra.meh" data-case="test/meh/number-spacing-tight.extra.meh">test/meh/number-spacing-tight.extra.meh</a></div><pre><code>big: 1000000&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/number-spacing-tight.yay" data-case="test/meh/number-spacing-tight.yay">test/meh/number-spacing-tight.yay</a></div><pre><code>big: 1000000&#10;</code></pre>
</div>
<div class="case yay" id="meh-number-spacing-wide"><div class="name">number-spacing-wide</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/number-spacing-wide.extra.meh" data-case="test/meh/number-spacing-wide.extra.meh">test/meh/number-spacing-wide.extra.meh</a></div><pre><code>big: 1  000   000&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/number-spacing-wide.yay" data-case="test/meh/number-spacing-wide.yay">test/meh/number-spacing-wide.yay</a></div><pre><code>big: 1 000 000&#10;</code></pre>
</div>
<div class="case yay" id="meh-object-inline-short"><div class="name">object-inline-short</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/object-inline-short.inline.meh" data-case="test/meh/object-inline-short.inline.meh">test/meh/object-inline-short.inline.meh</a></div><pre><code>config: {name: &quot;Alice&quot;, age: 30}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/object-inline-short.yay" data-case="test/meh/object-inline-short.yay">test/meh/object-inline-short.yay</a></div><pre><code>config: {name: &quot;Alice&quot;, age: 30}&#10;</code></pre>
</div>
<div class="case yay" id="meh-object-inline-to-block-long"><div class="name">object-inline-to-block-long</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/object-inline-to-block-long.inline.meh" data-case="test/meh/object-inline-to-block-long.inline.meh">test/meh/object-inline-to-block-long.inline.meh</a></div><pre><code>config: {name: &quot;Alice&quot;, age: 30, city: &quot;New York&quot;, country: &quot;USA&quot;, occupation: &quot;Engineer&quot;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/object-inline-to-block-long.yay" data-case="test/meh/object-inline-to-block-long.yay">test/meh/object-inline-to-block-long.yay</a></div><pre><code>config:&#10;  name: &quot;Alice&quot;&#10;  age: 30&#10;  city: &quot;New York&quot;&#10;  country: &quot;USA&quot;&#10;  occupation: &quot;Engineer&quot;&#10;</code></pre>
</div>
<div class="case yay" id="meh-reference-loose-tag"><div class="name">reference-loose-tag</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/reference-loose-tag.loose.meh" data-case="test/meh/reference-loose-tag.loose.meh">test/meh/reference-loose-tag.loose.meh</a></div><pre><code>thumb: &lt;https://example.com/cat.png&gt;(image/png)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/reference-loose-tag.yay" data-case="test/meh/reference-loose-tag.yay">test/meh/reference-loose-tag.yay</a></div><pre><code>thumb: &lt;https://example.com/cat.png&gt; (image/png)&#10;</code></pre>
</div>
<div class="case yay" id="meh-reference-uppercase-scheme"><div class="name">reference-uppercase-scheme</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/reference-uppercase-scheme.loose.meh" data-case="test/meh/reference-uppercase-scheme.loose.meh">test/meh/reference-uppercase-scheme.loose.meh</a></div><pre><code>a: &lt;HTTPS://example.com&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/reference-uppercase-scheme.yay" data-case="test/meh/reference-uppercase-scheme.yay">test/meh/reference-uppercase-scheme.yay</a></div><pre><code>a: &lt;https://example.com&gt;&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-after-comma"><div class="name">space-after-comma</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.extra.meh" data-case="test/meh/space-after-comma.extra.meh">test/meh/space-after-comma.extra.meh</a></div><pre><code>items: [1,  2,  3]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-comma.yay" data-case="test/meh/space-after-comma.yay">test/meh/space-after-comma.yay</a></div><pre><code>items: [1, 2, 3]&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-after-open-angle"><div class="name">space-after-open-angle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-angle.extra.meh" data-case="test/meh/space-after-open-angle.extra.meh">test/meh/space-after-open-angle.extra.meh</a></div><pre><code>data: &lt; ca fe&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-angle.yay" data-case="test/meh/space-after-open-angle.yay">test/meh/space-after-open-angle.yay</a></div><pre><code>data: &lt;ca fe&gt;&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-after-open-brace"><div class="name">space-after-open-brace</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-brace.extra.meh" data-case="test/meh/space-after-open-brace.extra.meh">test/meh/space-after-open-brace.extra.meh</a></div><pre><code>obj: { a: 1, b: 2}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-brace.yay" data-case="test/meh/space-after-open-brace.yay">test/meh/space-after-open-brace.yay</a></div><pre><code>obj: {a: 1, b: 2}&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-after-open-bracket"><div class="name">space-after-open-bracket</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-bracket.extra.meh" data-case="test/meh/space-after-open-bracket.extra.meh">test/meh/space-after-open-bracket.extra.meh</a></div><pre><code>items: [ 1, 2, 3]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-after-open-bracket.yay" data-case="test/meh/space-after-open-bracket.yay">test/meh/space-after-open-bracket.yay</a></div><pre><code>items: [1, 2, 3]&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-around-colon"><div class="name">space-around-colon</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-around-colon.extra.meh" data-case="test/meh/space-around-colon.extra.meh">test/meh/space-around-colon.extra.meh</a></div><pre><code>obj: {a : 1, b :  2}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-around-colon.yay" data-case="test/meh/space-around-colon.yay">test/meh/space-around-colon.yay</a></div><pre><code>obj: {a: 1, b: 2}&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-before-close-angle"><div class="name">space-before-close-angle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-angle.extra.meh" data-case="test/meh/space-before-close-angle.extra.meh">test/meh/space-before-close-angle.extra.meh</a></div><pre><code>data: &lt;ca fe &gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-angle.yay" data-case="test/meh/space-before-close-angle.yay">test/meh/space-before-close-angle.yay</a></div><pre><code>data: &lt;ca fe&gt;&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-before-close-brace"><div class="name">space-before-close-brace</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-brace.extra.meh" data-case="test/meh/space-before-close-brace.extra.meh">test/meh/space-before-close-brace.extra.meh</a></div><pre><code>obj: {a: 1, b: 2 }&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-brace.yay" data-case="test/meh/space-before-close-brace.yay">test/meh/space-before-close-brace.yay</a></div><pre><code>obj: {a: 1, b: 2}&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-before-close-bracket"><div class="name">space-before-close-bracket</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-bracket.extra.meh" data-case="test/meh/space-before-close-bracket.extra.meh">test/meh/space-before-close-bracket.extra.meh</a></div><pre><code>items: [1, 2, 3 ]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-close-bracket.yay" data-case="test/meh/space-before-close-bracket.yay">test/meh/space-before-close-bracket.yay</a></div><pre><code>items: [1, 2, 3]&#10;</code></pre>
</div>
<div class="case yay" id="meh-space-before-comma"><div class="name">space-before-comma</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-comma.extra.meh" data-case="test/meh/space-before-comma.extra.meh">test/meh/space-before-comma.extra.meh</a></div><pre><code>items: [1 , 2 , 3]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/space-before-comma.yay" data-case="test/meh/space-before-comma.yay">test/meh/space-before-comma.yay</a></div><pre><code>items: [1, 2, 3]&#10;</code></pre>
</div>
<div class="case yay" id="meh-symbol-loose-tags"><div class="name">symbol-loose-tags</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/symbol-loose-tags.loose.meh" data-case="test/meh/symbol-loose-tags.loose.meh">test/meh/symbol-loose-tags.loose.meh</a></div><pre><code>a:(s)(t)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/symbol-loose-tags.yay" data-case="test/meh/symbol-loose-tags.yay">test/meh/symbol-loose-tags.yay</a></div><pre><code>a: (s) (t)&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-block-tags"><div class="name">tagged-block-tags</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-block-tags.loose.meh" data-case="test/meh/tagged-block-tags.loose.meh">test/meh/tagged-block-tags.loose.meh</a></div><pre><code>- (a)  (b)&#10;  - 1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-block-tags.yay" data-case="test/meh/tagged-block-tags.yay">test/meh/tagged-block-tags.yay</a></div><pre><code>- (a) (b)&#10;  - 1&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-flush-array"><div class="name">tagged-flush-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-flush-array.loose.meh" data-case="test/meh/tagged-flush-array.loose.meh">test/meh/tagged-flush-array.loose.meh</a></div><pre><code>color:   (rgb)&#10;-   255&#10;- 136   # green&#10;&#10;- 0&#10;items:&#10;- name: x&#10;  color:(rgb)&#10;  - 1&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-flush-array.yay" data-case="test/meh/tagged-flush-array.yay">test/meh/tagged-flush-array.yay</a></div><pre><code>color: (rgb)&#10;- 255&#10;- 136  # green&#10;&#10;- 0&#10;items:&#10;- name: &quot;x&quot;&#10;  color: (rgb)&#10;  - 1&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-fused-paren"><div class="name">tagged-fused-paren</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-fused-paren.loose.meh" data-case="test/meh/tagged-fused-paren.loose.meh">test/meh/tagged-fused-paren.loose.meh</a></div><pre><code>a: &#x27;X-1&#x27;(com.example/sku)&#10;b: 3(a\)b)&#10;c: [1(x), 2]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-fused-paren.yay" data-case="test/meh/tagged-fused-paren.yay">test/meh/tagged-fused-paren.yay</a></div><pre><code>a: &#x27;X-1&#x27; (com.example/sku)&#10;b: 3 (a\)b)&#10;c: [1 (x), 2]&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-root-comment"><div class="name">tagged-root-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-root-comment.loose.meh" data-case="test/meh/tagged-root-comment.loose.meh">test/meh/tagged-root-comment.loose.meh</a></div><pre><code>(point)   # where it is&#10;x: 1&#10;y: 2&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-root-comment.yay" data-case="test/meh/tagged-root-comment.yay">test/meh/tagged-root-comment.yay</a></div><pre><code>(point)  # where it is&#10;x: 1&#10;y: 2&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-spacing"><div class="name">tagged-spacing</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-spacing.loose.meh" data-case="test/meh/tagged-spacing.loose.meh">test/meh/tagged-spacing.loose.meh</a></div><pre><code>a: 1  (t)&#10;b: 2(a)(b)&#10;c: 3   (a)  (b)  # note&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-spacing.yay" data-case="test/meh/tagged-spacing.yay">test/meh/tagged-spacing.yay</a></div><pre><code>a: 1 (t)&#10;b: 2 (a) (b)&#10;c: 3 (a) (b)  # note&#10;</code></pre>
</div>
<div class="case yay" id="meh-tagged-writer"><div class="name">tagged-writer</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-writer.loose.meh" data-case="test/meh/tagged-writer.loose.meh">test/meh/tagged-writer.loose.meh</a></div><pre><code>a: &#x27;x&#x27;(t)&#10;b: 1  (a)(b)&#10;c: 2 (x\)y)&#10;d: 3 (x\\y)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/tagged-writer.yay" data-case="test/meh/tagged-writer.yay">test/meh/tagged-writer.yay</a></div><pre><code>a: &#x27;x&#x27; (t)&#10;b: 1 (a) (b)&#10;c: 2 (x\)y)&#10;d: 3 (x\\y)&#10;</code></pre>
</div>
<div class="case yay" id="meh-trailing-space"><div class="name">trailing-space</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/trailing-space.multiple.meh" data-case="test/meh/trailing-space.multiple.meh">test/meh/trailing-space.multiple.meh</a></div><pre><code>name: &quot;Alice&quot;&#10;age: 30   &#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/trailing-space.value.meh" data-case="test/meh/trailing-space.value.meh">test/meh/trailing-space.value.meh</a></div><pre><code>name: &quot;Alice&quot; &#10;age: 30&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/trailing-space.yay" data-case="test/meh/trailing-space.yay">test/meh/trailing-space.yay</a></div><pre><code>name: &quot;Alice&quot;&#10;age: 30&#10;</code></pre>
</div>
<div class="case yay" id="meh-trailing-space-array"><div class="name">trailing-space-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/trailing-space-array.extra.meh" data-case="test/meh/trailing-space-array.extra.meh">test/meh/trailing-space-array.extra.meh</a></div><pre><code>items:&#10;- &quot;foo&quot; &#10;- &quot;bar&quot;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/trailing-space-array.yay" data-case="test/meh/trailing-space-array.yay">test/meh/trailing-space-array.yay</a></div><pre><code>items:&#10;- &quot;foo&quot;&#10;- &quot;bar&quot;&#10;</code></pre>
</div>
<div class="case yay" id="meh-uppercase-exponent"><div class="name">uppercase-exponent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/uppercase-exponent.uppercase.meh" data-case="test/meh/uppercase-exponent.uppercase.meh">test/meh/uppercase-exponent.uppercase.meh</a></div><pre><code>1.5E10&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/uppercase-exponent.yay" data-case="test/meh/uppercase-exponent.yay">test/meh/uppercase-exponent.yay</a></div><pre><code>1.5e10&#10;</code></pre>
</div>
<div class="case yay" id="meh-uppercase-hex"><div class="name">uppercase-hex</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/uppercase-hex.uppercase.meh" data-case="test/meh/uppercase-hex.uppercase.meh">test/meh/uppercase-hex.uppercase.meh</a></div><pre><code>&lt;DEADBEEF&gt;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/meh/uppercase-hex.yay" data-case="test/meh/uppercase-hex.yay">test/meh/uppercase-hex.yay</a></div><pre><code>&lt;de ad be ef&gt;&#10;</code></pre>
</div>
<h2 id="cbor">CBOR, from YAY</h2><p>Each corpus value written as CBOR, RFC 8949: the bytes, and the same bytes in diagnostic notation.</p><p class="dim">139 cases in <code>test/cbor/</code>.</p>
<div class="case yay" id="cbor-array-inline-apostrophe"><div class="name">array-inline-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-apostrophe.cbor" data-case="test/cbor/array-inline-apostrophe.cbor">test/cbor/array-inline-apostrophe.cbor</a></div><pre><code>83 73 49 27 6d 20 67 65 74 74 69 6e 67 20 62 65&#10;74 74 65 72 21 6e 4e 6f 20 79 6f 75 27 72 65 20&#10;6e 6f 74 2e 6d 49 20 66 65 65 6c 20 68 61 70 70&#10;79 21</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-apostrophe.diag" data-case="test/cbor/array-inline-apostrophe.diag">test/cbor/array-inline-apostrophe.diag</a></div><pre><code>[&quot;I&#x27;m getting better!&quot;, &quot;No you&#x27;re not.&quot;, &quot;I feel happy!&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-bytearray"><div class="name">array-inline-bytearray</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-bytearray.cbor" data-case="test/cbor/array-inline-bytearray.cbor">test/cbor/array-inline-bytearray.cbor</a></div><pre><code>82 42 b0 b5 42 ca fe</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-bytearray.diag" data-case="test/cbor/array-inline-bytearray.diag">test/cbor/array-inline-bytearray.diag</a></div><pre><code>[h&#x27;b0b5&#x27;, h&#x27;cafe&#x27;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-doublequote"><div class="name">array-inline-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-doublequote.cbor" data-case="test/cbor/array-inline-doublequote.cbor">test/cbor/array-inline-doublequote.cbor</a></div><pre><code>82 78 1d 41 6e 64 20 74 68 65 72 65 20 77 61 73&#10;20 6d 75 63 68 20 72 65 6a 6f 69 63 69 6e 67 2e&#10;64 79 61 79 2e</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-doublequote.diag" data-case="test/cbor/array-inline-doublequote.diag">test/cbor/array-inline-doublequote.diag</a></div><pre><code>[&quot;And there was much rejoicing.&quot;, &quot;yay.&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-doublequote-escapes"><div class="name">array-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-doublequote-escapes.cbor" data-case="test/cbor/array-inline-doublequote-escapes.cbor">test/cbor/array-inline-doublequote-escapes.cbor</a></div><pre><code>82 68 73 61 79 20 22 68 69 22 61 78</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-doublequote-escapes.diag" data-case="test/cbor/array-inline-doublequote-escapes.diag">test/cbor/array-inline-doublequote-escapes.diag</a></div><pre><code>[&quot;say \&quot;hi\&quot;&quot;, &quot;x&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-integers"><div class="name">array-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-integers.cbor" data-case="test/cbor/array-inline-integers.cbor">test/cbor/array-inline-integers.cbor</a></div><pre><code>83 18 2a 19 01 94 19 01 a2</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-integers.diag" data-case="test/cbor/array-inline-integers.diag">test/cbor/array-inline-integers.diag</a></div><pre><code>[42, 404, 418]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-nested"><div class="name">array-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-nested.cbor" data-case="test/cbor/array-inline-nested.cbor">test/cbor/array-inline-nested.cbor</a></div><pre><code>82 82 6d 49 20 66 65 65 6c 20 68 61 70 70 79 21&#10;64 79 61 79 2e 82 78 1d 41 6e 64 20 74 68 65 72&#10;65 20 77 61 73 20 6d 75 63 68 20 72 65 6a 6f 69&#10;63 69 6e 67 2e 64 79 61 79 2e</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-nested.diag" data-case="test/cbor/array-inline-nested.diag">test/cbor/array-inline-nested.diag</a></div><pre><code>[&#10;  [&quot;I feel happy!&quot;, &quot;yay.&quot;],&#10;  [&quot;And there was much rejoicing.&quot;, &quot;yay.&quot;]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-inline-singlequote"><div class="name">array-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-singlequote.cbor" data-case="test/cbor/array-inline-singlequote.cbor">test/cbor/array-inline-singlequote.cbor</a></div><pre><code>82 61 61 61 62</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-inline-singlequote.diag" data-case="test/cbor/array-inline-singlequote.diag">test/cbor/array-inline-singlequote.diag</a></div><pre><code>[&quot;a&quot;, &quot;b&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline"><div class="name">array-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline.cbor" data-case="test/cbor/array-multiline.cbor">test/cbor/array-multiline.cbor</a></div><pre><code>82 05 03</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline.diag" data-case="test/cbor/array-multiline.diag">test/cbor/array-multiline.diag</a></div><pre><code>[5, 3]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline-named"><div class="name">array-multiline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-named.cbor" data-case="test/cbor/array-multiline-named.cbor">test/cbor/array-multiline-named.cbor</a></div><pre><code>a1 6a 63 6f 6d 70 6c 61 69 6e 74 73 82 76 49 20&#10;64 69 64 6e 27 74 20 76 6f 74 65 20 66 6f 72 20&#10;79 6f 75 2e 78 20 48 65 6c 70 2c 20 68 65 6c 70&#10;2c 20 49 27 6d 20 62 65 69 6e 67 20 72 65 70 72&#10;65 73 73 65 64 21</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-named.diag" data-case="test/cbor/array-multiline-named.diag">test/cbor/array-multiline-named.diag</a></div><pre><code>{&#10;  &quot;complaints&quot;: [&quot;I didn&#x27;t vote for you.&quot;, &quot;Help, help, I&#x27;m being repressed!&quot;]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline-nested"><div class="name">array-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-nested.cbor" data-case="test/cbor/array-multiline-nested.cbor">test/cbor/array-multiline-nested.cbor</a></div><pre><code>82 82 61 61 61 62 82 01 02</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-nested.diag" data-case="test/cbor/array-multiline-nested.diag">test/cbor/array-multiline-nested.diag</a></div><pre><code>[&#10;  [&quot;a&quot;, &quot;b&quot;],&#10;  [1, 2]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline-nested-multiline-object"><div class="name">array-multiline-nested-multiline-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-nested-multiline-object.cbor" data-case="test/cbor/array-multiline-nested-multiline-object.cbor">test/cbor/array-multiline-nested-multiline-object.cbor</a></div><pre><code>82 a2 61 78 0a 61 79 14 a2 61 78 18 1e 61 79 18&#10;28</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-nested-multiline-object.diag" data-case="test/cbor/array-multiline-nested-multiline-object.diag">test/cbor/array-multiline-nested-multiline-object.diag</a></div><pre><code>[&#10;  {&#10;    &quot;x&quot;: 10,&#10;    &quot;y&quot;: 20&#10;  },&#10;  {&#10;    &quot;x&quot;: 30,&#10;    &quot;y&quot;: 40&#10;  }&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline-object-items-at-key-indent"><div class="name">array-multiline-object-items-at-key-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-object-items-at-key-indent.cbor" data-case="test/cbor/array-multiline-object-items-at-key-indent.cbor">test/cbor/array-multiline-object-items-at-key-indent.cbor</a></div><pre><code>a2 65 69 74 65 6d 73 82 a2 61 61 01 61 62 02 a2&#10;64 62 6f 64 79 70 46 69 72 73 74 2e 0a 0a 53 65&#10;63 6f 6e 64 2e 0a 65 74 69 74 6c 65 61 61 64 6e&#10;65 78 74 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-object-items-at-key-indent.diag" data-case="test/cbor/array-multiline-object-items-at-key-indent.diag">test/cbor/array-multiline-object-items-at-key-indent.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [&#10;    {&#10;      &quot;a&quot;: 1,&#10;      &quot;b&quot;: 2&#10;    },&#10;    {&#10;      &quot;body&quot;: &quot;First.\n\nSecond.\n&quot;,&#10;      &quot;title&quot;: &quot;a&quot;&#10;    }&#10;  ],&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-array-multiline-triple-nested"><div class="name">array-multiline-triple-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-triple-nested.cbor" data-case="test/cbor/array-multiline-triple-nested.cbor">test/cbor/array-multiline-triple-nested.cbor</a></div><pre><code>81 81 81 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/array-multiline-triple-nested.diag" data-case="test/cbor/array-multiline-triple-nested.diag">test/cbor/array-multiline-triple-nested.diag</a></div><pre><code>[&#10;  [&#10;    [&quot;hello&quot;]&#10;  ]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-at-a-glance"><div class="name">at-a-glance</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/at-a-glance.cbor" data-case="test/cbor/at-a-glance.cbor">test/cbor/at-a-glance.cbor</a></div><pre><code>a9 6f 61 6e 64 2d 6f 62 6a 65 63 74 73 2d 74 6f&#10;6f a2 78 1b 66 72 6f 6d 2d 74 68 65 69 72 2d 66&#10;6c 6f 61 74 69 6e 67 2d 66 72 69 65 6e 64 73 fb&#10;40 19 21 fb 54 44 2d 18 75 69 6e 74 65 67 65 72&#10;73 2d 61 72 65 2d 64 69 73 74 69 6e 63 74 18 2a&#10;66 61 72 72 61 79 73 84 63 6d 61 79 64 68 61 76&#10;65 64 6d 61 6e 79 66 76 61 6c 75 65 73 65 62 6c&#10;6f 63 6b a4 65 61 72 72 61 79 83 63 42 75 74 64&#10;74 68 69 73 65 6f 6e 65 27 73 65 62 79 74 65 73&#10;48 b0 b5 c0 ff fe fa ca de 66 6f 62 6a 65 63 74&#10;a1 64 6d 69 6e 65 f6 66 73 74 72 69 6e 67 78 2a&#10;54 68 69 73 20 69 73 20 61 20 73 74 72 69 6e 67&#10;2e 0a 54 68 65 72 65 20 61 72 65 20 6d 61 6e 79&#10;20 6c 69 6b 65 20 69 74 2e 0a 6c 63 6f 6e 63 61&#10;74 65 6e 61 74 65 64 78 1f 49 27 6d 20 6e 6f 74&#10;20 64 65 61 64 20 79 65 74 2e 20 49 20 66 65 65&#10;6c 20 68 61 70 70 79 21 66 69 6e 6c 69 6e 65 a4&#10;65 61 72 72 61 79 83 fb 7f f0 00 00 00 00 00 00&#10;fb ff f0 00 00 00 00 00 00 fb 7f f8 00 00 00 00&#10;00 00 65 62 79 74 65 73 44 f3 3d fa ce 66 6f 62&#10;6a 65 63 74 a2 66 62 69 67 69 6e 74 01 67 66 6c&#10;6f 61 74 36 34 fb 40 00 00 00 00 00 00 00 66 73&#10;74 72 69 6e 67 6a 69 73 20 63 6f 6e 63 69 73 65&#10;70 6e 61 6d 65 20 77 69 74 68 20 73 70 61 63 65&#10;73 69 77 6f 72 6b 73 20 74 6f 6f 6d 72 6f 73 65&#10;73 2d 61 72 65 2d 72 65 64 f5 72 75 6e 69 63 6f&#10;64 65 2d 63 6f 64 65 2d 70 6f 69 6e 74 64 f0 9f&#10;98 80 70 76 69 6f 6c 65 74 73 2d 61 72 65 2d 62&#10;6c 75 65 f4</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/at-a-glance.diag" data-case="test/cbor/at-a-glance.diag">test/cbor/at-a-glance.diag</a></div><pre><code>{&#10;  &quot;and-objects-too&quot;: {&#10;    &quot;from-their-floating-friends&quot;: 6.283185307179586,&#10;    &quot;integers-are-distinct&quot;: 42&#10;  },&#10;  &quot;arrays&quot;: [&quot;may&quot;, &quot;have&quot;, &quot;many&quot;, &quot;values&quot;],&#10;  &quot;block&quot;: {&#10;    &quot;array&quot;: [&quot;But&quot;, &quot;this&quot;, &quot;one&#x27;s&quot;],&#10;    &quot;bytes&quot;: h&#x27;b0b5c0fffefacade&#x27;,&#10;    &quot;object&quot;: {&#10;      &quot;mine&quot;: null&#10;    },&#10;    &quot;string&quot;: &quot;This is a string.\nThere are many like it.\n&quot;&#10;  },&#10;  &quot;concatenated&quot;: &quot;I&#x27;m not dead yet. I feel happy!&quot;,&#10;  &quot;inline&quot;: {&#10;    &quot;array&quot;: [Infinity, -Infinity, NaN],&#10;    &quot;bytes&quot;: h&#x27;f33dface&#x27;,&#10;    &quot;object&quot;: {&#10;      &quot;bigint&quot;: 1,&#10;      &quot;float64&quot;: 2.0&#10;    },&#10;    &quot;string&quot;: &quot;is concise&quot;&#10;  },&#10;  &quot;name with spaces&quot;: &quot;works too&quot;,&#10;  &quot;roses-are-red&quot;: true,&#10;  &quot;unicode-code-point&quot;: &quot;😀&quot;,&#10;  &quot;violets-are-blue&quot;: false&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bigint-one"><div class="name">bigint-one</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bigint-one.cbor" data-case="test/cbor/bigint-one.cbor">test/cbor/bigint-one.cbor</a></div><pre><code><span class="ctl" title="U+0001">␁</span></code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bigint-one.diag" data-case="test/cbor/bigint-one.diag">test/cbor/bigint-one.diag</a></div><pre><code>1&#10;</code></pre>
</div>
<div class="case yay" id="cbor-boolean-false"><div class="name">boolean-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/boolean-false.cbor" data-case="test/cbor/boolean-false.cbor">test/cbor/boolean-false.cbor</a></div><pre><code>f4</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/boolean-false.diag" data-case="test/cbor/boolean-false.diag">test/cbor/boolean-false.diag</a></div><pre><code>false&#10;</code></pre>
</div>
<div class="case yay" id="cbor-boolean-true"><div class="name">boolean-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/boolean-true.cbor" data-case="test/cbor/boolean-true.cbor">test/cbor/boolean-true.cbor</a></div><pre><code>f5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/boolean-true.diag" data-case="test/cbor/boolean-true.diag">test/cbor/boolean-true.diag</a></div><pre><code>true&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-basic"><div class="name">bytearray-block-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-basic.cbor" data-case="test/cbor/bytearray-block-basic.cbor">test/cbor/bytearray-block-basic.cbor</a></div><pre><code>44 b0 b5 c0 ff</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-basic.diag" data-case="test/cbor/bytearray-block-basic.diag">test/cbor/bytearray-block-basic.diag</a></div><pre><code>h&#x27;b0b5c0ff&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-comment-only"><div class="name">bytearray-block-comment-only</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-comment-only.cbor" data-case="test/cbor/bytearray-block-comment-only.cbor">test/cbor/bytearray-block-comment-only.cbor</a></div><pre><code>44 b0 b5 c0 ff</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-comment-only.diag" data-case="test/cbor/bytearray-block-comment-only.diag">test/cbor/bytearray-block-comment-only.diag</a></div><pre><code>h&#x27;b0b5c0ff&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-deeply-nested"><div class="name">bytearray-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-deeply-nested.cbor" data-case="test/cbor/bytearray-block-deeply-nested.cbor">test/cbor/bytearray-block-deeply-nested.cbor</a></div><pre><code>a1 66 6c 65 76 65 6c 31 a1 66 6c 65 76 65 6c 32&#10;a1 64 64 61 74 61 44 b0 b5 c0 ff</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-deeply-nested.diag" data-case="test/cbor/bytearray-block-deeply-nested.diag">test/cbor/bytearray-block-deeply-nested.diag</a></div><pre><code>{&#10;  &quot;level1&quot;: {&#10;    &quot;level2&quot;: {&#10;      &quot;data&quot;: h&#x27;b0b5c0ff&#x27;&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-hex-and-comment"><div class="name">bytearray-block-hex-and-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-hex-and-comment.cbor" data-case="test/cbor/bytearray-block-hex-and-comment.cbor">test/cbor/bytearray-block-hex-and-comment.cbor</a></div><pre><code>44 b0 b5 c0 ff</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-hex-and-comment.diag" data-case="test/cbor/bytearray-block-hex-and-comment.diag">test/cbor/bytearray-block-hex-and-comment.diag</a></div><pre><code>h&#x27;b0b5c0ff&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-nested-property"><div class="name">bytearray-block-nested-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-nested-property.cbor" data-case="test/cbor/bytearray-block-nested-property.cbor">test/cbor/bytearray-block-nested-property.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 64 64 61 74 61 48 b0 b5&#10;c0 ff ee fa ca de</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-nested-property.diag" data-case="test/cbor/bytearray-block-nested-property.diag">test/cbor/bytearray-block-nested-property.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;data&quot;: h&#x27;b0b5c0ffeefacade&#x27;&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-property"><div class="name">bytearray-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-property.cbor" data-case="test/cbor/bytearray-block-property.cbor">test/cbor/bytearray-block-property.cbor</a></div><pre><code>a1 64 64 61 74 61 48 b0 b5 c0 ff ee fa ca de</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-property.diag" data-case="test/cbor/bytearray-block-property.diag">test/cbor/bytearray-block-property.diag</a></div><pre><code>{&#10;  &quot;data&quot;: h&#x27;b0b5c0ffeefacade&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-block-property-comment"><div class="name">bytearray-block-property-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-property-comment.cbor" data-case="test/cbor/bytearray-block-property-comment.cbor">test/cbor/bytearray-block-property-comment.cbor</a></div><pre><code>a1 64 64 61 74 61 44 b0 b5 c0 ff</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-block-property-comment.diag" data-case="test/cbor/bytearray-block-property-comment.diag">test/cbor/bytearray-block-property-comment.diag</a></div><pre><code>{&#10;  &quot;data&quot;: h&#x27;b0b5c0ff&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-in-array"><div class="name">bytearray-in-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-in-array.cbor" data-case="test/cbor/bytearray-in-array.cbor">test/cbor/bytearray-in-array.cbor</a></div><pre><code>82 42 b0 b5 42 ca fe</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-in-array.diag" data-case="test/cbor/bytearray-in-array.diag">test/cbor/bytearray-in-array.diag</a></div><pre><code>[h&#x27;b0b5&#x27;, h&#x27;cafe&#x27;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-in-object"><div class="name">bytearray-in-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-in-object.cbor" data-case="test/cbor/bytearray-in-object.cbor">test/cbor/bytearray-in-object.cbor</a></div><pre><code>a2 61 61 42 b0 b5 61 62 42 ca fe</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-in-object.diag" data-case="test/cbor/bytearray-in-object.diag">test/cbor/bytearray-in-object.diag</a></div><pre><code>{&#10;  &quot;a&quot;: h&#x27;b0b5&#x27;,&#10;  &quot;b&quot;: h&#x27;cafe&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-inline-empty"><div class="name">bytearray-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-empty.cbor" data-case="test/cbor/bytearray-inline-empty.cbor">test/cbor/bytearray-inline-empty.cbor</a></div><pre><code>@</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-empty.diag" data-case="test/cbor/bytearray-inline-empty.diag">test/cbor/bytearray-inline-empty.diag</a></div><pre><code>h&#x27;&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-inline-even"><div class="name">bytearray-inline-even</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-even.cbor" data-case="test/cbor/bytearray-inline-even.cbor">test/cbor/bytearray-inline-even.cbor</a></div><pre><code>48 b0 b5 c0 ff ee fa ca de</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-even.diag" data-case="test/cbor/bytearray-inline-even.diag">test/cbor/bytearray-inline-even.diag</a></div><pre><code>h&#x27;b0b5c0ffeefacade&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-bytearray-inline-named"><div class="name">bytearray-inline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-named.cbor" data-case="test/cbor/bytearray-inline-named.cbor">test/cbor/bytearray-inline-named.cbor</a></div><pre><code>a1 64 64 61 74 61 48 b0 b5 c0 ff ee fa ca de</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/bytearray-inline-named.diag" data-case="test/cbor/bytearray-inline-named.diag">test/cbor/bytearray-inline-named.diag</a></div><pre><code>{&#10;  &quot;data&quot;: h&#x27;b0b5c0ffeefacade&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-cbor-bignum-2-200"><div class="name">cbor-bignum-2-200</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-2-200.cbor" data-case="test/cbor/cbor-bignum-2-200.cbor">test/cbor/cbor-bignum-2-200.cbor</a></div><pre><code>c2 58 1a 01 00 00 00 00 00 00 00 00 00 00 00 00&#10;00 00 00 00 00 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-2-200.diag" data-case="test/cbor/cbor-bignum-2-200.diag">test/cbor/cbor-bignum-2-200.diag</a></div><pre><code>2(h&#x27;0100000000000000000000000000000000000000000000000000&#x27;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-cbor-bignum-2-64"><div class="name">cbor-bignum-2-64</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-2-64.cbor" data-case="test/cbor/cbor-bignum-2-64.cbor">test/cbor/cbor-bignum-2-64.cbor</a></div><pre><code>c2 49 01 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-2-64.diag" data-case="test/cbor/cbor-bignum-2-64.diag">test/cbor/cbor-bignum-2-64.diag</a></div><pre><code>2(h&#x27;010000000000000000&#x27;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-cbor-bignum-negative-2-200"><div class="name">cbor-bignum-negative-2-200</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-negative-2-200.cbor" data-case="test/cbor/cbor-bignum-negative-2-200.cbor">test/cbor/cbor-bignum-negative-2-200.cbor</a></div><pre><code>c3 58 1a 01 00 00 00 00 00 00 00 00 00 00 00 00&#10;00 00 00 00 00 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-negative-2-200.diag" data-case="test/cbor/cbor-bignum-negative-2-200.diag">test/cbor/cbor-bignum-negative-2-200.diag</a></div><pre><code>3(h&#x27;0100000000000000000000000000000000000000000000000000&#x27;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-cbor-bignum-negative-2-64"><div class="name">cbor-bignum-negative-2-64</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-negative-2-64.cbor" data-case="test/cbor/cbor-bignum-negative-2-64.cbor">test/cbor/cbor-bignum-negative-2-64.cbor</a></div><pre><code>c3 49 01 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/cbor-bignum-negative-2-64.diag" data-case="test/cbor/cbor-bignum-negative-2-64.diag">test/cbor/cbor-bignum-negative-2-64.diag</a></div><pre><code>3(h&#x27;010000000000000000&#x27;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-integer-big"><div class="name">integer-big</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big.cbor" data-case="test/cbor/integer-big.cbor">test/cbor/integer-big.cbor</a></div><pre><code>1a 00 84 5f ed</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big.diag" data-case="test/cbor/integer-big.diag">test/cbor/integer-big.diag</a></div><pre><code>8675309&#10;</code></pre>
</div>
<div class="case yay" id="cbor-integer-big-basic"><div class="name">integer-big-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big-basic.cbor" data-case="test/cbor/integer-big-basic.cbor">test/cbor/integer-big-basic.cbor</a></div><pre><code><span class="ctl" title="U+0018">␘</span>*</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big-basic.diag" data-case="test/cbor/integer-big-basic.diag">test/cbor/integer-big-basic.diag</a></div><pre><code>42&#10;</code></pre>
</div>
<div class="case yay" id="cbor-integer-big-negative"><div class="name">integer-big-negative</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big-negative.cbor" data-case="test/cbor/integer-big-negative.cbor">test/cbor/integer-big-negative.cbor</a></div><pre><code>8)</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/integer-big-negative.diag" data-case="test/cbor/integer-big-negative.diag">test/cbor/integer-big-negative.diag</a></div><pre><code>-42&#10;</code></pre>
</div>
<div class="case yay" id="cbor-mixed-depth-nesting-1"><div class="name">mixed-depth-nesting-1</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-1.cbor" data-case="test/cbor/mixed-depth-nesting-1.cbor">test/cbor/mixed-depth-nesting-1.cbor</a></div><pre><code>a1 64 72 6f 6f 74 a2 61 61 82 01 02 61 62 a2 61&#10;63 81 03 61 64 04</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-1.diag" data-case="test/cbor/mixed-depth-nesting-1.diag">test/cbor/mixed-depth-nesting-1.diag</a></div><pre><code>{&#10;  &quot;root&quot;: {&#10;    &quot;a&quot;: [1, 2],&#10;    &quot;b&quot;: {&#10;      &quot;c&quot;: [3],&#10;      &quot;d&quot;: 4&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-mixed-depth-nesting-2"><div class="name">mixed-depth-nesting-2</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-2.cbor" data-case="test/cbor/mixed-depth-nesting-2.cbor">test/cbor/mixed-depth-nesting-2.cbor</a></div><pre><code>82 a2 61 61 a1 61 62 82 01 02 61 63 03 82 61 64&#10;a1 61 65 a1 61 66 04</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-2.diag" data-case="test/cbor/mixed-depth-nesting-2.diag">test/cbor/mixed-depth-nesting-2.diag</a></div><pre><code>[&#10;  {&#10;    &quot;a&quot;: {&#10;      &quot;b&quot;: [1, 2]&#10;    },&#10;    &quot;c&quot;: 3&#10;  },&#10;  [&#10;    &quot;d&quot;,&#10;    {&#10;      &quot;e&quot;: {&#10;        &quot;f&quot;: 4&#10;      }&#10;    }&#10;  ]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-mixed-depth-nesting-3"><div class="name">mixed-depth-nesting-3</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-3.cbor" data-case="test/cbor/mixed-depth-nesting-3.cbor">test/cbor/mixed-depth-nesting-3.cbor</a></div><pre><code>a1 63 74 6f 70 a2 64 6c 69 73 74 82 a2 65 62 79&#10;74 65 73 42 b0 b5 63 74 61 67 61 78 a1 64 6d 6f&#10;72 65 a1 65 69 6e 6e 65 72 42 0f 0f 64 73 6f 6c&#10;6f 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/mixed-depth-nesting-3.diag" data-case="test/cbor/mixed-depth-nesting-3.diag">test/cbor/mixed-depth-nesting-3.diag</a></div><pre><code>{&#10;  &quot;top&quot;: {&#10;    &quot;list&quot;: [&#10;      {&#10;        &quot;bytes&quot;: h&#x27;b0b5&#x27;,&#10;        &quot;tag&quot;: &quot;x&quot;&#10;      },&#10;      {&#10;        &quot;more&quot;: {&#10;          &quot;inner&quot;: h&#x27;0f0f&#x27;&#10;        }&#10;      }&#10;    ],&#10;    &quot;solo&quot;: 1&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-bytes"><div class="name">nesting-L0-bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-bytes.cbor" data-case="test/cbor/nesting-L0-bytes.cbor">test/cbor/nesting-L0-bytes.cbor</a></div><pre><code>42 b0 b5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-bytes.diag" data-case="test/cbor/nesting-L0-bytes.diag">test/cbor/nesting-L0-bytes.diag</a></div><pre><code>h&#x27;b0b5&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-false"><div class="name">nesting-L0-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-false.cbor" data-case="test/cbor/nesting-L0-false.cbor">test/cbor/nesting-L0-false.cbor</a></div><pre><code>f4</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-false.diag" data-case="test/cbor/nesting-L0-false.diag">test/cbor/nesting-L0-false.diag</a></div><pre><code>false&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-float"><div class="name">nesting-L0-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-float.cbor" data-case="test/cbor/nesting-L0-float.cbor">test/cbor/nesting-L0-float.cbor</a></div><pre><code>fb 40 09 1e b8 51 eb 85 1f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-float.diag" data-case="test/cbor/nesting-L0-float.diag">test/cbor/nesting-L0-float.diag</a></div><pre><code>3.14&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-int"><div class="name">nesting-L0-int</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-int.cbor" data-case="test/cbor/nesting-L0-int.cbor">test/cbor/nesting-L0-int.cbor</a></div><pre><code><span class="ctl" title="U+0018">␘</span>*</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-int.diag" data-case="test/cbor/nesting-L0-int.diag">test/cbor/nesting-L0-int.diag</a></div><pre><code>42&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-null"><div class="name">nesting-L0-null</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-null.cbor" data-case="test/cbor/nesting-L0-null.cbor">test/cbor/nesting-L0-null.cbor</a></div><pre><code>f6</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-null.diag" data-case="test/cbor/nesting-L0-null.diag">test/cbor/nesting-L0-null.diag</a></div><pre><code>null&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-strdq"><div class="name">nesting-L0-strdq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-strdq.cbor" data-case="test/cbor/nesting-L0-strdq.cbor">test/cbor/nesting-L0-strdq.cbor</a></div><pre><code>ehello</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-strdq.diag" data-case="test/cbor/nesting-L0-strdq.diag">test/cbor/nesting-L0-strdq.diag</a></div><pre><code>&quot;hello&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-strsq"><div class="name">nesting-L0-strsq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-strsq.cbor" data-case="test/cbor/nesting-L0-strsq.cbor">test/cbor/nesting-L0-strsq.cbor</a></div><pre><code>eworld</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-strsq.diag" data-case="test/cbor/nesting-L0-strsq.diag">test/cbor/nesting-L0-strsq.diag</a></div><pre><code>&quot;world&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L0-true"><div class="name">nesting-L0-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-true.cbor" data-case="test/cbor/nesting-L0-true.cbor">test/cbor/nesting-L0-true.cbor</a></div><pre><code>f5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L0-true.diag" data-case="test/cbor/nesting-L0-true.diag">test/cbor/nesting-L0-true.diag</a></div><pre><code>true&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-arr-inline"><div class="name">nesting-L1-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-arr-inline.cbor" data-case="test/cbor/nesting-L1-arr-inline.cbor">test/cbor/nesting-L1-arr-inline.cbor</a></div><pre><code>83 18 2a 65 68 65 6c 6c 6f 42 b0 b5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-arr-inline.diag" data-case="test/cbor/nesting-L1-arr-inline.diag">test/cbor/nesting-L1-arr-inline.diag</a></div><pre><code>[42, &quot;hello&quot;, h&#x27;b0b5&#x27;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-arr-multi"><div class="name">nesting-L1-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-arr-multi.cbor" data-case="test/cbor/nesting-L1-arr-multi.cbor">test/cbor/nesting-L1-arr-multi.cbor</a></div><pre><code>83 18 2a 65 68 65 6c 6c 6f 42 b0 b5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-arr-multi.diag" data-case="test/cbor/nesting-L1-arr-multi.diag">test/cbor/nesting-L1-arr-multi.diag</a></div><pre><code>[42, &quot;hello&quot;, h&#x27;b0b5&#x27;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-empty-arr"><div class="name">nesting-L1-empty-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-empty-arr.cbor" data-case="test/cbor/nesting-L1-empty-arr.cbor">test/cbor/nesting-L1-empty-arr.cbor</a></div><pre><code>80</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-empty-arr.diag" data-case="test/cbor/nesting-L1-empty-arr.diag">test/cbor/nesting-L1-empty-arr.diag</a></div><pre><code>[]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-empty-obj"><div class="name">nesting-L1-empty-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-empty-obj.cbor" data-case="test/cbor/nesting-L1-empty-obj.cbor">test/cbor/nesting-L1-empty-obj.cbor</a></div><pre><code>a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-empty-obj.diag" data-case="test/cbor/nesting-L1-empty-obj.diag">test/cbor/nesting-L1-empty-obj.diag</a></div><pre><code>{}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-named-arr"><div class="name">nesting-L1-named-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-named-arr.cbor" data-case="test/cbor/nesting-L1-named-arr.cbor">test/cbor/nesting-L1-named-arr.cbor</a></div><pre><code>a1 61 61 81 18 2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-named-arr.diag" data-case="test/cbor/nesting-L1-named-arr.diag">test/cbor/nesting-L1-named-arr.diag</a></div><pre><code>{&#10;  &quot;a&quot;: [42]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-obj-inline"><div class="name">nesting-L1-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-obj-inline.cbor" data-case="test/cbor/nesting-L1-obj-inline.cbor">test/cbor/nesting-L1-obj-inline.cbor</a></div><pre><code>a2 61 61 18 2a 61 62 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-obj-inline.diag" data-case="test/cbor/nesting-L1-obj-inline.diag">test/cbor/nesting-L1-obj-inline.diag</a></div><pre><code>{&#10;  &quot;a&quot;: 42,&#10;  &quot;b&quot;: &quot;hello&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L1-obj-multi"><div class="name">nesting-L1-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-obj-multi.cbor" data-case="test/cbor/nesting-L1-obj-multi.cbor">test/cbor/nesting-L1-obj-multi.cbor</a></div><pre><code>a3 61 61 18 2a 61 62 65 68 65 6c 6c 6f 61 63 42&#10;b0 b5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L1-obj-multi.diag" data-case="test/cbor/nesting-L1-obj-multi.diag">test/cbor/nesting-L1-obj-multi.diag</a></div><pre><code>{&#10;  &quot;a&quot;: 42,&#10;  &quot;b&quot;: &quot;hello&quot;,&#10;  &quot;c&quot;: h&#x27;b0b5&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-arr-in-arr-inline"><div class="name">nesting-L2-arr-in-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-arr-inline.cbor" data-case="test/cbor/nesting-L2-arr-in-arr-inline.cbor">test/cbor/nesting-L2-arr-in-arr-inline.cbor</a></div><pre><code>82 82 18 2a 18 2a 82 65 68 65 6c 6c 6f 65 68 65&#10;6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-arr-inline.diag" data-case="test/cbor/nesting-L2-arr-in-arr-inline.diag">test/cbor/nesting-L2-arr-in-arr-inline.diag</a></div><pre><code>[&#10;  [42, 42],&#10;  [&quot;hello&quot;, &quot;hello&quot;]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-arr-in-arr-multi"><div class="name">nesting-L2-arr-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-arr-multi.cbor" data-case="test/cbor/nesting-L2-arr-in-arr-multi.cbor">test/cbor/nesting-L2-arr-in-arr-multi.cbor</a></div><pre><code>82 82 18 2a 18 2a 82 65 68 65 6c 6c 6f 65 68 65&#10;6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-arr-multi.diag" data-case="test/cbor/nesting-L2-arr-in-arr-multi.diag">test/cbor/nesting-L2-arr-in-arr-multi.diag</a></div><pre><code>[&#10;  [42, 42],&#10;  [&quot;hello&quot;, &quot;hello&quot;]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-arr-in-obj-inline"><div class="name">nesting-L2-arr-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-obj-inline.cbor" data-case="test/cbor/nesting-L2-arr-in-obj-inline.cbor">test/cbor/nesting-L2-arr-in-obj-inline.cbor</a></div><pre><code>a2 61 61 82 18 2a 18 2a 61 62 82 65 68 65 6c 6c&#10;6f 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-obj-inline.diag" data-case="test/cbor/nesting-L2-arr-in-obj-inline.diag">test/cbor/nesting-L2-arr-in-obj-inline.diag</a></div><pre><code>{&#10;  &quot;a&quot;: [42, 42],&#10;  &quot;b&quot;: [&quot;hello&quot;, &quot;hello&quot;]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-arr-in-obj-multi"><div class="name">nesting-L2-arr-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-obj-multi.cbor" data-case="test/cbor/nesting-L2-arr-in-obj-multi.cbor">test/cbor/nesting-L2-arr-in-obj-multi.cbor</a></div><pre><code>a1 65 69 74 65 6d 73 82 18 2a 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-arr-in-obj-multi.diag" data-case="test/cbor/nesting-L2-arr-in-obj-multi.diag">test/cbor/nesting-L2-arr-in-obj-multi.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [42, &quot;hello&quot;]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-blockbytes-in-obj"><div class="name">nesting-L2-blockbytes-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-blockbytes-in-obj.cbor" data-case="test/cbor/nesting-L2-blockbytes-in-obj.cbor">test/cbor/nesting-L2-blockbytes-in-obj.cbor</a></div><pre><code>a1 64 64 61 74 61 42 b0 b5</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-blockbytes-in-obj.diag" data-case="test/cbor/nesting-L2-blockbytes-in-obj.diag">test/cbor/nesting-L2-blockbytes-in-obj.diag</a></div><pre><code>{&#10;  &quot;data&quot;: h&#x27;b0b5&#x27;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-blockstr-in-obj"><div class="name">nesting-L2-blockstr-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-blockstr-in-obj.cbor" data-case="test/cbor/nesting-L2-blockstr-in-obj.cbor">test/cbor/nesting-L2-blockstr-in-obj.cbor</a></div><pre><code>a1 67 6d 65 73 73 61 67 65 66 48 65 6c 6c 6f 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-blockstr-in-obj.diag" data-case="test/cbor/nesting-L2-blockstr-in-obj.diag">test/cbor/nesting-L2-blockstr-in-obj.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;Hello\n&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-empty-nested"><div class="name">nesting-L2-empty-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-empty-nested.cbor" data-case="test/cbor/nesting-L2-empty-nested.cbor">test/cbor/nesting-L2-empty-nested.cbor</a></div><pre><code>a2 61 61 a0 61 62 80</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-empty-nested.diag" data-case="test/cbor/nesting-L2-empty-nested.diag">test/cbor/nesting-L2-empty-nested.diag</a></div><pre><code>{&#10;  &quot;a&quot;: {},&#10;  &quot;b&quot;: []&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-obj-in-arr-multi"><div class="name">nesting-L2-obj-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-arr-multi.cbor" data-case="test/cbor/nesting-L2-obj-in-arr-multi.cbor">test/cbor/nesting-L2-obj-in-arr-multi.cbor</a></div><pre><code>82 a2 61 61 18 2a 61 62 65 68 65 6c 6c 6f a1 61&#10;63 18 2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-arr-multi.diag" data-case="test/cbor/nesting-L2-obj-in-arr-multi.diag">test/cbor/nesting-L2-obj-in-arr-multi.diag</a></div><pre><code>[&#10;  {&#10;    &quot;a&quot;: 42,&#10;    &quot;b&quot;: &quot;hello&quot;&#10;  },&#10;  {&#10;    &quot;c&quot;: 42&#10;  }&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-obj-in-obj-inline"><div class="name">nesting-L2-obj-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-obj-inline.cbor" data-case="test/cbor/nesting-L2-obj-in-obj-inline.cbor">test/cbor/nesting-L2-obj-in-obj-inline.cbor</a></div><pre><code>a2 61 61 a1 61 78 18 2a 61 62 a1 61 79 65 68 65&#10;6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-obj-inline.diag" data-case="test/cbor/nesting-L2-obj-in-obj-inline.diag">test/cbor/nesting-L2-obj-in-obj-inline.diag</a></div><pre><code>{&#10;  &quot;a&quot;: {&#10;    &quot;x&quot;: 42&#10;  },&#10;  &quot;b&quot;: {&#10;    &quot;y&quot;: &quot;hello&quot;&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L2-obj-in-obj-multi"><div class="name">nesting-L2-obj-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-obj-multi.cbor" data-case="test/cbor/nesting-L2-obj-in-obj-multi.cbor">test/cbor/nesting-L2-obj-in-obj-multi.cbor</a></div><pre><code>a2 61 61 a2 61 78 18 2a 61 79 65 68 65 6c 6c 6f&#10;61 62 a1 61 7a 18 2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L2-obj-in-obj-multi.diag" data-case="test/cbor/nesting-L2-obj-in-obj-multi.diag">test/cbor/nesting-L2-obj-in-obj-multi.diag</a></div><pre><code>{&#10;  &quot;a&quot;: {&#10;    &quot;x&quot;: 42,&#10;    &quot;y&quot;: &quot;hello&quot;&#10;  },&#10;  &quot;b&quot;: {&#10;    &quot;z&quot;: 42&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-arr-arr-arr"><div class="name">nesting-L3-arr-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-arr.cbor" data-case="test/cbor/nesting-L3-arr-arr-arr.cbor">test/cbor/nesting-L3-arr-arr-arr.cbor</a></div><pre><code>81 81 82 18 2a 18 2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-arr.diag" data-case="test/cbor/nesting-L3-arr-arr-arr.diag">test/cbor/nesting-L3-arr-arr-arr.diag</a></div><pre><code>[&#10;  [&#10;    [42, 42]&#10;  ]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-arr-arr-arr-inline"><div class="name">nesting-L3-arr-arr-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-arr-inline.cbor" data-case="test/cbor/nesting-L3-arr-arr-arr-inline.cbor">test/cbor/nesting-L3-arr-arr-arr-inline.cbor</a></div><pre><code>81 81 81 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-arr-inline.diag" data-case="test/cbor/nesting-L3-arr-arr-arr-inline.diag">test/cbor/nesting-L3-arr-arr-arr-inline.diag</a></div><pre><code>[&#10;  [&#10;    [&quot;hello&quot;]&#10;  ]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-arr-arr-obj"><div class="name">nesting-L3-arr-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-obj.cbor" data-case="test/cbor/nesting-L3-arr-arr-obj.cbor">test/cbor/nesting-L3-arr-arr-obj.cbor</a></div><pre><code>81 81 a2 61 61 18 2a 61 62 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-arr-obj.diag" data-case="test/cbor/nesting-L3-arr-arr-obj.diag">test/cbor/nesting-L3-arr-arr-obj.diag</a></div><pre><code>[&#10;  [&#10;    {&#10;      &quot;a&quot;: 42,&#10;      &quot;b&quot;: &quot;hello&quot;&#10;    }&#10;  ]&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-arr-obj-arr"><div class="name">nesting-L3-arr-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-obj-arr.cbor" data-case="test/cbor/nesting-L3-arr-obj-arr.cbor">test/cbor/nesting-L3-arr-obj-arr.cbor</a></div><pre><code>82 a1 64 64 61 74 61 82 18 2a 18 2a a1 64 64 61&#10;74 61 82 65 68 65 6c 6c 6f 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-obj-arr.diag" data-case="test/cbor/nesting-L3-arr-obj-arr.diag">test/cbor/nesting-L3-arr-obj-arr.diag</a></div><pre><code>[&#10;  {&#10;    &quot;data&quot;: [42, 42]&#10;  },&#10;  {&#10;    &quot;data&quot;: [&quot;hello&quot;, &quot;hello&quot;]&#10;  }&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-arr-obj-obj"><div class="name">nesting-L3-arr-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-obj-obj.cbor" data-case="test/cbor/nesting-L3-arr-obj-obj.cbor">test/cbor/nesting-L3-arr-obj-obj.cbor</a></div><pre><code>81 a1 66 6e 65 73 74 65 64 a1 64 64 65 65 70 18&#10;2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-arr-obj-obj.diag" data-case="test/cbor/nesting-L3-arr-obj-obj.diag">test/cbor/nesting-L3-arr-obj-obj.diag</a></div><pre><code>[&#10;  {&#10;    &quot;nested&quot;: {&#10;      &quot;deep&quot;: 42&#10;    }&#10;  }&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-blockbytes-nested"><div class="name">nesting-L3-blockbytes-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-blockbytes-nested.cbor" data-case="test/cbor/nesting-L3-blockbytes-nested.cbor">test/cbor/nesting-L3-blockbytes-nested.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 65 69 6e 6e 65 72 a1 64&#10;64 61 74 61 42 ca fe</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-blockbytes-nested.diag" data-case="test/cbor/nesting-L3-blockbytes-nested.diag">test/cbor/nesting-L3-blockbytes-nested.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: {&#10;      &quot;data&quot;: h&#x27;cafe&#x27;&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-blockstr-nested"><div class="name">nesting-L3-blockstr-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-blockstr-nested.cbor" data-case="test/cbor/nesting-L3-blockstr-nested.cbor">test/cbor/nesting-L3-blockstr-nested.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 65 69 6e 6e 65 72 a1 64&#10;74 65 78 74 65 44 65 65 70 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-blockstr-nested.diag" data-case="test/cbor/nesting-L3-blockstr-nested.diag">test/cbor/nesting-L3-blockstr-nested.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: {&#10;      &quot;text&quot;: &quot;Deep\n&quot;&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-mixed-inline-in-multi"><div class="name">nesting-L3-mixed-inline-in-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-mixed-inline-in-multi.cbor" data-case="test/cbor/nesting-L3-mixed-inline-in-multi.cbor">test/cbor/nesting-L3-mixed-inline-in-multi.cbor</a></div><pre><code>a1 65 69 74 65 6d 73 82 82 18 2a 18 2a 82 65 68&#10;65 6c 6c 6f 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-mixed-inline-in-multi.diag" data-case="test/cbor/nesting-L3-mixed-inline-in-multi.diag">test/cbor/nesting-L3-mixed-inline-in-multi.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [&#10;    [42, 42],&#10;    [&quot;hello&quot;, &quot;hello&quot;]&#10;  ]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-obj-arr-arr"><div class="name">nesting-L3-obj-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-arr-arr.cbor" data-case="test/cbor/nesting-L3-obj-arr-arr.cbor">test/cbor/nesting-L3-obj-arr-arr.cbor</a></div><pre><code>a1 66 6d 61 74 72 69 78 82 82 18 2a 18 2a 82 65&#10;68 65 6c 6c 6f 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-arr-arr.diag" data-case="test/cbor/nesting-L3-obj-arr-arr.diag">test/cbor/nesting-L3-obj-arr-arr.diag</a></div><pre><code>{&#10;  &quot;matrix&quot;: [&#10;    [42, 42],&#10;    [&quot;hello&quot;, &quot;hello&quot;]&#10;  ]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-obj-arr-obj"><div class="name">nesting-L3-obj-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-arr-obj.cbor" data-case="test/cbor/nesting-L3-obj-arr-obj.cbor">test/cbor/nesting-L3-obj-arr-obj.cbor</a></div><pre><code>a1 65 69 74 65 6d 73 82 a2 64 6e 61 6d 65 65 68&#10;65 6c 6c 6f 65 76 61 6c 75 65 18 2a a2 64 6e 61&#10;6d 65 65 68 65 6c 6c 6f 65 76 61 6c 75 65 18 2a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-arr-obj.diag" data-case="test/cbor/nesting-L3-obj-arr-obj.diag">test/cbor/nesting-L3-obj-arr-obj.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [&#10;    {&#10;      &quot;name&quot;: &quot;hello&quot;,&#10;      &quot;value&quot;: 42&#10;    },&#10;    {&#10;      &quot;name&quot;: &quot;hello&quot;,&#10;      &quot;value&quot;: 42&#10;    }&#10;  ]&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-obj-obj-arr"><div class="name">nesting-L3-obj-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-obj-arr.cbor" data-case="test/cbor/nesting-L3-obj-obj-arr.cbor">test/cbor/nesting-L3-obj-obj-arr.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 65 69 6e 6e 65 72 82 18&#10;2a 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-obj-arr.diag" data-case="test/cbor/nesting-L3-obj-obj-arr.diag">test/cbor/nesting-L3-obj-obj-arr.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: [42, &quot;hello&quot;]&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-nesting-L3-obj-obj-obj"><div class="name">nesting-L3-obj-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-obj-obj.cbor" data-case="test/cbor/nesting-L3-obj-obj-obj.cbor">test/cbor/nesting-L3-obj-obj-obj.cbor</a></div><pre><code>a1 61 61 a1 61 62 a2 61 63 18 2a 61 64 65 68 65&#10;6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/nesting-L3-obj-obj-obj.diag" data-case="test/cbor/nesting-L3-obj-obj-obj.diag">test/cbor/nesting-L3-obj-obj-obj.diag</a></div><pre><code>{&#10;  &quot;a&quot;: {&#10;    &quot;b&quot;: {&#10;      &quot;c&quot;: 42,&#10;      &quot;d&quot;: &quot;hello&quot;&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-null-literal"><div class="name">null-literal</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/null-literal.cbor" data-case="test/cbor/null-literal.cbor">test/cbor/null-literal.cbor</a></div><pre><code>f6</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/null-literal.diag" data-case="test/cbor/null-literal.diag">test/cbor/null-literal.diag</a></div><pre><code>null&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float"><div class="name">number-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float.cbor" data-case="test/cbor/number-float.cbor">test/cbor/number-float.cbor</a></div><pre><code>fb 40 19 21 fb 54 44 2d 18</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float.diag" data-case="test/cbor/number-float.diag">test/cbor/number-float.diag</a></div><pre><code>6.283185307179586&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-avogadro"><div class="name">number-float-avogadro</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-avogadro.cbor" data-case="test/cbor/number-float-avogadro.cbor">test/cbor/number-float-avogadro.cbor</a></div><pre><code>fb 44 df e1 54 f4 57 ea 13</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-avogadro.diag" data-case="test/cbor/number-float-avogadro.diag">test/cbor/number-float-avogadro.diag</a></div><pre><code>602200000000000000000000.0&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-exponent"><div class="name">number-float-exponent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-exponent.cbor" data-case="test/cbor/number-float-exponent.cbor">test/cbor/number-float-exponent.cbor</a></div><pre><code>a5 6b 6c 65 61 64 69 6e 67 2d 64 6f 74 fb 40 49&#10;00 00 00 00 00 00 6c 6e 65 67 61 74 69 76 65 2d&#10;65 78 70 fb 3f 00 76 6f c8 e5 b7 7f 6a 6e 6f 2d&#10;64 65 63 69 6d 61 6c fb 44 df c3 84 2b d1 f0 72&#10;6c 70 6f 73 69 74 69 76 65 2d 65 78 70 fb 41 b0&#10;27 21 c0 00 00 00 6a 73 63 69 65 6e 74 69 66 69&#10;63 fb 42 0b f0 8e b0 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-exponent.diag" data-case="test/cbor/number-float-exponent.diag">test/cbor/number-float-exponent.diag</a></div><pre><code>{&#10;  &quot;leading-dot&quot;: 50.0,&#10;  &quot;negative-exp&quot;: 0.0000314,&#10;  &quot;no-decimal&quot;: 600000000000000000000000.0,&#10;  &quot;positive-exp&quot;: 271000000.0,&#10;  &quot;scientific&quot;: 15000000000.0&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-grouped"><div class="name">number-float-grouped</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-grouped.cbor" data-case="test/cbor/number-float-grouped.cbor">test/cbor/number-float-grouped.cbor</a></div><pre><code>fb 40 19 21 fb 54 44 2d 18</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-grouped.diag" data-case="test/cbor/number-float-grouped.diag">test/cbor/number-float-grouped.diag</a></div><pre><code>6.283185307179586&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-infinity"><div class="name">number-float-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-infinity.cbor" data-case="test/cbor/number-float-infinity.cbor">test/cbor/number-float-infinity.cbor</a></div><pre><code>fb 7f f0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-infinity.diag" data-case="test/cbor/number-float-infinity.diag">test/cbor/number-float-infinity.diag</a></div><pre><code>Infinity&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-leading-dot"><div class="name">number-float-leading-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-leading-dot.cbor" data-case="test/cbor/number-float-leading-dot.cbor">test/cbor/number-float-leading-dot.cbor</a></div><pre><code>fb 3f e0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-leading-dot.diag" data-case="test/cbor/number-float-leading-dot.diag">test/cbor/number-float-leading-dot.diag</a></div><pre><code>0.5&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-nan"><div class="name">number-float-nan</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-nan.cbor" data-case="test/cbor/number-float-nan.cbor">test/cbor/number-float-nan.cbor</a></div><pre><code>fb 7f f8 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-nan.diag" data-case="test/cbor/number-float-nan.diag">test/cbor/number-float-nan.diag</a></div><pre><code>NaN&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-negative-infinity"><div class="name">number-float-negative-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-negative-infinity.cbor" data-case="test/cbor/number-float-negative-infinity.cbor">test/cbor/number-float-negative-infinity.cbor</a></div><pre><code>fb ff f0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-negative-infinity.diag" data-case="test/cbor/number-float-negative-infinity.diag">test/cbor/number-float-negative-infinity.diag</a></div><pre><code>-Infinity&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-negative-zero"><div class="name">number-float-negative-zero</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-negative-zero.cbor" data-case="test/cbor/number-float-negative-zero.cbor">test/cbor/number-float-negative-zero.cbor</a></div><pre><code>fb 80 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-negative-zero.diag" data-case="test/cbor/number-float-negative-zero.diag">test/cbor/number-float-negative-zero.diag</a></div><pre><code>-0.0&#10;</code></pre>
</div>
<div class="case yay" id="cbor-number-float-trailing-dot"><div class="name">number-float-trailing-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-trailing-dot.cbor" data-case="test/cbor/number-float-trailing-dot.cbor">test/cbor/number-float-trailing-dot.cbor</a></div><pre><code>fb 3f f0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/number-float-trailing-dot.diag" data-case="test/cbor/number-float-trailing-dot.diag">test/cbor/number-float-trailing-dot.diag</a></div><pre><code>1.0&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-deeply-nested-empty"><div class="name">object-deeply-nested-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-deeply-nested-empty.cbor" data-case="test/cbor/object-deeply-nested-empty.cbor">test/cbor/object-deeply-nested-empty.cbor</a></div><pre><code>a1 66 6c 65 76 65 6c 31 a1 66 6c 65 76 65 6c 32&#10;a1 66 6c 65 76 65 6c 33 a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-deeply-nested-empty.diag" data-case="test/cbor/object-deeply-nested-empty.diag">test/cbor/object-deeply-nested-empty.diag</a></div><pre><code>{&#10;  &quot;level1&quot;: {&#10;    &quot;level2&quot;: {&#10;      &quot;level3&quot;: {}&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-doublequote-key"><div class="name">object-inline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-doublequote-key.cbor" data-case="test/cbor/object-inline-doublequote-key.cbor">test/cbor/object-inline-doublequote-key.cbor</a></div><pre><code>a1 61 2a fb 3f f0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-doublequote-key.diag" data-case="test/cbor/object-inline-doublequote-key.diag">test/cbor/object-inline-doublequote-key.diag</a></div><pre><code>{&#10;  &quot;*&quot;: 1.0&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-empty"><div class="name">object-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-empty.cbor" data-case="test/cbor/object-inline-empty.cbor">test/cbor/object-inline-empty.cbor</a></div><pre><code>a1 65 65 6d 70 74 79 a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-empty.diag" data-case="test/cbor/object-inline-empty.diag">test/cbor/object-inline-empty.diag</a></div><pre><code>{&#10;  &quot;empty&quot;: {}&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-integers"><div class="name">object-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-integers.cbor" data-case="test/cbor/object-inline-integers.cbor">test/cbor/object-inline-integers.cbor</a></div><pre><code>a2 66 61 6e 73 77 65 72 18 2a 65 65 72 72 6f 72&#10;19 01 94</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-integers.diag" data-case="test/cbor/object-inline-integers.diag">test/cbor/object-inline-integers.diag</a></div><pre><code>{&#10;  &quot;answer&quot;: 42,&#10;  &quot;error&quot;: 404&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-mixed"><div class="name">object-inline-mixed</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-mixed.cbor" data-case="test/cbor/object-inline-mixed.cbor">test/cbor/object-inline-mixed.cbor</a></div><pre><code>a2 64 6d 6f 6f 64 69 64 65 70 72 65 73 73 65 64&#10;64 6e 61 6d 65 66 4d 61 72 76 69 6e</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-mixed.diag" data-case="test/cbor/object-inline-mixed.diag">test/cbor/object-inline-mixed.diag</a></div><pre><code>{&#10;  &quot;mood&quot;: &quot;depressed&quot;,&#10;  &quot;name&quot;: &quot;Marvin&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-nested"><div class="name">object-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-nested.cbor" data-case="test/cbor/object-inline-nested.cbor">test/cbor/object-inline-nested.cbor</a></div><pre><code>a2 63 61 69 72 82 66 63 61 6e 6e 65 64 69 50 65&#10;72 72 69 2d 41 69 72 67 6c 75 67 67 61 67 65 a1&#10;6b 63 6f 6d 62 69 6e 61 74 69 6f 6e 19 30 39</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-nested.diag" data-case="test/cbor/object-inline-nested.diag">test/cbor/object-inline-nested.diag</a></div><pre><code>{&#10;  &quot;air&quot;: [&quot;canned&quot;, &quot;Perri-Air&quot;],&#10;  &quot;luggage&quot;: {&#10;    &quot;combination&quot;: 12345&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-inline-singlequote"><div class="name">object-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-singlequote.cbor" data-case="test/cbor/object-inline-singlequote.cbor">test/cbor/object-inline-singlequote.cbor</a></div><pre><code>a1 61 2a fb 3f f0 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-inline-singlequote.diag" data-case="test/cbor/object-inline-singlequote.diag">test/cbor/object-inline-singlequote.diag</a></div><pre><code>{&#10;  &quot;*&quot;: 1.0&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-multiline"><div class="name">object-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline.cbor" data-case="test/cbor/object-multiline.cbor">test/cbor/object-multiline.cbor</a></div><pre><code>a2 66 61 6e 73 77 65 72 18 2a 65 65 72 72 6f 72&#10;19 01 94</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline.diag" data-case="test/cbor/object-multiline.diag">test/cbor/object-multiline.diag</a></div><pre><code>{&#10;  &quot;answer&quot;: 42,&#10;  &quot;error&quot;: 404&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-multiline-doublequote-key"><div class="name">object-multiline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-doublequote-key.cbor" data-case="test/cbor/object-multiline-doublequote-key.cbor">test/cbor/object-multiline-doublequote-key.cbor</a></div><pre><code>a1 68 6b 65 79 20 6e 61 6d 65 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-doublequote-key.diag" data-case="test/cbor/object-multiline-doublequote-key.diag">test/cbor/object-multiline-doublequote-key.diag</a></div><pre><code>{&#10;  &quot;key name&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-multiline-nested"><div class="name">object-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-nested.cbor" data-case="test/cbor/object-multiline-nested.cbor">test/cbor/object-multiline-nested.cbor</a></div><pre><code>a1 66 70 61 72 72 6f 74 a2 67 70 6c 75 6d 61 67&#10;65 69 62 65 61 75 74 69 66 75 6c 66 73 74 61 74&#10;75 73 75 70 69 6e 69 6e 67 20 66 6f 72 20 74 68&#10;65 20 66 6a 6f 72 64 73</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-nested.diag" data-case="test/cbor/object-multiline-nested.diag">test/cbor/object-multiline-nested.diag</a></div><pre><code>{&#10;  &quot;parrot&quot;: {&#10;    &quot;plumage&quot;: &quot;beautiful&quot;,&#10;    &quot;status&quot;: &quot;pining for the fjords&quot;&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-multiline-singlequote-key"><div class="name">object-multiline-singlequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-singlequote-key.cbor" data-case="test/cbor/object-multiline-singlequote-key.cbor">test/cbor/object-multiline-singlequote-key.cbor</a></div><pre><code>a1 68 6b 65 79 2d 6e 61 6d 65 02</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-multiline-singlequote-key.diag" data-case="test/cbor/object-multiline-singlequote-key.diag">test/cbor/object-multiline-singlequote-key.diag</a></div><pre><code>{&#10;  &quot;key-name&quot;: 2&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-nested-empty-inline"><div class="name">object-nested-empty-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-nested-empty-inline.cbor" data-case="test/cbor/object-nested-empty-inline.cbor">test/cbor/object-nested-empty-inline.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 65 69 6e 6e 65 72 a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-nested-empty-inline.diag" data-case="test/cbor/object-nested-empty-inline.diag">test/cbor/object-nested-empty-inline.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: {}&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-object-nested-empty-property"><div class="name">object-nested-empty-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-nested-empty-property.cbor" data-case="test/cbor/object-nested-empty-property.cbor">test/cbor/object-nested-empty-property.cbor</a></div><pre><code>a1 65 6f 75 74 65 72 a1 65 69 6e 6e 65 72 a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/object-nested-empty-property.diag" data-case="test/cbor/object-nested-empty-property.diag">test/cbor/object-nested-empty-property.diag</a></div><pre><code>{&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: {}&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-array-in-property"><div class="name">string-block-array-in-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-array-in-property.cbor" data-case="test/cbor/string-block-array-in-property.cbor">test/cbor/string-block-array-in-property.cbor</a></div><pre><code>a2 65 69 74 65 6d 73 82 66 61 0a 2d 20 62 0a 6b&#10;0a 2a 20 63 0a 0a 0a 2d 2d 2d 0a 64 6e 65 78 74&#10;01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-array-in-property.diag" data-case="test/cbor/string-block-array-in-property.diag">test/cbor/string-block-array-in-property.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [&quot;a\n- b\n&quot;, &quot;\n* c\n\n\n---\n&quot;],&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-array-item-property"><div class="name">string-block-array-item-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-array-item-property.cbor" data-case="test/cbor/string-block-array-item-property.cbor">test/cbor/string-block-array-item-property.cbor</a></div><pre><code>82 a2 64 62 6f 64 79 64 2d 20 78 0a 65 74 69 74&#10;6c 65 61 61 a2 64 62 6f 64 79 70 23 20 48 65 61&#10;64 69 6e 67 0a 0a 0a 2a 20 79 0a 65 74 69 74 6c&#10;65 61 62</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-array-item-property.diag" data-case="test/cbor/string-block-array-item-property.diag">test/cbor/string-block-array-item-property.diag</a></div><pre><code>[&#10;  {&#10;    &quot;body&quot;: &quot;- x\n&quot;,&#10;    &quot;title&quot;: &quot;a&quot;&#10;  },&#10;  {&#10;    &quot;body&quot;: &quot;# Heading\n\n\n* y\n&quot;,&#10;    &quot;title&quot;: &quot;b&quot;&#10;  }&#10;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-blank-run-array"><div class="name">string-block-blank-run-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-array.cbor" data-case="test/cbor/string-block-blank-run-array.cbor">test/cbor/string-block-blank-run-array.cbor</a></div><pre><code>82 67 0a 78 0a 0a 0a 79 0a 66 70 0a 0a 0a 71 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-array.diag" data-case="test/cbor/string-block-blank-run-array.diag">test/cbor/string-block-blank-run-array.diag</a></div><pre><code>[&quot;\nx\n\n\ny\n&quot;, &quot;p\n\n\nq\n&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-blank-run-property"><div class="name">string-block-blank-run-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-property.cbor" data-case="test/cbor/string-block-blank-run-property.cbor">test/cbor/string-block-blank-run-property.cbor</a></div><pre><code>a2 61 61 66 78 0a 0a 0a 79 0a 61 62 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-property.diag" data-case="test/cbor/string-block-blank-run-property.diag">test/cbor/string-block-blank-run-property.diag</a></div><pre><code>{&#10;  &quot;a&quot;: &quot;x\n\n\ny\n&quot;,&#10;  &quot;b&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-blank-run-root"><div class="name">string-block-blank-run-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-root.cbor" data-case="test/cbor/string-block-blank-run-root.cbor">test/cbor/string-block-blank-run-root.cbor</a></div><pre><code>g&#10;a&#10;&#10;&#10;b&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-blank-run-root.diag" data-case="test/cbor/string-block-blank-run-root.diag">test/cbor/string-block-blank-run-root.diag</a></div><pre><code>&quot;\na\n\n\nb\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-deep-indent"><div class="name">string-block-deep-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-deep-indent.cbor" data-case="test/cbor/string-block-deep-indent.cbor">test/cbor/string-block-deep-indent.cbor</a></div><pre><code>a1 67 6d 65 73 73 61 67 65 78 19 4c 69 6e 65 20&#10;31 0a 20 20 49 6e 64 65 6e 74 65 64 0a 4c 69 6e&#10;65 20 32 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-deep-indent.diag" data-case="test/cbor/string-block-deep-indent.diag">test/cbor/string-block-deep-indent.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;Line 1\n  Indented\nLine 2\n&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-deeply-nested"><div class="name">string-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-deeply-nested.cbor" data-case="test/cbor/string-block-deeply-nested.cbor">test/cbor/string-block-deeply-nested.cbor</a></div><pre><code>a1 66 6c 65 76 65 6c 31 a1 66 6c 65 76 65 6c 32&#10;a1 64 74 65 78 74 6c 48 65 6c 6c 6f 0a 57 6f 72&#10;6c 64 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-deeply-nested.diag" data-case="test/cbor/string-block-deeply-nested.diag">test/cbor/string-block-deeply-nested.diag</a></div><pre><code>{&#10;  &quot;level1&quot;: {&#10;    &quot;level2&quot;: {&#10;      &quot;text&quot;: &quot;Hello\nWorld\n&quot;&#10;    }&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-empty-middle"><div class="name">string-block-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-empty-middle.cbor" data-case="test/cbor/string-block-empty-middle.cbor">test/cbor/string-block-empty-middle.cbor</a></div><pre><code>x%&#10;I&#x27;m getting better!&#10;&#10;No you&#x27;re not.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-empty-middle.diag" data-case="test/cbor/string-block-empty-middle.diag">test/cbor/string-block-empty-middle.diag</a></div><pre><code>&quot;\nI&#x27;m getting better!\n\nNo you&#x27;re not.\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-markdown-array"><div class="name">string-block-markdown-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-array.cbor" data-case="test/cbor/string-block-markdown-array.cbor">test/cbor/string-block-markdown-array.cbor</a></div><pre><code>83 72 0a 2d 20 61 0a 20 20 2d 20 62 0a 2a 20 69&#10;74 65 6d 0a 67 2d 2d 2d 0a 2d 78 0a 63 65 6e 64</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-array.diag" data-case="test/cbor/string-block-markdown-array.diag">test/cbor/string-block-markdown-array.diag</a></div><pre><code>[&quot;\n- a\n  - b\n* item\n&quot;, &quot;---\n-x\n&quot;, &quot;end&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-markdown-property"><div class="name">string-block-markdown-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-property.cbor" data-case="test/cbor/string-block-markdown-property.cbor">test/cbor/string-block-markdown-property.cbor</a></div><pre><code>a2 64 62 6f 64 79 78 22 23 20 48 65 61 64 69 6e&#10;67 0a 2d 20 61 0a 20 20 2d 20 62 0a 2a 20 69 74&#10;65 6d 0a 2d 2d 2d 0a 2d 78 0a 64 6e 65 78 74 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-property.diag" data-case="test/cbor/string-block-markdown-property.diag">test/cbor/string-block-markdown-property.diag</a></div><pre><code>{&#10;  &quot;body&quot;: &quot;# Heading\n- a\n  - b\n* item\n---\n-x\n&quot;,&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-markdown-root"><div class="name">string-block-markdown-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-root.cbor" data-case="test/cbor/string-block-markdown-root.cbor">test/cbor/string-block-markdown-root.cbor</a></div><pre><code>x#&#10;# Heading&#10;- a&#10;  - b&#10;* item&#10;---&#10;-x&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-markdown-root.diag" data-case="test/cbor/string-block-markdown-root.diag">test/cbor/string-block-markdown-root.diag</a></div><pre><code>&quot;\n# Heading\n- a\n  - b\n* item\n---\n-x\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-nested-in-object-and-array"><div class="name">string-block-nested-in-object-and-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-nested-in-object-and-array.cbor" data-case="test/cbor/string-block-nested-in-object-and-array.cbor">test/cbor/string-block-nested-in-object-and-array.cbor</a></div><pre><code>a1 66 70 61 72 72 6f 74 a2 69 63 6f 6e 64 69 74&#10;69 6f 6e 78 1b 4e 6f 2c 20 6e 6f 2c 20 69 74 27&#10;73 20 6a 75 73 74 20 72 65 73 74 69 6e 67 21 0a&#10;67 72 65 6d 61 72 6b 73 82 78 3f 52 65 6d 61 72&#10;6b 61 62 6c 65 20 62 69 72 64 2c 20 74 68 65 20&#10;4e 6f 72 77 65 67 69 61 6e 20 42 6c 75 65 2e 0a&#10;42 65 61 75 74 69 66 75 6c 20 70 6c 75 6d 61 67&#10;65 2c 20 69 6e 6e 69 74 3f 0a 78 35 49 74 27 73&#10;20 70 72 6f 62 61 62 6c 79 20 70 69 6e 69 6e 67&#10;20 66 6f 72 20 74 68 65 20 66 6a 6f 72 64 73 2e&#10;0a 4c 6f 76 65 6c 79 20 70 6c 75 6d 61 67 65 2e&#10;0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-nested-in-object-and-array.diag" data-case="test/cbor/string-block-nested-in-object-and-array.diag">test/cbor/string-block-nested-in-object-and-array.diag</a></div><pre><code>{&#10;  &quot;parrot&quot;: {&#10;    &quot;condition&quot;: &quot;No, no, it&#x27;s just resting!\n&quot;,&#10;    &quot;remarks&quot;: [&quot;Remarkable bird, the Norwegian Blue.\nBeautiful plumage, innit?\n&quot;, &quot;It&#x27;s probably pining for the fjords.\nLovely plumage.\n&quot;]&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-property"><div class="name">string-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property.cbor" data-case="test/cbor/string-block-property.cbor">test/cbor/string-block-property.cbor</a></div><pre><code>a1 67 6d 65 73 73 61 67 65 78 30 42 79 20 47 72&#10;61 62 74 68 61 72 27 73 20 68 61 6d 6d 65 72 2c&#10;20 77 65 20 6c 69 76 65 20 74 6f 20 74 65 6c 6c&#10;20 74 68 65 20 74 61 6c 65 2e 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property.diag" data-case="test/cbor/string-block-property.diag">test/cbor/string-block-property.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;By Grabthar&#x27;s hammer, we live to tell the tale.\n&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-property-empty-middle"><div class="name">string-block-property-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property-empty-middle.cbor" data-case="test/cbor/string-block-property-empty-middle.cbor">test/cbor/string-block-property-empty-middle.cbor</a></div><pre><code>a1 67 6d 65 73 73 61 67 65 78 3a 49 74 27 73 20&#10;6e 6f 74 20 70 69 6e 69 6e 67 21 0a 0a 49 74 27&#10;73 20 70 61 73 73 65 64 20 6f 6e 21 20 54 68 69&#10;73 20 70 61 72 72 6f 74 20 69 73 20 6e 6f 20 6d&#10;6f 72 65 21 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property-empty-middle.diag" data-case="test/cbor/string-block-property-empty-middle.diag">test/cbor/string-block-property-empty-middle.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;It&#x27;s not pining!\n\nIt&#x27;s passed on! This parrot is no more!\n&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-property-trailing-empty"><div class="name">string-block-property-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property-trailing-empty.cbor" data-case="test/cbor/string-block-property-trailing-empty.cbor">test/cbor/string-block-property-trailing-empty.cbor</a></div><pre><code>a2 67 6d 65 73 73 61 67 65 78 28 42 79 20 47 72&#10;61 62 74 68 61 72 27 73 20 68 61 6d 6d 65 72 2e&#10;2e 2e 20 77 68 61 74 20 61 20 73 61 76 69 6e 67&#10;73 2e 0a 64 6e 65 78 74 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-property-trailing-empty.diag" data-case="test/cbor/string-block-property-trailing-empty.diag">test/cbor/string-block-property-trailing-empty.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;By Grabthar&#x27;s hammer... what a savings.\n&quot;,&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-root-hash"><div class="name">string-block-root-hash</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-hash.cbor" data-case="test/cbor/string-block-root-hash.cbor">test/cbor/string-block-root-hash.cbor</a></div><pre><code>x&amp;# this is not a comment&#10;it is content&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-hash.diag" data-case="test/cbor/string-block-root-hash.diag">test/cbor/string-block-root-hash.diag</a></div><pre><code>&quot;# this is not a comment\nit is content\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-root-next-line"><div class="name">string-block-root-next-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-next-line.cbor" data-case="test/cbor/string-block-root-next-line.cbor">test/cbor/string-block-root-next-line.cbor</a></div><pre><code>xL&#10;I&#x27;ve calculated your chance of survival,&#10;but I don&#x27;t think you&#x27;ll like it.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-next-line.diag" data-case="test/cbor/string-block-root-next-line.diag">test/cbor/string-block-root-next-line.diag</a></div><pre><code>&quot;\nI&#x27;ve calculated your chance of survival,\nbut I don&#x27;t think you&#x27;ll like it.\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-root-same-line"><div class="name">string-block-root-same-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-same-line.cbor" data-case="test/cbor/string-block-root-same-line.cbor">test/cbor/string-block-root-same-line.cbor</a></div><pre><code>xRI think you ought to know I&#x27;m feeling very depressed.&#10;This will all end in tears.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-root-same-line.diag" data-case="test/cbor/string-block-root-same-line.diag">test/cbor/string-block-root-same-line.diag</a></div><pre><code>&quot;I think you ought to know I&#x27;m feeling very depressed.\nThis will all end in tears.\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-separated-array"><div class="name">string-block-separated-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-array.cbor" data-case="test/cbor/string-block-separated-array.cbor">test/cbor/string-block-separated-array.cbor</a></div><pre><code>a2 65 69 74 65 6d 73 84 67 0a 42 61 72 65 2e 0a&#10;6b 53 61 6d 65 20 6c 69 6e 65 2e 0a a2 64 62 6f&#10;64 79 78 1e 4c 61 73 74 20 70 72 6f 70 65 72 74&#10;79 20 6f 66 20 61 20 6c 69 73 74 20 69 74 65 6d&#10;2e 0a 65 74 69 74 6c 65 61 61 a2 64 62 6f 64 79&#10;78 1f 46 69 72 73 74 20 70 72 6f 70 65 72 74 79&#10;20 6f 66 20 61 20 6c 69 73 74 20 69 74 65 6d 2e&#10;0a 65 74 69 74 6c 65 61 62 64 6e 65 78 74 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-array.diag" data-case="test/cbor/string-block-separated-array.diag">test/cbor/string-block-separated-array.diag</a></div><pre><code>{&#10;  &quot;items&quot;: [&#10;    &quot;\nBare.\n&quot;,&#10;    &quot;Same line.\n&quot;,&#10;    {&#10;      &quot;body&quot;: &quot;Last property of a list item.\n&quot;,&#10;      &quot;title&quot;: &quot;a&quot;&#10;    },&#10;    {&#10;      &quot;body&quot;: &quot;First property of a list item.\n&quot;,&#10;      &quot;title&quot;: &quot;b&quot;&#10;    }&#10;  ],&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-separated-end"><div class="name">string-block-separated-end</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-end.cbor" data-case="test/cbor/string-block-separated-end.cbor">test/cbor/string-block-separated-end.cbor</a></div><pre><code>a2 64 62 6f 64 79 78 39 54 68 65 20 6c 61 73 74&#10;20 74 68 69 6e 67 20 69 6e 20 74 68 65 20 66 69&#10;6c 65 0a 0a 65 6e 64 73 20 61 74 20 74 68 65 20&#10;65 6e 64 20 6f 66 20 74 68 65 20 66 69 6c 65 2e&#10;0a 65 74 69 74 6c 65 63 65 6e 64</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-end.diag" data-case="test/cbor/string-block-separated-end.diag">test/cbor/string-block-separated-end.diag</a></div><pre><code>{&#10;  &quot;body&quot;: &quot;The last thing in the file\n\nends at the end of the file.\n&quot;,&#10;  &quot;title&quot;: &quot;end&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-separated-nested"><div class="name">string-block-separated-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-nested.cbor" data-case="test/cbor/string-block-separated-nested.cbor">test/cbor/string-block-separated-nested.cbor</a></div><pre><code>a2 65 61 66 74 65 72 01 65 6f 75 74 65 72 a2 65&#10;69 6e 6e 65 72 a1 64 74 65 78 74 6f 54 77 6f 20&#10;6c 65 76 65 6c 73 20 69 6e 2e 0a 67 73 69 62 6c&#10;69 6e 67 6e 4f 6e 65 20 6c 65 76 65 6c 20 69 6e&#10;2e 0a</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-nested.diag" data-case="test/cbor/string-block-separated-nested.diag">test/cbor/string-block-separated-nested.diag</a></div><pre><code>{&#10;  &quot;after&quot;: 1,&#10;  &quot;outer&quot;: {&#10;    &quot;inner&quot;: {&#10;      &quot;text&quot;: &quot;Two levels in.\n&quot;&#10;    },&#10;    &quot;sibling&quot;: &quot;One level in.\n&quot;&#10;  }&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-separated-property"><div class="name">string-block-separated-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-property.cbor" data-case="test/cbor/string-block-separated-property.cbor">test/cbor/string-block-separated-property.cbor</a></div><pre><code>a2 67 6d 65 73 73 61 67 65 78 3a 57 65 20 73 68&#10;61 6c 6c 20 66 69 67 68 74 20 6f 6e 20 74 68 65&#10;20 62 65 61 63 68 65 73 2e 0a 0a 57 65 20 73 68&#10;61 6c 6c 20 6e 65 76 65 72 20 73 75 72 72 65 6e&#10;64 65 72 2e 0a 64 6e 65 78 74 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-separated-property.diag" data-case="test/cbor/string-block-separated-property.diag">test/cbor/string-block-separated-property.diag</a></div><pre><code>{&#10;  &quot;message&quot;: &quot;We shall fight on the beaches.\n\nWe shall never surrender.\n&quot;,&#10;  &quot;next&quot;: 1&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-block-trailing-empty"><div class="name">string-block-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-trailing-empty.cbor" data-case="test/cbor/string-block-trailing-empty.cbor">test/cbor/string-block-trailing-empty.cbor</a></div><pre><code>g&#10;Hello&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-block-trailing-empty.diag" data-case="test/cbor/string-block-trailing-empty.diag">test/cbor/string-block-trailing-empty.diag</a></div><pre><code>&quot;\nHello\n&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-apostrophe"><div class="name">string-inline-doublequote-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-apostrophe.cbor" data-case="test/cbor/string-inline-doublequote-apostrophe.cbor">test/cbor/string-inline-doublequote-apostrophe.cbor</a></div><pre><code>sI&#x27;m getting better!</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-apostrophe.diag" data-case="test/cbor/string-inline-doublequote-apostrophe.diag">test/cbor/string-inline-doublequote-apostrophe.diag</a></div><pre><code>&quot;I&#x27;m getting better!&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-basic"><div class="name">string-inline-doublequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-basic.cbor" data-case="test/cbor/string-inline-doublequote-basic.cbor">test/cbor/string-inline-doublequote-basic.cbor</a></div><pre><code>x<span class="ctl" title="U+001B">␛</span>This will all end in tears.</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-basic.diag" data-case="test/cbor/string-inline-doublequote-basic.diag">test/cbor/string-inline-doublequote-basic.diag</a></div><pre><code>&quot;This will all end in tears.&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-escaped-quote"><div class="name">string-inline-doublequote-escaped-quote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-escaped-quote.cbor" data-case="test/cbor/string-inline-doublequote-escaped-quote.cbor">test/cbor/string-inline-doublequote-escaped-quote.cbor</a></div><pre><code>x<span class="ctl" title="U+0018">␘</span>He said &quot;yay.&quot; and left.</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-escaped-quote.diag" data-case="test/cbor/string-inline-doublequote-escaped-quote.diag">test/cbor/string-inline-doublequote-escaped-quote.diag</a></div><pre><code>&quot;He said \&quot;yay.\&quot; and left.&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-escapes"><div class="name">string-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-escapes.cbor" data-case="test/cbor/string-inline-doublequote-escapes.cbor">test/cbor/string-inline-doublequote-escapes.cbor</a></div><pre><code>k&quot;\/<span class="ctl" title="U+0008">␈</span><span class="ctl" title="U+000C">␌</span>&#10;<span class="ctl" title="U+000D">␍</span>	☺</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-escapes.diag" data-case="test/cbor/string-inline-doublequote-escapes.diag">test/cbor/string-inline-doublequote-escapes.diag</a></div><pre><code>&quot;\&quot;\\/\u0008\u000c\n\r\t☺&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-space"><div class="name">string-inline-doublequote-space</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-space.cbor" data-case="test/cbor/string-inline-doublequote-space.cbor">test/cbor/string-inline-doublequote-space.cbor</a></div><pre><code>a </code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-space.diag" data-case="test/cbor/string-inline-doublequote-space.diag">test/cbor/string-inline-doublequote-space.diag</a></div><pre><code>&quot; &quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-unicode-emoji"><div class="name">string-inline-doublequote-unicode-emoji</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-unicode-emoji.cbor" data-case="test/cbor/string-inline-doublequote-unicode-emoji.cbor">test/cbor/string-inline-doublequote-unicode-emoji.cbor</a></div><pre><code>d😀</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-unicode-emoji.diag" data-case="test/cbor/string-inline-doublequote-unicode-emoji.diag">test/cbor/string-inline-doublequote-unicode-emoji.diag</a></div><pre><code>&quot;😀&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-doublequote-unicode-surrogate-pair"><div class="name">string-inline-doublequote-unicode-surrogate-pair</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-unicode-surrogate-pair.cbor" data-case="test/cbor/string-inline-doublequote-unicode-surrogate-pair.cbor">test/cbor/string-inline-doublequote-unicode-surrogate-pair.cbor</a></div><pre><code>d😀</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-doublequote-unicode-surrogate-pair.diag" data-case="test/cbor/string-inline-doublequote-unicode-surrogate-pair.diag">test/cbor/string-inline-doublequote-unicode-surrogate-pair.diag</a></div><pre><code>&quot;😀&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-singlequote-basic"><div class="name">string-inline-singlequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-singlequote-basic.cbor" data-case="test/cbor/string-inline-singlequote-basic.cbor">test/cbor/string-inline-singlequote-basic.cbor</a></div><pre><code>x$Are you suggesting coconuts migrate?</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-singlequote-basic.diag" data-case="test/cbor/string-inline-singlequote-basic.diag">test/cbor/string-inline-singlequote-basic.diag</a></div><pre><code>&quot;Are you suggesting coconuts migrate?&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-inline-singlequote-doublequote"><div class="name">string-inline-singlequote-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-singlequote-doublequote.cbor" data-case="test/cbor/string-inline-singlequote-doublequote.cbor">test/cbor/string-inline-singlequote-doublequote.cbor</a></div><pre><code>x<span class="ctl" title="U+0018">␘</span>He said &quot;yay.&quot; and left.</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-inline-singlequote-doublequote.diag" data-case="test/cbor/string-inline-singlequote-doublequote.diag">test/cbor/string-inline-singlequote-doublequote.diag</a></div><pre><code>&quot;He said \&quot;yay.\&quot; and left.&quot;&#10;</code></pre>
</div>
<div class="case yay" id="cbor-string-multiline-concat"><div class="name">string-multiline-concat</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-multiline-concat.cbor" data-case="test/cbor/string-multiline-concat.cbor">test/cbor/string-multiline-concat.cbor</a></div><pre><code>a1 6a 63 6f 6e 66 65 73 73 69 6f 6e 78 1f 49 27&#10;6d 20 6e 6f 74 20 64 65 61 64 20 79 65 74 2e 20&#10;49 20 66 65 65 6c 20 68 61 70 70 79 21</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/string-multiline-concat.diag" data-case="test/cbor/string-multiline-concat.diag">test/cbor/string-multiline-concat.diag</a></div><pre><code>{&#10;  &quot;confession&quot;: &quot;I&#x27;m not dead yet. I feel happy!&quot;&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-symbol-empty"><div class="name">symbol-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-empty.cbor" data-case="test/cbor/symbol-empty.cbor">test/cbor/symbol-empty.cbor</a></div><pre><code>d9 01 18 60</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-empty.diag" data-case="test/cbor/symbol-empty.diag">test/cbor/symbol-empty.diag</a></div><pre><code>280(&quot;&quot;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-symbol-item-last-line"><div class="name">symbol-item-last-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-item-last-line.cbor" data-case="test/cbor/symbol-item-last-line.cbor">test/cbor/symbol-item-last-line.cbor</a></div><pre><code>82 01 d9 01 18 63 72 67 62</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-item-last-line.diag" data-case="test/cbor/symbol-item-last-line.diag">test/cbor/symbol-item-last-line.diag</a></div><pre><code>[1, 280(&quot;rgb&quot;)]&#10;</code></pre>
</div>
<div class="case yay" id="cbor-symbol-property"><div class="name">symbol-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-property.cbor" data-case="test/cbor/symbol-property.cbor">test/cbor/symbol-property.cbor</a></div><pre><code>a1 64 74 79 70 65 d9 01 18 64 6c 69 73 74</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-property.diag" data-case="test/cbor/symbol-property.diag">test/cbor/symbol-property.diag</a></div><pre><code>{&quot;type&quot;: 280(&quot;list&quot;)}&#10;</code></pre>
</div>
<div class="case yay" id="cbor-symbol-root"><div class="name">symbol-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-root.cbor" data-case="test/cbor/symbol-root.cbor">test/cbor/symbol-root.cbor</a></div><pre><code>d9 01 18 6b 6d 65 74 68 6f 64 2d 6e 61 6d 65</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/symbol-root.diag" data-case="test/cbor/symbol-root.diag">test/cbor/symbol-root.diag</a></div><pre><code>280(&quot;method-name&quot;)&#10;</code></pre>
</div>
<div class="case yay" id="cbor-undefined-root"><div class="name">undefined-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/undefined-root.cbor" data-case="test/cbor/undefined-root.cbor">test/cbor/undefined-root.cbor</a></div><pre><code>f7</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/undefined-root.diag" data-case="test/cbor/undefined-root.diag">test/cbor/undefined-root.diag</a></div><pre><code>undefined&#10;</code></pre>
</div>
<div class="case yay" id="cbor-whitespace-leading-lines"><div class="name">whitespace-leading-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/whitespace-leading-lines.cbor" data-case="test/cbor/whitespace-leading-lines.cbor">test/cbor/whitespace-leading-lines.cbor</a></div><pre><code>&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/cbor/whitespace-leading-lines.diag" data-case="test/cbor/whitespace-leading-lines.diag">test/cbor/whitespace-leading-lines.diag</a></div><pre><code>10&#10;</code></pre>
</div>
<h2 id="from-cbor">CBOR, to YAY</h2><p>CBOR read back as YAY, and the CBOR that has no YAY value.</p><p class="dim">22 cases in <code>test/from-cbor/</code>.</p>
<div class="case yay" id="from-cbor-array"><div class="name">array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/array.cbor" data-case="test/from-cbor/array.cbor">test/from-cbor/array.cbor</a></div><pre><code>83 01 02 03</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/array.diag" data-case="test/from-cbor/array.diag">test/from-cbor/array.diag</a></div><pre><code>[1, 2, 3]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/array.yay" data-case="test/from-cbor/array.yay">test/from-cbor/array.yay</a></div><pre><code>[1, 2, 3]&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-big-integers"><div class="name">big-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/big-integers.cbor" data-case="test/from-cbor/big-integers.cbor">test/from-cbor/big-integers.cbor</a></div><pre><code>a2 63 62 69 67 1b 8a c7 23 04 89 e7 ff ff 67 6e&#10;65 67 5f 62 69 67 3b 8a c7 23 04 89 e7 ff fe</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/big-integers.diag" data-case="test/from-cbor/big-integers.diag">test/from-cbor/big-integers.diag</a></div><pre><code>{&#10;  &quot;big&quot;: 9999999999999999999,&#10;  &quot;neg_big&quot;: -9999999999999999999&#10;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/big-integers.yay" data-case="test/from-cbor/big-integers.yay">test/from-cbor/big-integers.yay</a></div><pre><code>{big: 9999999999999999999, neg_big: -9999999999999999999}&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-bytes"><div class="name">bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/bytes.cbor" data-case="test/from-cbor/bytes.cbor">test/from-cbor/bytes.cbor</a></div><pre><code>Ehello</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/bytes.diag" data-case="test/from-cbor/bytes.diag">test/from-cbor/bytes.diag</a></div><pre><code>h&#x27;68656c6c6f&#x27;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/bytes.yay" data-case="test/from-cbor/bytes.yay">test/from-cbor/bytes.yay</a></div><pre><code>&lt;68656c6c6f&gt;&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-cbor-bignum-2-200"><div class="name">cbor-bignum-2-200</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-200.cbor" data-case="test/from-cbor/cbor-bignum-2-200.cbor">test/from-cbor/cbor-bignum-2-200.cbor</a></div><pre><code>c2 58 1a 01 00 00 00 00 00 00 00 00 00 00 00 00&#10;00 00 00 00 00 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-200.diag" data-case="test/from-cbor/cbor-bignum-2-200.diag">test/from-cbor/cbor-bignum-2-200.diag</a></div><pre><code>2(h&#x27;0100000000000000000000000000000000000000000000000000&#x27;)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-200.yay" data-case="test/from-cbor/cbor-bignum-2-200.yay">test/from-cbor/cbor-bignum-2-200.yay</a></div><pre><code>1606938044258990275541962092341162602522202993782792835301376&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-cbor-bignum-2-64"><div class="name">cbor-bignum-2-64</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-64.cbor" data-case="test/from-cbor/cbor-bignum-2-64.cbor">test/from-cbor/cbor-bignum-2-64.cbor</a></div><pre><code>c2 49 01 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-64.diag" data-case="test/from-cbor/cbor-bignum-2-64.diag">test/from-cbor/cbor-bignum-2-64.diag</a></div><pre><code>2(h&#x27;010000000000000000&#x27;)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-2-64.yay" data-case="test/from-cbor/cbor-bignum-2-64.yay">test/from-cbor/cbor-bignum-2-64.yay</a></div><pre><code>18446744073709551616&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-cbor-bignum-negative-2-200"><div class="name">cbor-bignum-negative-2-200</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-200.cbor" data-case="test/from-cbor/cbor-bignum-negative-2-200.cbor">test/from-cbor/cbor-bignum-negative-2-200.cbor</a></div><pre><code>c3 58 1a 01 00 00 00 00 00 00 00 00 00 00 00 00&#10;00 00 00 00 00 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-200.diag" data-case="test/from-cbor/cbor-bignum-negative-2-200.diag">test/from-cbor/cbor-bignum-negative-2-200.diag</a></div><pre><code>3(h&#x27;0100000000000000000000000000000000000000000000000000&#x27;)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-200.yay" data-case="test/from-cbor/cbor-bignum-negative-2-200.yay">test/from-cbor/cbor-bignum-negative-2-200.yay</a></div><pre><code>-1606938044258990275541962092341162602522202993782792835301377&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-cbor-bignum-negative-2-64"><div class="name">cbor-bignum-negative-2-64</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-64.cbor" data-case="test/from-cbor/cbor-bignum-negative-2-64.cbor">test/from-cbor/cbor-bignum-negative-2-64.cbor</a></div><pre><code>c3 49 01 00 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-64.diag" data-case="test/from-cbor/cbor-bignum-negative-2-64.diag">test/from-cbor/cbor-bignum-negative-2-64.diag</a></div><pre><code>3(h&#x27;010000000000000000&#x27;)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/cbor-bignum-negative-2-64.yay" data-case="test/from-cbor/cbor-bignum-negative-2-64.yay">test/from-cbor/cbor-bignum-negative-2-64.yay</a></div><pre><code>-18446744073709551617&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-empty-collections"><div class="name">empty-collections</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/empty-collections.cbor" data-case="test/from-cbor/empty-collections.cbor">test/from-cbor/empty-collections.cbor</a></div><pre><code>a2 6b 65 6d 70 74 79 5f 61 72 72 61 79 80 6c 65&#10;6d 70 74 79 5f 6f 62 6a 65 63 74 a0</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/empty-collections.diag" data-case="test/from-cbor/empty-collections.diag">test/from-cbor/empty-collections.diag</a></div><pre><code>{&#10;  &quot;empty_array&quot;: [],&#10;  &quot;empty_object&quot;: {}&#10;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/empty-collections.yay" data-case="test/from-cbor/empty-collections.yay">test/from-cbor/empty-collections.yay</a></div><pre><code>empty_array: []&#10;empty_object: {}&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-invalid-bignum-non-bytes"><div class="name">invalid-bignum-non-bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-bignum-non-bytes.cbor" data-case="test/from-cbor/invalid-bignum-non-bytes.cbor">test/from-cbor/invalid-bignum-non-bytes.cbor</a></div><pre><code>c2 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-bignum-non-bytes.error" data-case="test/from-cbor/invalid-bignum-non-bytes.error">test/from-cbor/invalid-bignum-non-bytes.error</a></div><pre><code>CBOR bignum tag 2 must contain a byte string&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-invalid-integer-key"><div class="name">invalid-integer-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-integer-key.cbor" data-case="test/from-cbor/invalid-integer-key.cbor">test/from-cbor/invalid-integer-key.cbor</a></div><pre><code>a1 01 02</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-integer-key.error" data-case="test/from-cbor/invalid-integer-key.error">test/from-cbor/invalid-integer-key.error</a></div><pre><code>test/from-cbor/invalid-integer-key.cbor: CBOR map key must be a text string, got: Integer(Integer(1))&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-invalid-tag"><div class="name">invalid-tag</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-tag.cbor" data-case="test/from-cbor/invalid-tag.cbor">test/from-cbor/invalid-tag.cbor</a></div><pre><code>c1 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-tag.error" data-case="test/from-cbor/invalid-tag.error">test/from-cbor/invalid-tag.error</a></div><pre><code>test/from-cbor/invalid-tag.cbor: CBOR tagged value (tag 1) has no YAY equivalent&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-invalid-truncated"><div class="name">invalid-truncated</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-truncated.cbor" data-case="test/from-cbor/invalid-truncated.cbor">test/from-cbor/invalid-truncated.cbor</a></div><pre><code>a2 61 61</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/invalid-truncated.error" data-case="test/from-cbor/invalid-truncated.error">test/from-cbor/invalid-truncated.error</a></div><pre><code>test/from-cbor/invalid-truncated.cbor: CBOR decode error: Io(Error { kind: UnexpectedEof, message: &quot;failed to fill whole buffer&quot; })&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-nested"><div class="name">nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/nested.cbor" data-case="test/from-cbor/nested.cbor">test/from-cbor/nested.cbor</a></div><pre><code>a1 66 73 65 72 76 65 72 a3 64 68 6f 73 74 69 6c&#10;6f 63 61 6c 68 6f 73 74 64 70 6f 72 74 19 1f 90&#10;64 74 61 67 73 82 63 77 65 62 63 61 70 69</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/nested.diag" data-case="test/from-cbor/nested.diag">test/from-cbor/nested.diag</a></div><pre><code>{&#10;  &quot;server&quot;: {&#10;    &quot;host&quot;: &quot;localhost&quot;,&#10;    &quot;port&quot;: 8080,&#10;    &quot;tags&quot;: [&quot;web&quot;, &quot;api&quot;]&#10;  }&#10;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/nested.yay" data-case="test/from-cbor/nested.yay">test/from-cbor/nested.yay</a></div><pre><code>server:&#10;  host: &quot;localhost&quot;&#10;  port: 8080&#10;  tags: [&quot;web&quot;, &quot;api&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-scalars"><div class="name">scalars</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/scalars.cbor" data-case="test/from-cbor/scalars.cbor">test/from-cbor/scalars.cbor</a></div><pre><code>a6 6a 62 6f 6f 6c 5f 66 61 6c 73 65 f4 69 62 6f&#10;6f 6c 5f 74 72 75 65 f5 65 66 6c 6f 61 74 fb 40&#10;09 1e b8 51 eb 85 1f 67 69 6e 74 65 67 65 72 18&#10;2a 68 6e 75 6c 6c 5f 76 61 6c f6 66 73 74 72 69&#10;6e 67 65 68 65 6c 6c 6f</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/scalars.diag" data-case="test/from-cbor/scalars.diag">test/from-cbor/scalars.diag</a></div><pre><code>{&#10;  &quot;bool_false&quot;: false,&#10;  &quot;bool_true&quot;: true,&#10;  &quot;float&quot;: 3.14,&#10;  &quot;integer&quot;: 42,&#10;  &quot;null_val&quot;: null,&#10;  &quot;string&quot;: &quot;hello&quot;&#10;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/scalars.yay" data-case="test/from-cbor/scalars.yay">test/from-cbor/scalars.yay</a></div><pre><code>bool_false: false&#10;bool_true: true&#10;float: 3.14&#10;integer: 42&#10;null_val: null&#10;string: &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-special-floats"><div class="name">special-floats</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/special-floats.cbor" data-case="test/from-cbor/special-floats.cbor">test/from-cbor/special-floats.cbor</a></div><pre><code>a4 63 69 6e 66 fb 7f f0 00 00 00 00 00 00 63 6e&#10;61 6e fb 7f f8 00 00 00 00 00 00 67 6e 65 67 5f&#10;69 6e 66 fb ff f0 00 00 00 00 00 00 68 6e 65 67&#10;5f 7a 65 72 6f fb 80 00 00 00 00 00 00 00</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/special-floats.diag" data-case="test/from-cbor/special-floats.diag">test/from-cbor/special-floats.diag</a></div><pre><code>{&#10;  &quot;inf&quot;: Infinity,&#10;  &quot;nan&quot;: NaN,&#10;  &quot;neg_inf&quot;: -Infinity,&#10;  &quot;neg_zero&quot;: -0.0&#10;}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/special-floats.yay" data-case="test/from-cbor/special-floats.yay">test/from-cbor/special-floats.yay</a></div><pre><code>inf: infinity&#10;nan: nan&#10;neg_inf: -infinity&#10;neg_zero: -0.0&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-symbol"><div class="name">symbol</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol.cbor" data-case="test/from-cbor/symbol.cbor">test/from-cbor/symbol.cbor</a></div><pre><code>d9 01 18 6b 6d 65 74 68 6f 64 2d 6e 61 6d 65</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol.diag" data-case="test/from-cbor/symbol.diag">test/from-cbor/symbol.diag</a></div><pre><code>280(&quot;method-name&quot;)&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol.yay" data-case="test/from-cbor/symbol.yay">test/from-cbor/symbol.yay</a></div><pre><code>(method-name)&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-symbol-array-null-name"><div class="name">symbol-array-null-name</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-null-name.cbor" data-case="test/from-cbor/symbol-array-null-name.cbor">test/from-cbor/symbol-array-null-name.cbor</a></div><pre><code>d9 01 18 82 f6 61 61</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-null-name.error" data-case="test/from-cbor/symbol-array-null-name.error">test/from-cbor/symbol-array-null-name.error</a></div><pre><code>test/from-cbor/symbol-array-null-name.cbor: CBOR tag 280 over an array names an uninterned or packaged symbol; YAY symbols are interned by name&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-symbol-array-one"><div class="name">symbol-array-one</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-one.cbor" data-case="test/from-cbor/symbol-array-one.cbor">test/from-cbor/symbol-array-one.cbor</a></div><pre><code>d9 01 18 81 61 61</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-one.error" data-case="test/from-cbor/symbol-array-one.error">test/from-cbor/symbol-array-one.error</a></div><pre><code>test/from-cbor/symbol-array-one.cbor: CBOR tag 280 over an array names an uninterned or packaged symbol; YAY symbols are interned by name&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-symbol-array-package"><div class="name">symbol-array-package</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-package.cbor" data-case="test/from-cbor/symbol-array-package.cbor">test/from-cbor/symbol-array-package.cbor</a></div><pre><code>d9 01 18 82 63 70 6b 67 61 61</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-array-package.error" data-case="test/from-cbor/symbol-array-package.error">test/from-cbor/symbol-array-package.error</a></div><pre><code>test/from-cbor/symbol-array-package.cbor: CBOR tag 280 over an array names an uninterned or packaged symbol; YAY symbols are interned by name&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-symbol-integer"><div class="name">symbol-integer</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-integer.cbor" data-case="test/from-cbor/symbol-integer.cbor">test/from-cbor/symbol-integer.cbor</a></div><pre><code>d9 01 18 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-integer.error" data-case="test/from-cbor/symbol-integer.error">test/from-cbor/symbol-integer.error</a></div><pre><code>test/from-cbor/symbol-integer.cbor: CBOR tag 280 needs a text string&#10;</code></pre>
</div>
<div class="case nay" id="from-cbor-symbol-map-key"><div class="name">symbol-map-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-map-key.cbor" data-case="test/from-cbor/symbol-map-key.cbor">test/from-cbor/symbol-map-key.cbor</a></div><pre><code>a1 d9 01 18 61 61 01</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/symbol-map-key.error" data-case="test/from-cbor/symbol-map-key.error">test/from-cbor/symbol-map-key.error</a></div><pre><code>test/from-cbor/symbol-map-key.cbor: CBOR map key must be a text string, got: Tag(280, Text(&quot;a&quot;))&#10;</code></pre>
</div>
<div class="case yay" id="from-cbor-undefined"><div class="name">undefined</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/undefined.cbor" data-case="test/from-cbor/undefined.cbor">test/from-cbor/undefined.cbor</a></div><pre><code>f7</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/undefined.diag" data-case="test/from-cbor/undefined.diag">test/from-cbor/undefined.diag</a></div><pre><code>undefined&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-cbor/undefined.yay" data-case="test/from-cbor/undefined.yay">test/from-cbor/undefined.yay</a></div><pre><code>undefined&#10;</code></pre>
</div>
<h2 id="json">JSON</h2><p>JSON read as YAY. A JSON number with a fraction or exponent is a float; the rest are integers.</p><p class="dim">3 cases in <code>test/json/</code>.</p>
<div class="case yay" id="json-number-float-avogadro"><div class="name">number-float-avogadro</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/json/number-float-avogadro.json" data-case="test/json/number-float-avogadro.json">test/json/number-float-avogadro.json</a></div><pre><code>602200000000000000000000&#10;</code></pre>
</div>
<div class="case yay" id="json-number-float-exponent"><div class="name">number-float-exponent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/json/number-float-exponent.json" data-case="test/json/number-float-exponent.json">test/json/number-float-exponent.json</a></div><pre><code>{&#10;  &quot;leading-dot&quot;: 50,&#10;  &quot;negative-exp&quot;: 0.0000314,&#10;  &quot;no-decimal&quot;: 600000000000000000000000,&#10;  &quot;positive-exp&quot;: 271000000,&#10;  &quot;scientific&quot;: 15000000000&#10;}&#10;</code></pre>
</div>
<div class="case yay" id="json-string-multiline-concat"><div class="name">string-multiline-concat</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/json/string-multiline-concat.json" data-case="test/json/string-multiline-concat.json">test/json/string-multiline-concat.json</a></div><pre><code>{&#10;  &quot;confession&quot;: &quot;I&#x27;m not dead yet. I feel happy!&quot;&#10;}&#10;</code></pre>
</div>
<h2 id="yaml">YAML, from YAY</h2><p>Each corpus value written as YAML.</p><p class="dim">130 cases in <code>test/yaml/</code>.</p>
<div class="case yay" id="yaml-array-inline-apostrophe"><div class="name">array-inline-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-apostrophe.yaml" data-case="test/yaml/array-inline-apostrophe.yaml">test/yaml/array-inline-apostrophe.yaml</a></div><pre><code>- I&#x27;m getting better!&#10;- No you&#x27;re not.&#10;- I feel happy!&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-bytearray"><div class="name">array-inline-bytearray</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-bytearray.yaml" data-case="test/yaml/array-inline-bytearray.yaml">test/yaml/array-inline-bytearray.yaml</a></div><pre><code>- !binary sLU=&#10;- !binary yv4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-doublequote"><div class="name">array-inline-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-doublequote.yaml" data-case="test/yaml/array-inline-doublequote.yaml">test/yaml/array-inline-doublequote.yaml</a></div><pre><code>- And there was much rejoicing.&#10;- yay.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-doublequote-escapes"><div class="name">array-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-doublequote-escapes.yaml" data-case="test/yaml/array-inline-doublequote-escapes.yaml">test/yaml/array-inline-doublequote-escapes.yaml</a></div><pre><code>- say &quot;hi&quot;&#10;- x&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-integers"><div class="name">array-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-integers.yaml" data-case="test/yaml/array-inline-integers.yaml">test/yaml/array-inline-integers.yaml</a></div><pre><code>- 42&#10;- 404&#10;- 418&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-nested"><div class="name">array-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-nested.yaml" data-case="test/yaml/array-inline-nested.yaml">test/yaml/array-inline-nested.yaml</a></div><pre><code>- - I feel happy!&#10;  - yay.&#10;- - And there was much rejoicing.&#10;  - yay.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-inline-singlequote"><div class="name">array-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-inline-singlequote.yaml" data-case="test/yaml/array-inline-singlequote.yaml">test/yaml/array-inline-singlequote.yaml</a></div><pre><code>- a&#10;- b&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline"><div class="name">array-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline.yaml" data-case="test/yaml/array-multiline.yaml">test/yaml/array-multiline.yaml</a></div><pre><code>- 5&#10;- 3&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline-named"><div class="name">array-multiline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline-named.yaml" data-case="test/yaml/array-multiline-named.yaml">test/yaml/array-multiline-named.yaml</a></div><pre><code>complaints:&#10;- I didn&#x27;t vote for you.&#10;- Help, help, I&#x27;m being repressed!&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline-nested"><div class="name">array-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline-nested.yaml" data-case="test/yaml/array-multiline-nested.yaml">test/yaml/array-multiline-nested.yaml</a></div><pre><code>- - a&#10;  - b&#10;- - 1&#10;  - 2&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline-nested-multiline-object"><div class="name">array-multiline-nested-multiline-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline-nested-multiline-object.yaml" data-case="test/yaml/array-multiline-nested-multiline-object.yaml">test/yaml/array-multiline-nested-multiline-object.yaml</a></div><pre><code>- x: 10&#10;  y: 20&#10;- x: 30&#10;  y: 40&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline-object-items-at-key-indent"><div class="name">array-multiline-object-items-at-key-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline-object-items-at-key-indent.yaml" data-case="test/yaml/array-multiline-object-items-at-key-indent.yaml">test/yaml/array-multiline-object-items-at-key-indent.yaml</a></div><pre><code>items:&#10;- a: 1&#10;  b: 2&#10;- body: |&#10;    First.&#10;&#10;    Second.&#10;  title: a&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-array-multiline-triple-nested"><div class="name">array-multiline-triple-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/array-multiline-triple-nested.yaml" data-case="test/yaml/array-multiline-triple-nested.yaml">test/yaml/array-multiline-triple-nested.yaml</a></div><pre><code>- - - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-at-a-glance"><div class="name">at-a-glance</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/at-a-glance.yaml" data-case="test/yaml/at-a-glance.yaml">test/yaml/at-a-glance.yaml</a></div><pre><code>and-objects-too:&#10;  from-their-floating-friends: 6.283185307179586&#10;  integers-are-distinct: 42&#10;arrays:&#10;- may&#10;- have&#10;- many&#10;- values&#10;block:&#10;  array:&#10;  - But&#10;  - this&#10;  - one&#x27;s&#10;  bytes: !binary sLXA//76yt4=&#10;  object:&#10;    mine: null&#10;  string: |&#10;    This is a string.&#10;    There are many like it.&#10;concatenated: I&#x27;m not dead yet. I feel happy!&#10;inline:&#10;  array:&#10;  - .inf&#10;  - -.inf&#10;  - .nan&#10;  bytes: !binary 8z36zg==&#10;  object:&#10;    bigint: 1&#10;    float64: 2.0&#10;  string: is concise&#10;name with spaces: works too&#10;roses-are-red: true&#10;unicode-code-point: 😀&#10;violets-are-blue: false&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bigint-one"><div class="name">bigint-one</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bigint-one.yaml" data-case="test/yaml/bigint-one.yaml">test/yaml/bigint-one.yaml</a></div><pre><code>1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-boolean-false"><div class="name">boolean-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/boolean-false.yaml" data-case="test/yaml/boolean-false.yaml">test/yaml/boolean-false.yaml</a></div><pre><code>false&#10;</code></pre>
</div>
<div class="case yay" id="yaml-boolean-true"><div class="name">boolean-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/boolean-true.yaml" data-case="test/yaml/boolean-true.yaml">test/yaml/boolean-true.yaml</a></div><pre><code>true&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-basic"><div class="name">bytearray-block-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-basic.yaml" data-case="test/yaml/bytearray-block-basic.yaml">test/yaml/bytearray-block-basic.yaml</a></div><pre><code>!binary sLXA/w==&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-comment-only"><div class="name">bytearray-block-comment-only</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-comment-only.yaml" data-case="test/yaml/bytearray-block-comment-only.yaml">test/yaml/bytearray-block-comment-only.yaml</a></div><pre><code>!binary sLXA/w==&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-deeply-nested"><div class="name">bytearray-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-deeply-nested.yaml" data-case="test/yaml/bytearray-block-deeply-nested.yaml">test/yaml/bytearray-block-deeply-nested.yaml</a></div><pre><code>level1:&#10;  level2:&#10;    data: !binary sLXA/w==&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-hex-and-comment"><div class="name">bytearray-block-hex-and-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-hex-and-comment.yaml" data-case="test/yaml/bytearray-block-hex-and-comment.yaml">test/yaml/bytearray-block-hex-and-comment.yaml</a></div><pre><code>!binary sLXA/w==&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-nested-property"><div class="name">bytearray-block-nested-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-nested-property.yaml" data-case="test/yaml/bytearray-block-nested-property.yaml">test/yaml/bytearray-block-nested-property.yaml</a></div><pre><code>outer:&#10;  data: !binary sLXA/+76yt4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-property"><div class="name">bytearray-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-property.yaml" data-case="test/yaml/bytearray-block-property.yaml">test/yaml/bytearray-block-property.yaml</a></div><pre><code>data: !binary sLXA/+76yt4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-block-property-comment"><div class="name">bytearray-block-property-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-block-property-comment.yaml" data-case="test/yaml/bytearray-block-property-comment.yaml">test/yaml/bytearray-block-property-comment.yaml</a></div><pre><code>data: !binary sLXA/w==&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-in-array"><div class="name">bytearray-in-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-in-array.yaml" data-case="test/yaml/bytearray-in-array.yaml">test/yaml/bytearray-in-array.yaml</a></div><pre><code>- !binary sLU=&#10;- !binary yv4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-in-object"><div class="name">bytearray-in-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-in-object.yaml" data-case="test/yaml/bytearray-in-object.yaml">test/yaml/bytearray-in-object.yaml</a></div><pre><code>a: !binary sLU=&#10;b: !binary yv4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-inline-empty"><div class="name">bytearray-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-inline-empty.yaml" data-case="test/yaml/bytearray-inline-empty.yaml">test/yaml/bytearray-inline-empty.yaml</a></div><pre><code>!binary &#x27;&#x27;&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-inline-even"><div class="name">bytearray-inline-even</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-inline-even.yaml" data-case="test/yaml/bytearray-inline-even.yaml">test/yaml/bytearray-inline-even.yaml</a></div><pre><code>!binary sLXA/+76yt4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-bytearray-inline-named"><div class="name">bytearray-inline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/bytearray-inline-named.yaml" data-case="test/yaml/bytearray-inline-named.yaml">test/yaml/bytearray-inline-named.yaml</a></div><pre><code>data: !binary sLXA/+76yt4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-integer-big"><div class="name">integer-big</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/integer-big.yaml" data-case="test/yaml/integer-big.yaml">test/yaml/integer-big.yaml</a></div><pre><code>8675309&#10;</code></pre>
</div>
<div class="case yay" id="yaml-integer-big-basic"><div class="name">integer-big-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/integer-big-basic.yaml" data-case="test/yaml/integer-big-basic.yaml">test/yaml/integer-big-basic.yaml</a></div><pre><code>42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-integer-big-negative"><div class="name">integer-big-negative</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/integer-big-negative.yaml" data-case="test/yaml/integer-big-negative.yaml">test/yaml/integer-big-negative.yaml</a></div><pre><code>-42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-mixed-depth-nesting-1"><div class="name">mixed-depth-nesting-1</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/mixed-depth-nesting-1.yaml" data-case="test/yaml/mixed-depth-nesting-1.yaml">test/yaml/mixed-depth-nesting-1.yaml</a></div><pre><code>root:&#10;  a:&#10;  - 1&#10;  - 2&#10;  b:&#10;    c:&#10;    - 3&#10;    d: 4&#10;</code></pre>
</div>
<div class="case yay" id="yaml-mixed-depth-nesting-2"><div class="name">mixed-depth-nesting-2</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/mixed-depth-nesting-2.yaml" data-case="test/yaml/mixed-depth-nesting-2.yaml">test/yaml/mixed-depth-nesting-2.yaml</a></div><pre><code>- a:&#10;    b:&#10;    - 1&#10;    - 2&#10;  c: 3&#10;- - d&#10;  - e:&#10;      f: 4&#10;</code></pre>
</div>
<div class="case yay" id="yaml-mixed-depth-nesting-3"><div class="name">mixed-depth-nesting-3</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/mixed-depth-nesting-3.yaml" data-case="test/yaml/mixed-depth-nesting-3.yaml">test/yaml/mixed-depth-nesting-3.yaml</a></div><pre><code>top:&#10;  list:&#10;  - bytes: !binary sLU=&#10;    tag: x&#10;  - more:&#10;      inner: !binary Dw8=&#10;  solo: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-bytes"><div class="name">nesting-L0-bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-bytes.yaml" data-case="test/yaml/nesting-L0-bytes.yaml">test/yaml/nesting-L0-bytes.yaml</a></div><pre><code>!binary sLU=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-false"><div class="name">nesting-L0-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-false.yaml" data-case="test/yaml/nesting-L0-false.yaml">test/yaml/nesting-L0-false.yaml</a></div><pre><code>false&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-float"><div class="name">nesting-L0-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-float.yaml" data-case="test/yaml/nesting-L0-float.yaml">test/yaml/nesting-L0-float.yaml</a></div><pre><code>3.14&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-int"><div class="name">nesting-L0-int</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-int.yaml" data-case="test/yaml/nesting-L0-int.yaml">test/yaml/nesting-L0-int.yaml</a></div><pre><code>42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-null"><div class="name">nesting-L0-null</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-null.yaml" data-case="test/yaml/nesting-L0-null.yaml">test/yaml/nesting-L0-null.yaml</a></div><pre><code>null&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-strdq"><div class="name">nesting-L0-strdq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-strdq.yaml" data-case="test/yaml/nesting-L0-strdq.yaml">test/yaml/nesting-L0-strdq.yaml</a></div><pre><code>hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-strsq"><div class="name">nesting-L0-strsq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-strsq.yaml" data-case="test/yaml/nesting-L0-strsq.yaml">test/yaml/nesting-L0-strsq.yaml</a></div><pre><code>world&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L0-true"><div class="name">nesting-L0-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L0-true.yaml" data-case="test/yaml/nesting-L0-true.yaml">test/yaml/nesting-L0-true.yaml</a></div><pre><code>true&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-arr-inline"><div class="name">nesting-L1-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-arr-inline.yaml" data-case="test/yaml/nesting-L1-arr-inline.yaml">test/yaml/nesting-L1-arr-inline.yaml</a></div><pre><code>- 42&#10;- hello&#10;- !binary sLU=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-arr-multi"><div class="name">nesting-L1-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-arr-multi.yaml" data-case="test/yaml/nesting-L1-arr-multi.yaml">test/yaml/nesting-L1-arr-multi.yaml</a></div><pre><code>- 42&#10;- hello&#10;- !binary sLU=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-empty-arr"><div class="name">nesting-L1-empty-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-empty-arr.yaml" data-case="test/yaml/nesting-L1-empty-arr.yaml">test/yaml/nesting-L1-empty-arr.yaml</a></div><pre><code>[]&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-empty-obj"><div class="name">nesting-L1-empty-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-empty-obj.yaml" data-case="test/yaml/nesting-L1-empty-obj.yaml">test/yaml/nesting-L1-empty-obj.yaml</a></div><pre><code>{}&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-named-arr"><div class="name">nesting-L1-named-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-named-arr.yaml" data-case="test/yaml/nesting-L1-named-arr.yaml">test/yaml/nesting-L1-named-arr.yaml</a></div><pre><code>a:&#10;- 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-obj-inline"><div class="name">nesting-L1-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-obj-inline.yaml" data-case="test/yaml/nesting-L1-obj-inline.yaml">test/yaml/nesting-L1-obj-inline.yaml</a></div><pre><code>a: 42&#10;b: hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L1-obj-multi"><div class="name">nesting-L1-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L1-obj-multi.yaml" data-case="test/yaml/nesting-L1-obj-multi.yaml">test/yaml/nesting-L1-obj-multi.yaml</a></div><pre><code>a: 42&#10;b: hello&#10;c: !binary sLU=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-arr-in-arr-inline"><div class="name">nesting-L2-arr-in-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-arr-in-arr-inline.yaml" data-case="test/yaml/nesting-L2-arr-in-arr-inline.yaml">test/yaml/nesting-L2-arr-in-arr-inline.yaml</a></div><pre><code>- - 42&#10;  - 42&#10;- - hello&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-arr-in-arr-multi"><div class="name">nesting-L2-arr-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-arr-in-arr-multi.yaml" data-case="test/yaml/nesting-L2-arr-in-arr-multi.yaml">test/yaml/nesting-L2-arr-in-arr-multi.yaml</a></div><pre><code>- - 42&#10;  - 42&#10;- - hello&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-arr-in-obj-inline"><div class="name">nesting-L2-arr-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-arr-in-obj-inline.yaml" data-case="test/yaml/nesting-L2-arr-in-obj-inline.yaml">test/yaml/nesting-L2-arr-in-obj-inline.yaml</a></div><pre><code>a:&#10;- 42&#10;- 42&#10;b:&#10;- hello&#10;- hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-arr-in-obj-multi"><div class="name">nesting-L2-arr-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-arr-in-obj-multi.yaml" data-case="test/yaml/nesting-L2-arr-in-obj-multi.yaml">test/yaml/nesting-L2-arr-in-obj-multi.yaml</a></div><pre><code>items:&#10;- 42&#10;- hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-blockbytes-in-obj"><div class="name">nesting-L2-blockbytes-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-blockbytes-in-obj.yaml" data-case="test/yaml/nesting-L2-blockbytes-in-obj.yaml">test/yaml/nesting-L2-blockbytes-in-obj.yaml</a></div><pre><code>data: !binary sLU=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-blockstr-in-obj"><div class="name">nesting-L2-blockstr-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-blockstr-in-obj.yaml" data-case="test/yaml/nesting-L2-blockstr-in-obj.yaml">test/yaml/nesting-L2-blockstr-in-obj.yaml</a></div><pre><code>message: |&#10;  Hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-empty-nested"><div class="name">nesting-L2-empty-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-empty-nested.yaml" data-case="test/yaml/nesting-L2-empty-nested.yaml">test/yaml/nesting-L2-empty-nested.yaml</a></div><pre><code>a: {}&#10;b: []&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-obj-in-arr-multi"><div class="name">nesting-L2-obj-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-obj-in-arr-multi.yaml" data-case="test/yaml/nesting-L2-obj-in-arr-multi.yaml">test/yaml/nesting-L2-obj-in-arr-multi.yaml</a></div><pre><code>- a: 42&#10;  b: hello&#10;- c: 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-obj-in-obj-inline"><div class="name">nesting-L2-obj-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-obj-in-obj-inline.yaml" data-case="test/yaml/nesting-L2-obj-in-obj-inline.yaml">test/yaml/nesting-L2-obj-in-obj-inline.yaml</a></div><pre><code>a:&#10;  x: 42&#10;b:&#10;  y: hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L2-obj-in-obj-multi"><div class="name">nesting-L2-obj-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L2-obj-in-obj-multi.yaml" data-case="test/yaml/nesting-L2-obj-in-obj-multi.yaml">test/yaml/nesting-L2-obj-in-obj-multi.yaml</a></div><pre><code>a:&#10;  x: 42&#10;  y: hello&#10;b:&#10;  z: 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-arr-arr-arr"><div class="name">nesting-L3-arr-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-arr-arr-arr.yaml" data-case="test/yaml/nesting-L3-arr-arr-arr.yaml">test/yaml/nesting-L3-arr-arr-arr.yaml</a></div><pre><code>- - - 42&#10;    - 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-arr-arr-arr-inline"><div class="name">nesting-L3-arr-arr-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-arr-arr-arr-inline.yaml" data-case="test/yaml/nesting-L3-arr-arr-arr-inline.yaml">test/yaml/nesting-L3-arr-arr-arr-inline.yaml</a></div><pre><code>- - - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-arr-arr-obj"><div class="name">nesting-L3-arr-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-arr-arr-obj.yaml" data-case="test/yaml/nesting-L3-arr-arr-obj.yaml">test/yaml/nesting-L3-arr-arr-obj.yaml</a></div><pre><code>- - a: 42&#10;    b: hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-arr-obj-arr"><div class="name">nesting-L3-arr-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-arr-obj-arr.yaml" data-case="test/yaml/nesting-L3-arr-obj-arr.yaml">test/yaml/nesting-L3-arr-obj-arr.yaml</a></div><pre><code>- data:&#10;  - 42&#10;  - 42&#10;- data:&#10;  - hello&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-arr-obj-obj"><div class="name">nesting-L3-arr-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-arr-obj-obj.yaml" data-case="test/yaml/nesting-L3-arr-obj-obj.yaml">test/yaml/nesting-L3-arr-obj-obj.yaml</a></div><pre><code>- nested:&#10;    deep: 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-blockbytes-nested"><div class="name">nesting-L3-blockbytes-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-blockbytes-nested.yaml" data-case="test/yaml/nesting-L3-blockbytes-nested.yaml">test/yaml/nesting-L3-blockbytes-nested.yaml</a></div><pre><code>outer:&#10;  inner:&#10;    data: !binary yv4=&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-blockstr-nested"><div class="name">nesting-L3-blockstr-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-blockstr-nested.yaml" data-case="test/yaml/nesting-L3-blockstr-nested.yaml">test/yaml/nesting-L3-blockstr-nested.yaml</a></div><pre><code>outer:&#10;  inner:&#10;    text: |&#10;      Deep&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-mixed-inline-in-multi"><div class="name">nesting-L3-mixed-inline-in-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-mixed-inline-in-multi.yaml" data-case="test/yaml/nesting-L3-mixed-inline-in-multi.yaml">test/yaml/nesting-L3-mixed-inline-in-multi.yaml</a></div><pre><code>items:&#10;- - 42&#10;  - 42&#10;- - hello&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-obj-arr-arr"><div class="name">nesting-L3-obj-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-obj-arr-arr.yaml" data-case="test/yaml/nesting-L3-obj-arr-arr.yaml">test/yaml/nesting-L3-obj-arr-arr.yaml</a></div><pre><code>matrix:&#10;- - 42&#10;  - 42&#10;- - hello&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-obj-arr-obj"><div class="name">nesting-L3-obj-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-obj-arr-obj.yaml" data-case="test/yaml/nesting-L3-obj-arr-obj.yaml">test/yaml/nesting-L3-obj-arr-obj.yaml</a></div><pre><code>items:&#10;- name: hello&#10;  value: 42&#10;- name: hello&#10;  value: 42&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-obj-obj-arr"><div class="name">nesting-L3-obj-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-obj-obj-arr.yaml" data-case="test/yaml/nesting-L3-obj-obj-arr.yaml">test/yaml/nesting-L3-obj-obj-arr.yaml</a></div><pre><code>outer:&#10;  inner:&#10;  - 42&#10;  - hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-nesting-L3-obj-obj-obj"><div class="name">nesting-L3-obj-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/nesting-L3-obj-obj-obj.yaml" data-case="test/yaml/nesting-L3-obj-obj-obj.yaml">test/yaml/nesting-L3-obj-obj-obj.yaml</a></div><pre><code>a:&#10;  b:&#10;    c: 42&#10;    d: hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-null-literal"><div class="name">null-literal</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/null-literal.yaml" data-case="test/yaml/null-literal.yaml">test/yaml/null-literal.yaml</a></div><pre><code>null&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float"><div class="name">number-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float.yaml" data-case="test/yaml/number-float.yaml">test/yaml/number-float.yaml</a></div><pre><code>6.283185307179586&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-avogadro"><div class="name">number-float-avogadro</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-avogadro.yaml" data-case="test/yaml/number-float-avogadro.yaml">test/yaml/number-float-avogadro.yaml</a></div><pre><code>6.022e23&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-exponent"><div class="name">number-float-exponent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-exponent.yaml" data-case="test/yaml/number-float-exponent.yaml">test/yaml/number-float-exponent.yaml</a></div><pre><code>leading-dot: 50.0&#10;negative-exp: 0.0000314&#10;no-decimal: 6e23&#10;positive-exp: 271000000.0&#10;scientific: 15000000000.0&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-grouped"><div class="name">number-float-grouped</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-grouped.yaml" data-case="test/yaml/number-float-grouped.yaml">test/yaml/number-float-grouped.yaml</a></div><pre><code>6.283185307179586&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-infinity"><div class="name">number-float-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-infinity.yaml" data-case="test/yaml/number-float-infinity.yaml">test/yaml/number-float-infinity.yaml</a></div><pre><code>.inf&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-leading-dot"><div class="name">number-float-leading-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-leading-dot.yaml" data-case="test/yaml/number-float-leading-dot.yaml">test/yaml/number-float-leading-dot.yaml</a></div><pre><code>0.5&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-nan"><div class="name">number-float-nan</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-nan.yaml" data-case="test/yaml/number-float-nan.yaml">test/yaml/number-float-nan.yaml</a></div><pre><code>.nan&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-negative-infinity"><div class="name">number-float-negative-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-negative-infinity.yaml" data-case="test/yaml/number-float-negative-infinity.yaml">test/yaml/number-float-negative-infinity.yaml</a></div><pre><code>-.inf&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-negative-zero"><div class="name">number-float-negative-zero</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-negative-zero.yaml" data-case="test/yaml/number-float-negative-zero.yaml">test/yaml/number-float-negative-zero.yaml</a></div><pre><code>-0.0&#10;</code></pre>
</div>
<div class="case yay" id="yaml-number-float-trailing-dot"><div class="name">number-float-trailing-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/number-float-trailing-dot.yaml" data-case="test/yaml/number-float-trailing-dot.yaml">test/yaml/number-float-trailing-dot.yaml</a></div><pre><code>1.0&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-deeply-nested-empty"><div class="name">object-deeply-nested-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-deeply-nested-empty.yaml" data-case="test/yaml/object-deeply-nested-empty.yaml">test/yaml/object-deeply-nested-empty.yaml</a></div><pre><code>level1:&#10;  level2:&#10;    level3: {}&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-doublequote-key"><div class="name">object-inline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-doublequote-key.yaml" data-case="test/yaml/object-inline-doublequote-key.yaml">test/yaml/object-inline-doublequote-key.yaml</a></div><pre><code>&#x27;*&#x27;: 1.0&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-empty"><div class="name">object-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-empty.yaml" data-case="test/yaml/object-inline-empty.yaml">test/yaml/object-inline-empty.yaml</a></div><pre><code>empty: {}&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-integers"><div class="name">object-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-integers.yaml" data-case="test/yaml/object-inline-integers.yaml">test/yaml/object-inline-integers.yaml</a></div><pre><code>answer: 42&#10;error: 404&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-mixed"><div class="name">object-inline-mixed</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-mixed.yaml" data-case="test/yaml/object-inline-mixed.yaml">test/yaml/object-inline-mixed.yaml</a></div><pre><code>mood: depressed&#10;name: Marvin&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-nested"><div class="name">object-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-nested.yaml" data-case="test/yaml/object-inline-nested.yaml">test/yaml/object-inline-nested.yaml</a></div><pre><code>air:&#10;- canned&#10;- Perri-Air&#10;luggage:&#10;  combination: 12345&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-inline-singlequote"><div class="name">object-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-inline-singlequote.yaml" data-case="test/yaml/object-inline-singlequote.yaml">test/yaml/object-inline-singlequote.yaml</a></div><pre><code>&#x27;*&#x27;: 1.0&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-multiline"><div class="name">object-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-multiline.yaml" data-case="test/yaml/object-multiline.yaml">test/yaml/object-multiline.yaml</a></div><pre><code>answer: 42&#10;error: 404&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-multiline-doublequote-key"><div class="name">object-multiline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-multiline-doublequote-key.yaml" data-case="test/yaml/object-multiline-doublequote-key.yaml">test/yaml/object-multiline-doublequote-key.yaml</a></div><pre><code>key name: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-multiline-nested"><div class="name">object-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-multiline-nested.yaml" data-case="test/yaml/object-multiline-nested.yaml">test/yaml/object-multiline-nested.yaml</a></div><pre><code>parrot:&#10;  plumage: beautiful&#10;  status: pining for the fjords&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-multiline-singlequote-key"><div class="name">object-multiline-singlequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-multiline-singlequote-key.yaml" data-case="test/yaml/object-multiline-singlequote-key.yaml">test/yaml/object-multiline-singlequote-key.yaml</a></div><pre><code>key-name: 2&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-nested-empty-inline"><div class="name">object-nested-empty-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-nested-empty-inline.yaml" data-case="test/yaml/object-nested-empty-inline.yaml">test/yaml/object-nested-empty-inline.yaml</a></div><pre><code>outer:&#10;  inner: {}&#10;</code></pre>
</div>
<div class="case yay" id="yaml-object-nested-empty-property"><div class="name">object-nested-empty-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/object-nested-empty-property.yaml" data-case="test/yaml/object-nested-empty-property.yaml">test/yaml/object-nested-empty-property.yaml</a></div><pre><code>outer:&#10;  inner: {}&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-array-in-property"><div class="name">string-block-array-in-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-array-in-property.yaml" data-case="test/yaml/string-block-array-in-property.yaml">test/yaml/string-block-array-in-property.yaml</a></div><pre><code>items:&#10;- |&#10;  a&#10;  - b&#10;- |2&#10;&#10;  * c&#10;&#10;&#10;  ---&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-array-item-property"><div class="name">string-block-array-item-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-array-item-property.yaml" data-case="test/yaml/string-block-array-item-property.yaml">test/yaml/string-block-array-item-property.yaml</a></div><pre><code>- body: |&#10;    - x&#10;  title: a&#10;- body: |&#10;    # Heading&#10;&#10;&#10;    * y&#10;  title: b&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-blank-run-array"><div class="name">string-block-blank-run-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-blank-run-array.yaml" data-case="test/yaml/string-block-blank-run-array.yaml">test/yaml/string-block-blank-run-array.yaml</a></div><pre><code>- |2&#10;&#10;  x&#10;&#10;&#10;  y&#10;- |&#10;  p&#10;&#10;&#10;  q&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-blank-run-property"><div class="name">string-block-blank-run-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-blank-run-property.yaml" data-case="test/yaml/string-block-blank-run-property.yaml">test/yaml/string-block-blank-run-property.yaml</a></div><pre><code>a: |&#10;  x&#10;&#10;&#10;  y&#10;b: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-blank-run-root"><div class="name">string-block-blank-run-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-blank-run-root.yaml" data-case="test/yaml/string-block-blank-run-root.yaml">test/yaml/string-block-blank-run-root.yaml</a></div><pre><code>|2&#10;&#10;  a&#10;&#10;&#10;  b&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-deep-indent"><div class="name">string-block-deep-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-deep-indent.yaml" data-case="test/yaml/string-block-deep-indent.yaml">test/yaml/string-block-deep-indent.yaml</a></div><pre><code>message: |&#10;  Line 1&#10;    Indented&#10;  Line 2&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-deeply-nested"><div class="name">string-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-deeply-nested.yaml" data-case="test/yaml/string-block-deeply-nested.yaml">test/yaml/string-block-deeply-nested.yaml</a></div><pre><code>level1:&#10;  level2:&#10;    text: |&#10;      Hello&#10;      World&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-empty-middle"><div class="name">string-block-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-empty-middle.yaml" data-case="test/yaml/string-block-empty-middle.yaml">test/yaml/string-block-empty-middle.yaml</a></div><pre><code>|2&#10;&#10;  I&#x27;m getting better!&#10;&#10;  No you&#x27;re not.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-markdown-array"><div class="name">string-block-markdown-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-markdown-array.yaml" data-case="test/yaml/string-block-markdown-array.yaml">test/yaml/string-block-markdown-array.yaml</a></div><pre><code>- |2&#10;&#10;  - a&#10;    - b&#10;  * item&#10;- |&#10;  ---&#10;  -x&#10;- end&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-markdown-property"><div class="name">string-block-markdown-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-markdown-property.yaml" data-case="test/yaml/string-block-markdown-property.yaml">test/yaml/string-block-markdown-property.yaml</a></div><pre><code>body: |&#10;  # Heading&#10;  - a&#10;    - b&#10;  * item&#10;  ---&#10;  -x&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-markdown-root"><div class="name">string-block-markdown-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-markdown-root.yaml" data-case="test/yaml/string-block-markdown-root.yaml">test/yaml/string-block-markdown-root.yaml</a></div><pre><code>|2&#10;&#10;  # Heading&#10;  - a&#10;    - b&#10;  * item&#10;  ---&#10;  -x&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-nested-in-object-and-array"><div class="name">string-block-nested-in-object-and-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-nested-in-object-and-array.yaml" data-case="test/yaml/string-block-nested-in-object-and-array.yaml">test/yaml/string-block-nested-in-object-and-array.yaml</a></div><pre><code>parrot:&#10;  condition: |&#10;    No, no, it&#x27;s just resting!&#10;  remarks:&#10;  - |&#10;    Remarkable bird, the Norwegian Blue.&#10;    Beautiful plumage, innit?&#10;  - |&#10;    It&#x27;s probably pining for the fjords.&#10;    Lovely plumage.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-property"><div class="name">string-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-property.yaml" data-case="test/yaml/string-block-property.yaml">test/yaml/string-block-property.yaml</a></div><pre><code>message: |&#10;  By Grabthar&#x27;s hammer, we live to tell the tale.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-property-empty-middle"><div class="name">string-block-property-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-property-empty-middle.yaml" data-case="test/yaml/string-block-property-empty-middle.yaml">test/yaml/string-block-property-empty-middle.yaml</a></div><pre><code>message: |&#10;  It&#x27;s not pining!&#10;&#10;  It&#x27;s passed on! This parrot is no more!&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-property-trailing-empty"><div class="name">string-block-property-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-property-trailing-empty.yaml" data-case="test/yaml/string-block-property-trailing-empty.yaml">test/yaml/string-block-property-trailing-empty.yaml</a></div><pre><code>message: |&#10;  By Grabthar&#x27;s hammer... what a savings.&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-root-hash"><div class="name">string-block-root-hash</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-root-hash.yaml" data-case="test/yaml/string-block-root-hash.yaml">test/yaml/string-block-root-hash.yaml</a></div><pre><code>|&#10;  # this is not a comment&#10;  it is content&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-root-next-line"><div class="name">string-block-root-next-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-root-next-line.yaml" data-case="test/yaml/string-block-root-next-line.yaml">test/yaml/string-block-root-next-line.yaml</a></div><pre><code>|2&#10;&#10;  I&#x27;ve calculated your chance of survival,&#10;  but I don&#x27;t think you&#x27;ll like it.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-root-same-line"><div class="name">string-block-root-same-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-root-same-line.yaml" data-case="test/yaml/string-block-root-same-line.yaml">test/yaml/string-block-root-same-line.yaml</a></div><pre><code>|&#10;  I think you ought to know I&#x27;m feeling very depressed.&#10;  This will all end in tears.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-separated-array"><div class="name">string-block-separated-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-separated-array.yaml" data-case="test/yaml/string-block-separated-array.yaml">test/yaml/string-block-separated-array.yaml</a></div><pre><code>items:&#10;- |2&#10;&#10;  Bare.&#10;- |&#10;  Same line.&#10;- body: |&#10;    Last property of a list item.&#10;  title: a&#10;- body: |&#10;    First property of a list item.&#10;  title: b&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-separated-end"><div class="name">string-block-separated-end</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-separated-end.yaml" data-case="test/yaml/string-block-separated-end.yaml">test/yaml/string-block-separated-end.yaml</a></div><pre><code>body: |&#10;  The last thing in the file&#10;&#10;  ends at the end of the file.&#10;title: end&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-separated-nested"><div class="name">string-block-separated-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-separated-nested.yaml" data-case="test/yaml/string-block-separated-nested.yaml">test/yaml/string-block-separated-nested.yaml</a></div><pre><code>after: 1&#10;outer:&#10;  inner:&#10;    text: |&#10;      Two levels in.&#10;  sibling: |&#10;    One level in.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-separated-property"><div class="name">string-block-separated-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-separated-property.yaml" data-case="test/yaml/string-block-separated-property.yaml">test/yaml/string-block-separated-property.yaml</a></div><pre><code>message: |&#10;  We shall fight on the beaches.&#10;&#10;  We shall never surrender.&#10;next: 1&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-block-trailing-empty"><div class="name">string-block-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-block-trailing-empty.yaml" data-case="test/yaml/string-block-trailing-empty.yaml">test/yaml/string-block-trailing-empty.yaml</a></div><pre><code>|2&#10;&#10;  Hello&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-apostrophe"><div class="name">string-inline-doublequote-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-apostrophe.yaml" data-case="test/yaml/string-inline-doublequote-apostrophe.yaml">test/yaml/string-inline-doublequote-apostrophe.yaml</a></div><pre><code>I&#x27;m getting better!&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-basic"><div class="name">string-inline-doublequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-basic.yaml" data-case="test/yaml/string-inline-doublequote-basic.yaml">test/yaml/string-inline-doublequote-basic.yaml</a></div><pre><code>This will all end in tears.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-escaped-quote"><div class="name">string-inline-doublequote-escaped-quote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-escaped-quote.yaml" data-case="test/yaml/string-inline-doublequote-escaped-quote.yaml">test/yaml/string-inline-doublequote-escaped-quote.yaml</a></div><pre><code>He said &quot;yay.&quot; and left.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-escapes"><div class="name">string-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-escapes.yaml" data-case="test/yaml/string-inline-doublequote-escapes.yaml">test/yaml/string-inline-doublequote-escapes.yaml</a></div><pre><code>&quot;\&quot;\\/\b\f\n\r\t☺&quot;&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-space"><div class="name">string-inline-doublequote-space</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-space.yaml" data-case="test/yaml/string-inline-doublequote-space.yaml">test/yaml/string-inline-doublequote-space.yaml</a></div><pre><code>&#x27; &#x27;&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-unicode-emoji"><div class="name">string-inline-doublequote-unicode-emoji</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-unicode-emoji.yaml" data-case="test/yaml/string-inline-doublequote-unicode-emoji.yaml">test/yaml/string-inline-doublequote-unicode-emoji.yaml</a></div><pre><code>😀&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-doublequote-unicode-surrogate-pair"><div class="name">string-inline-doublequote-unicode-surrogate-pair</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-doublequote-unicode-surrogate-pair.yaml" data-case="test/yaml/string-inline-doublequote-unicode-surrogate-pair.yaml">test/yaml/string-inline-doublequote-unicode-surrogate-pair.yaml</a></div><pre><code>😀&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-singlequote-basic"><div class="name">string-inline-singlequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-singlequote-basic.yaml" data-case="test/yaml/string-inline-singlequote-basic.yaml">test/yaml/string-inline-singlequote-basic.yaml</a></div><pre><code>Are you suggesting coconuts migrate?&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-inline-singlequote-doublequote"><div class="name">string-inline-singlequote-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-inline-singlequote-doublequote.yaml" data-case="test/yaml/string-inline-singlequote-doublequote.yaml">test/yaml/string-inline-singlequote-doublequote.yaml</a></div><pre><code>He said &quot;yay.&quot; and left.&#10;</code></pre>
</div>
<div class="case yay" id="yaml-string-multiline-concat"><div class="name">string-multiline-concat</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/string-multiline-concat.yaml" data-case="test/yaml/string-multiline-concat.yaml">test/yaml/string-multiline-concat.yaml</a></div><pre><code>confession: I&#x27;m not dead yet. I feel happy!&#10;</code></pre>
</div>
<div class="case yay" id="yaml-whitespace-leading-lines"><div class="name">whitespace-leading-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/yaml/whitespace-leading-lines.yaml" data-case="test/yaml/whitespace-leading-lines.yaml">test/yaml/whitespace-leading-lines.yaml</a></div><pre><code>10&#10;</code></pre>
</div>
<h2 id="from-yaml">YAML, to YAY</h2><p>YAML read as YAY, and the YAML that has no YAY value.</p><p class="dim">10 cases in <code>test/from-yaml/</code>.</p>
<div class="case yay" id="from-yaml-anchors"><div class="name">anchors</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/anchors.yaml" data-case="test/from-yaml/anchors.yaml">test/from-yaml/anchors.yaml</a></div><pre><code>defaults: &amp;defaults&#10;  adapter: postgres&#10;  host: localhost&#10;development:&#10;  &lt;&lt;: *defaults&#10;  database: dev_db&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/anchors.yay" data-case="test/from-yaml/anchors.yay">test/from-yaml/anchors.yay</a></div><pre><code>defaults: {adapter: &quot;postgres&quot;, host: &quot;localhost&quot;}&#10;development:&#10;  &quot;&lt;&lt;&quot;: {adapter: &quot;postgres&quot;, host: &quot;localhost&quot;}&#10;  database: &quot;dev_db&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-binary-tag"><div class="name">binary-tag</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/binary-tag.yaml" data-case="test/from-yaml/binary-tag.yaml">test/from-yaml/binary-tag.yaml</a></div><pre><code>!binary aGVsbG8=&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/binary-tag.yay" data-case="test/from-yaml/binary-tag.yay">test/from-yaml/binary-tag.yay</a></div><pre><code>&lt;68656c6c6f&gt;&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-block-scalars"><div class="name">block-scalars</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/block-scalars.yaml" data-case="test/from-yaml/block-scalars.yaml">test/from-yaml/block-scalars.yaml</a></div><pre><code>literal: |&#10;  line one&#10;  line two&#10;folded: &gt;&#10;  this is&#10;  a paragraph&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/block-scalars.yay" data-case="test/from-yaml/block-scalars.yay">test/from-yaml/block-scalars.yay</a></div><pre><code>{folded: &quot;this is a paragraph\n&quot;, literal: &quot;line one\nline two\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-empty-collections"><div class="name">empty-collections</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/empty-collections.yaml" data-case="test/from-yaml/empty-collections.yaml">test/from-yaml/empty-collections.yaml</a></div><pre><code>empty_array: []&#10;empty_object: {}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/empty-collections.yay" data-case="test/from-yaml/empty-collections.yay">test/from-yaml/empty-collections.yay</a></div><pre><code>empty_array: []&#10;empty_object: {}&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-flow-collections"><div class="name">flow-collections</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/flow-collections.yaml" data-case="test/from-yaml/flow-collections.yaml">test/from-yaml/flow-collections.yaml</a></div><pre><code>array: [1, 2, 3]&#10;object: {a: 1, b: 2}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/flow-collections.yay" data-case="test/from-yaml/flow-collections.yay">test/from-yaml/flow-collections.yay</a></div><pre><code>array: [1, 2, 3]&#10;object: {a: 1, b: 2}&#10;</code></pre>
</div>
<div class="case nay" id="from-yaml-invalid-syntax"><div class="name">invalid-syntax</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/invalid-syntax.error" data-case="test/from-yaml/invalid-syntax.error">test/from-yaml/invalid-syntax.error</a></div><pre><code>test/from-yaml/invalid-syntax.yaml: YAML parse error: did not find expected &#x27;,&#x27; or &#x27;]&#x27; at line 2 column 1, while parsing a flow sequence at line 1 column 6&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/invalid-syntax.yaml" data-case="test/from-yaml/invalid-syntax.yaml">test/from-yaml/invalid-syntax.yaml</a></div><pre><code>bad: [unclosed&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-nested"><div class="name">nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/nested.yaml" data-case="test/from-yaml/nested.yaml">test/from-yaml/nested.yaml</a></div><pre><code>server:&#10;  host: localhost&#10;  port: 8080&#10;  features:&#10;    - auth&#10;    - logging&#10;    - metrics&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/nested.yay" data-case="test/from-yaml/nested.yay">test/from-yaml/nested.yay</a></div><pre><code>server:&#10;  features: [&quot;auth&quot;, &quot;logging&quot;, &quot;metrics&quot;]&#10;  host: &quot;localhost&quot;&#10;  port: 8080&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-non-string-keys"><div class="name">non-string-keys</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/non-string-keys.yaml" data-case="test/from-yaml/non-string-keys.yaml">test/from-yaml/non-string-keys.yaml</a></div><pre><code>42: integer key&#10;true: bool key&#10;null: null key&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/non-string-keys.yay" data-case="test/from-yaml/non-string-keys.yay">test/from-yaml/non-string-keys.yay</a></div><pre><code>{42: &quot;integer key&quot;, null: &quot;null key&quot;, true: &quot;bool key&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-scalars"><div class="name">scalars</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/scalars.yaml" data-case="test/from-yaml/scalars.yaml">test/from-yaml/scalars.yaml</a></div><pre><code>string: hello&#10;integer: 42&#10;float: 3.14&#10;bool_true: true&#10;bool_false: false&#10;null_val: null&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/scalars.yay" data-case="test/from-yaml/scalars.yay">test/from-yaml/scalars.yay</a></div><pre><code>bool_false: false&#10;bool_true: true&#10;float: 3.14&#10;integer: 42&#10;null_val: null&#10;string: &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-yaml-special-floats"><div class="name">special-floats</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/special-floats.yaml" data-case="test/from-yaml/special-floats.yaml">test/from-yaml/special-floats.yaml</a></div><pre><code>nan: .nan&#10;inf: .inf&#10;neg_inf: -.inf&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-yaml/special-floats.yay" data-case="test/from-yaml/special-floats.yay">test/from-yaml/special-floats.yay</a></div><pre><code>{inf: infinity, nan: nan, neg_inf: -infinity}&#10;</code></pre>
</div>
<h2 id="toml">TOML, from YAY</h2><p>Each corpus value written as TOML, or the error when TOML cannot hold it. TOML has no null, and its top level must be a table.</p><p class="dim">130 cases in <code>test/toml/</code>.</p>
<div class="case nay" id="toml-array-inline-apostrophe"><div class="name">array-inline-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-apostrophe.error" data-case="test/toml/array-inline-apostrophe.error">test/toml/array-inline-apostrophe.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-bytearray"><div class="name">array-inline-bytearray</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-bytearray.error" data-case="test/toml/array-inline-bytearray.error">test/toml/array-inline-bytearray.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-doublequote"><div class="name">array-inline-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-doublequote.error" data-case="test/toml/array-inline-doublequote.error">test/toml/array-inline-doublequote.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-doublequote-escapes"><div class="name">array-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-doublequote-escapes.error" data-case="test/toml/array-inline-doublequote-escapes.error">test/toml/array-inline-doublequote-escapes.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-integers"><div class="name">array-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-integers.error" data-case="test/toml/array-inline-integers.error">test/toml/array-inline-integers.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-nested"><div class="name">array-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-nested.error" data-case="test/toml/array-inline-nested.error">test/toml/array-inline-nested.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-inline-singlequote"><div class="name">array-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-inline-singlequote.error" data-case="test/toml/array-inline-singlequote.error">test/toml/array-inline-singlequote.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-multiline"><div class="name">array-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline.error" data-case="test/toml/array-multiline.error">test/toml/array-multiline.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-array-multiline-named"><div class="name">array-multiline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline-named.toml" data-case="test/toml/array-multiline-named.toml">test/toml/array-multiline-named.toml</a></div><pre><code>complaints = [&quot;I didn&#x27;t vote for you.&quot;, &quot;Help, help, I&#x27;m being repressed!&quot;]&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-multiline-nested"><div class="name">array-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline-nested.error" data-case="test/toml/array-multiline-nested.error">test/toml/array-multiline-nested.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-multiline-nested-multiline-object"><div class="name">array-multiline-nested-multiline-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline-nested-multiline-object.error" data-case="test/toml/array-multiline-nested-multiline-object.error">test/toml/array-multiline-nested-multiline-object.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-array-multiline-object-items-at-key-indent"><div class="name">array-multiline-object-items-at-key-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline-object-items-at-key-indent.toml" data-case="test/toml/array-multiline-object-items-at-key-indent.toml">test/toml/array-multiline-object-items-at-key-indent.toml</a></div><pre><code>items = [{ a = 1, b = 2 }, { body = &quot;&quot;&quot;&#10;First.&#10;&#10;Second.&#10;&quot;&quot;&quot;, title = &quot;a&quot; }]&#10;next = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-array-multiline-triple-nested"><div class="name">array-multiline-triple-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/array-multiline-triple-nested.error" data-case="test/toml/array-multiline-triple-nested.error">test/toml/array-multiline-triple-nested.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-at-a-glance"><div class="name">at-a-glance</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/at-a-glance.error" data-case="test/toml/at-a-glance.error">test/toml/at-a-glance.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no null type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bigint-one"><div class="name">bigint-one</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bigint-one.error" data-case="test/toml/bigint-one.error">test/toml/bigint-one.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-boolean-false"><div class="name">boolean-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/boolean-false.error" data-case="test/toml/boolean-false.error">test/toml/boolean-false.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-boolean-true"><div class="name">boolean-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/boolean-true.error" data-case="test/toml/boolean-true.error">test/toml/boolean-true.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-basic"><div class="name">bytearray-block-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-basic.error" data-case="test/toml/bytearray-block-basic.error">test/toml/bytearray-block-basic.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-comment-only"><div class="name">bytearray-block-comment-only</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-comment-only.error" data-case="test/toml/bytearray-block-comment-only.error">test/toml/bytearray-block-comment-only.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-deeply-nested"><div class="name">bytearray-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-deeply-nested.error" data-case="test/toml/bytearray-block-deeply-nested.error">test/toml/bytearray-block-deeply-nested.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-hex-and-comment"><div class="name">bytearray-block-hex-and-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-hex-and-comment.error" data-case="test/toml/bytearray-block-hex-and-comment.error">test/toml/bytearray-block-hex-and-comment.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-nested-property"><div class="name">bytearray-block-nested-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-nested-property.error" data-case="test/toml/bytearray-block-nested-property.error">test/toml/bytearray-block-nested-property.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-property"><div class="name">bytearray-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-property.error" data-case="test/toml/bytearray-block-property.error">test/toml/bytearray-block-property.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-block-property-comment"><div class="name">bytearray-block-property-comment</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-block-property-comment.error" data-case="test/toml/bytearray-block-property-comment.error">test/toml/bytearray-block-property-comment.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-in-array"><div class="name">bytearray-in-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-in-array.error" data-case="test/toml/bytearray-in-array.error">test/toml/bytearray-in-array.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-in-object"><div class="name">bytearray-in-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-in-object.error" data-case="test/toml/bytearray-in-object.error">test/toml/bytearray-in-object.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-inline-empty"><div class="name">bytearray-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-inline-empty.error" data-case="test/toml/bytearray-inline-empty.error">test/toml/bytearray-inline-empty.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-inline-even"><div class="name">bytearray-inline-even</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-inline-even.error" data-case="test/toml/bytearray-inline-even.error">test/toml/bytearray-inline-even.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-bytearray-inline-named"><div class="name">bytearray-inline-named</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/bytearray-inline-named.error" data-case="test/toml/bytearray-inline-named.error">test/toml/bytearray-inline-named.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-integer-big"><div class="name">integer-big</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/integer-big.error" data-case="test/toml/integer-big.error">test/toml/integer-big.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-integer-big-basic"><div class="name">integer-big-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/integer-big-basic.error" data-case="test/toml/integer-big-basic.error">test/toml/integer-big-basic.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-integer-big-negative"><div class="name">integer-big-negative</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/integer-big-negative.error" data-case="test/toml/integer-big-negative.error">test/toml/integer-big-negative.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-mixed-depth-nesting-1"><div class="name">mixed-depth-nesting-1</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/mixed-depth-nesting-1.toml" data-case="test/toml/mixed-depth-nesting-1.toml">test/toml/mixed-depth-nesting-1.toml</a></div><pre><code>[root]&#10;a = [1, 2]&#10;&#10;[root.b]&#10;c = [3]&#10;d = 4&#10;</code></pre>
</div>
<div class="case nay" id="toml-mixed-depth-nesting-2"><div class="name">mixed-depth-nesting-2</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/mixed-depth-nesting-2.error" data-case="test/toml/mixed-depth-nesting-2.error">test/toml/mixed-depth-nesting-2.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-mixed-depth-nesting-3"><div class="name">mixed-depth-nesting-3</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/mixed-depth-nesting-3.error" data-case="test/toml/mixed-depth-nesting-3.error">test/toml/mixed-depth-nesting-3.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-bytes"><div class="name">nesting-L0-bytes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-bytes.error" data-case="test/toml/nesting-L0-bytes.error">test/toml/nesting-L0-bytes.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-false"><div class="name">nesting-L0-false</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-false.error" data-case="test/toml/nesting-L0-false.error">test/toml/nesting-L0-false.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-float"><div class="name">nesting-L0-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-float.error" data-case="test/toml/nesting-L0-float.error">test/toml/nesting-L0-float.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-int"><div class="name">nesting-L0-int</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-int.error" data-case="test/toml/nesting-L0-int.error">test/toml/nesting-L0-int.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-null"><div class="name">nesting-L0-null</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-null.error" data-case="test/toml/nesting-L0-null.error">test/toml/nesting-L0-null.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no null type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-strdq"><div class="name">nesting-L0-strdq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-strdq.error" data-case="test/toml/nesting-L0-strdq.error">test/toml/nesting-L0-strdq.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-strsq"><div class="name">nesting-L0-strsq</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-strsq.error" data-case="test/toml/nesting-L0-strsq.error">test/toml/nesting-L0-strsq.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L0-true"><div class="name">nesting-L0-true</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L0-true.error" data-case="test/toml/nesting-L0-true.error">test/toml/nesting-L0-true.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L1-arr-inline"><div class="name">nesting-L1-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-arr-inline.error" data-case="test/toml/nesting-L1-arr-inline.error">test/toml/nesting-L1-arr-inline.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L1-arr-multi"><div class="name">nesting-L1-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-arr-multi.error" data-case="test/toml/nesting-L1-arr-multi.error">test/toml/nesting-L1-arr-multi.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L1-empty-arr"><div class="name">nesting-L1-empty-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-empty-arr.error" data-case="test/toml/nesting-L1-empty-arr.error">test/toml/nesting-L1-empty-arr.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L1-empty-obj"><div class="name">nesting-L1-empty-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-empty-obj.toml" data-case="test/toml/nesting-L1-empty-obj.toml">test/toml/nesting-L1-empty-obj.toml</a></div><pre><code>&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L1-named-arr"><div class="name">nesting-L1-named-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-named-arr.toml" data-case="test/toml/nesting-L1-named-arr.toml">test/toml/nesting-L1-named-arr.toml</a></div><pre><code>a = [42]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L1-obj-inline"><div class="name">nesting-L1-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-obj-inline.toml" data-case="test/toml/nesting-L1-obj-inline.toml">test/toml/nesting-L1-obj-inline.toml</a></div><pre><code>a = 42&#10;b = &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L1-obj-multi"><div class="name">nesting-L1-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L1-obj-multi.error" data-case="test/toml/nesting-L1-obj-multi.error">test/toml/nesting-L1-obj-multi.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L2-arr-in-arr-inline"><div class="name">nesting-L2-arr-in-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-arr-in-arr-inline.error" data-case="test/toml/nesting-L2-arr-in-arr-inline.error">test/toml/nesting-L2-arr-in-arr-inline.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L2-arr-in-arr-multi"><div class="name">nesting-L2-arr-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-arr-in-arr-multi.error" data-case="test/toml/nesting-L2-arr-in-arr-multi.error">test/toml/nesting-L2-arr-in-arr-multi.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-arr-in-obj-inline"><div class="name">nesting-L2-arr-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-arr-in-obj-inline.toml" data-case="test/toml/nesting-L2-arr-in-obj-inline.toml">test/toml/nesting-L2-arr-in-obj-inline.toml</a></div><pre><code>a = [42, 42]&#10;b = [&quot;hello&quot;, &quot;hello&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-arr-in-obj-multi"><div class="name">nesting-L2-arr-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-arr-in-obj-multi.toml" data-case="test/toml/nesting-L2-arr-in-obj-multi.toml">test/toml/nesting-L2-arr-in-obj-multi.toml</a></div><pre><code>items = [42, &quot;hello&quot;]&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L2-blockbytes-in-obj"><div class="name">nesting-L2-blockbytes-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-blockbytes-in-obj.error" data-case="test/toml/nesting-L2-blockbytes-in-obj.error">test/toml/nesting-L2-blockbytes-in-obj.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-blockstr-in-obj"><div class="name">nesting-L2-blockstr-in-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-blockstr-in-obj.toml" data-case="test/toml/nesting-L2-blockstr-in-obj.toml">test/toml/nesting-L2-blockstr-in-obj.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;Hello&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-empty-nested"><div class="name">nesting-L2-empty-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-empty-nested.toml" data-case="test/toml/nesting-L2-empty-nested.toml">test/toml/nesting-L2-empty-nested.toml</a></div><pre><code>b = []&#10;&#10;[a]&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L2-obj-in-arr-multi"><div class="name">nesting-L2-obj-in-arr-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-obj-in-arr-multi.error" data-case="test/toml/nesting-L2-obj-in-arr-multi.error">test/toml/nesting-L2-obj-in-arr-multi.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-obj-in-obj-inline"><div class="name">nesting-L2-obj-in-obj-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-obj-in-obj-inline.toml" data-case="test/toml/nesting-L2-obj-in-obj-inline.toml">test/toml/nesting-L2-obj-in-obj-inline.toml</a></div><pre><code>[a]&#10;x = 42&#10;&#10;[b]&#10;y = &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L2-obj-in-obj-multi"><div class="name">nesting-L2-obj-in-obj-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L2-obj-in-obj-multi.toml" data-case="test/toml/nesting-L2-obj-in-obj-multi.toml">test/toml/nesting-L2-obj-in-obj-multi.toml</a></div><pre><code>[a]&#10;x = 42&#10;y = &quot;hello&quot;&#10;&#10;[b]&#10;z = 42&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-arr-arr-arr"><div class="name">nesting-L3-arr-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-arr-arr-arr.error" data-case="test/toml/nesting-L3-arr-arr-arr.error">test/toml/nesting-L3-arr-arr-arr.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-arr-arr-arr-inline"><div class="name">nesting-L3-arr-arr-arr-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-arr-arr-arr-inline.error" data-case="test/toml/nesting-L3-arr-arr-arr-inline.error">test/toml/nesting-L3-arr-arr-arr-inline.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-arr-arr-obj"><div class="name">nesting-L3-arr-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-arr-arr-obj.error" data-case="test/toml/nesting-L3-arr-arr-obj.error">test/toml/nesting-L3-arr-arr-obj.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-arr-obj-arr"><div class="name">nesting-L3-arr-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-arr-obj-arr.error" data-case="test/toml/nesting-L3-arr-obj-arr.error">test/toml/nesting-L3-arr-obj-arr.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-arr-obj-obj"><div class="name">nesting-L3-arr-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-arr-obj-obj.error" data-case="test/toml/nesting-L3-arr-obj-obj.error">test/toml/nesting-L3-arr-obj-obj.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-nesting-L3-blockbytes-nested"><div class="name">nesting-L3-blockbytes-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-blockbytes-nested.error" data-case="test/toml/nesting-L3-blockbytes-nested.error">test/toml/nesting-L3-blockbytes-nested.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no binary data type&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-blockstr-nested"><div class="name">nesting-L3-blockstr-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-blockstr-nested.toml" data-case="test/toml/nesting-L3-blockstr-nested.toml">test/toml/nesting-L3-blockstr-nested.toml</a></div><pre><code>[outer]&#10;&#10;[outer.inner]&#10;text = &quot;&quot;&quot;&#10;Deep&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-mixed-inline-in-multi"><div class="name">nesting-L3-mixed-inline-in-multi</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-mixed-inline-in-multi.toml" data-case="test/toml/nesting-L3-mixed-inline-in-multi.toml">test/toml/nesting-L3-mixed-inline-in-multi.toml</a></div><pre><code>items = [[42, 42], [&quot;hello&quot;, &quot;hello&quot;]]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-obj-arr-arr"><div class="name">nesting-L3-obj-arr-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-obj-arr-arr.toml" data-case="test/toml/nesting-L3-obj-arr-arr.toml">test/toml/nesting-L3-obj-arr-arr.toml</a></div><pre><code>matrix = [[42, 42], [&quot;hello&quot;, &quot;hello&quot;]]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-obj-arr-obj"><div class="name">nesting-L3-obj-arr-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-obj-arr-obj.toml" data-case="test/toml/nesting-L3-obj-arr-obj.toml">test/toml/nesting-L3-obj-arr-obj.toml</a></div><pre><code>items = [{ name = &quot;hello&quot;, value = 42 }, { name = &quot;hello&quot;, value = 42 }]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-obj-obj-arr"><div class="name">nesting-L3-obj-obj-arr</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-obj-obj-arr.toml" data-case="test/toml/nesting-L3-obj-obj-arr.toml">test/toml/nesting-L3-obj-obj-arr.toml</a></div><pre><code>[outer]&#10;inner = [42, &quot;hello&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="toml-nesting-L3-obj-obj-obj"><div class="name">nesting-L3-obj-obj-obj</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/nesting-L3-obj-obj-obj.toml" data-case="test/toml/nesting-L3-obj-obj-obj.toml">test/toml/nesting-L3-obj-obj-obj.toml</a></div><pre><code>[a]&#10;&#10;[a.b]&#10;c = 42&#10;d = &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case nay" id="toml-null-literal"><div class="name">null-literal</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/null-literal.error" data-case="test/toml/null-literal.error">test/toml/null-literal.error</a></div><pre><code>Error: Cannot convert to TOML: TOML has no null type&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float"><div class="name">number-float</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float.error" data-case="test/toml/number-float.error">test/toml/number-float.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-avogadro"><div class="name">number-float-avogadro</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-avogadro.error" data-case="test/toml/number-float-avogadro.error">test/toml/number-float-avogadro.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-number-float-exponent"><div class="name">number-float-exponent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-exponent.toml" data-case="test/toml/number-float-exponent.toml">test/toml/number-float-exponent.toml</a></div><pre><code>leading-dot = 50.0&#10;negative-exp = 0.0000314&#10;no-decimal = 600000000000000000000000.0&#10;positive-exp = 271000000.0&#10;scientific = 15000000000.0&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-grouped"><div class="name">number-float-grouped</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-grouped.error" data-case="test/toml/number-float-grouped.error">test/toml/number-float-grouped.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-infinity"><div class="name">number-float-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-infinity.error" data-case="test/toml/number-float-infinity.error">test/toml/number-float-infinity.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-leading-dot"><div class="name">number-float-leading-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-leading-dot.error" data-case="test/toml/number-float-leading-dot.error">test/toml/number-float-leading-dot.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-nan"><div class="name">number-float-nan</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-nan.error" data-case="test/toml/number-float-nan.error">test/toml/number-float-nan.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-negative-infinity"><div class="name">number-float-negative-infinity</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-negative-infinity.error" data-case="test/toml/number-float-negative-infinity.error">test/toml/number-float-negative-infinity.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-negative-zero"><div class="name">number-float-negative-zero</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-negative-zero.error" data-case="test/toml/number-float-negative-zero.error">test/toml/number-float-negative-zero.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-number-float-trailing-dot"><div class="name">number-float-trailing-dot</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/number-float-trailing-dot.error" data-case="test/toml/number-float-trailing-dot.error">test/toml/number-float-trailing-dot.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-deeply-nested-empty"><div class="name">object-deeply-nested-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-deeply-nested-empty.toml" data-case="test/toml/object-deeply-nested-empty.toml">test/toml/object-deeply-nested-empty.toml</a></div><pre><code>[level1]&#10;&#10;[level1.level2]&#10;&#10;[level1.level2.level3]&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-doublequote-key"><div class="name">object-inline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-doublequote-key.toml" data-case="test/toml/object-inline-doublequote-key.toml">test/toml/object-inline-doublequote-key.toml</a></div><pre><code>&quot;*&quot; = 1.0&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-empty"><div class="name">object-inline-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-empty.toml" data-case="test/toml/object-inline-empty.toml">test/toml/object-inline-empty.toml</a></div><pre><code>[empty]&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-integers"><div class="name">object-inline-integers</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-integers.toml" data-case="test/toml/object-inline-integers.toml">test/toml/object-inline-integers.toml</a></div><pre><code>answer = 42&#10;error = 404&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-mixed"><div class="name">object-inline-mixed</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-mixed.toml" data-case="test/toml/object-inline-mixed.toml">test/toml/object-inline-mixed.toml</a></div><pre><code>mood = &quot;depressed&quot;&#10;name = &quot;Marvin&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-nested"><div class="name">object-inline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-nested.toml" data-case="test/toml/object-inline-nested.toml">test/toml/object-inline-nested.toml</a></div><pre><code>air = [&quot;canned&quot;, &quot;Perri-Air&quot;]&#10;&#10;[luggage]&#10;combination = 12345&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-inline-singlequote"><div class="name">object-inline-singlequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-inline-singlequote.toml" data-case="test/toml/object-inline-singlequote.toml">test/toml/object-inline-singlequote.toml</a></div><pre><code>&quot;*&quot; = 1.0&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-multiline"><div class="name">object-multiline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-multiline.toml" data-case="test/toml/object-multiline.toml">test/toml/object-multiline.toml</a></div><pre><code>answer = 42&#10;error = 404&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-multiline-doublequote-key"><div class="name">object-multiline-doublequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-multiline-doublequote-key.toml" data-case="test/toml/object-multiline-doublequote-key.toml">test/toml/object-multiline-doublequote-key.toml</a></div><pre><code>&quot;key name&quot; = 1&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-multiline-nested"><div class="name">object-multiline-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-multiline-nested.toml" data-case="test/toml/object-multiline-nested.toml">test/toml/object-multiline-nested.toml</a></div><pre><code>[parrot]&#10;plumage = &quot;beautiful&quot;&#10;status = &quot;pining for the fjords&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-multiline-singlequote-key"><div class="name">object-multiline-singlequote-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-multiline-singlequote-key.toml" data-case="test/toml/object-multiline-singlequote-key.toml">test/toml/object-multiline-singlequote-key.toml</a></div><pre><code>key-name = 2&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-nested-empty-inline"><div class="name">object-nested-empty-inline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-nested-empty-inline.toml" data-case="test/toml/object-nested-empty-inline.toml">test/toml/object-nested-empty-inline.toml</a></div><pre><code>[outer]&#10;&#10;[outer.inner]&#10;</code></pre>
</div>
<div class="case yay" id="toml-object-nested-empty-property"><div class="name">object-nested-empty-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/object-nested-empty-property.toml" data-case="test/toml/object-nested-empty-property.toml">test/toml/object-nested-empty-property.toml</a></div><pre><code>[outer]&#10;&#10;[outer.inner]&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-array-in-property"><div class="name">string-block-array-in-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-array-in-property.toml" data-case="test/toml/string-block-array-in-property.toml">test/toml/string-block-array-in-property.toml</a></div><pre><code>items = [&quot;&quot;&quot;&#10;a&#10;- b&#10;&quot;&quot;&quot;, &quot;&quot;&quot;&#10;&#10;* c&#10;&#10;&#10;---&#10;&quot;&quot;&quot;]&#10;next = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-array-item-property"><div class="name">string-block-array-item-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-array-item-property.error" data-case="test/toml/string-block-array-item-property.error">test/toml/string-block-array-item-property.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-blank-run-array"><div class="name">string-block-blank-run-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-blank-run-array.error" data-case="test/toml/string-block-blank-run-array.error">test/toml/string-block-blank-run-array.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-blank-run-property"><div class="name">string-block-blank-run-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-blank-run-property.toml" data-case="test/toml/string-block-blank-run-property.toml">test/toml/string-block-blank-run-property.toml</a></div><pre><code>a = &quot;&quot;&quot;&#10;x&#10;&#10;&#10;y&#10;&quot;&quot;&quot;&#10;b = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-blank-run-root"><div class="name">string-block-blank-run-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-blank-run-root.error" data-case="test/toml/string-block-blank-run-root.error">test/toml/string-block-blank-run-root.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-deep-indent"><div class="name">string-block-deep-indent</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-deep-indent.toml" data-case="test/toml/string-block-deep-indent.toml">test/toml/string-block-deep-indent.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;Line 1&#10;  Indented&#10;Line 2&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-deeply-nested"><div class="name">string-block-deeply-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-deeply-nested.toml" data-case="test/toml/string-block-deeply-nested.toml">test/toml/string-block-deeply-nested.toml</a></div><pre><code>[level1]&#10;&#10;[level1.level2]&#10;text = &quot;&quot;&quot;&#10;Hello&#10;World&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-empty-middle"><div class="name">string-block-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-empty-middle.error" data-case="test/toml/string-block-empty-middle.error">test/toml/string-block-empty-middle.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-markdown-array"><div class="name">string-block-markdown-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-markdown-array.error" data-case="test/toml/string-block-markdown-array.error">test/toml/string-block-markdown-array.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-markdown-property"><div class="name">string-block-markdown-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-markdown-property.toml" data-case="test/toml/string-block-markdown-property.toml">test/toml/string-block-markdown-property.toml</a></div><pre><code>body = &quot;&quot;&quot;&#10;# Heading&#10;- a&#10;  - b&#10;* item&#10;---&#10;-x&#10;&quot;&quot;&quot;&#10;next = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-markdown-root"><div class="name">string-block-markdown-root</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-markdown-root.error" data-case="test/toml/string-block-markdown-root.error">test/toml/string-block-markdown-root.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-nested-in-object-and-array"><div class="name">string-block-nested-in-object-and-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-nested-in-object-and-array.toml" data-case="test/toml/string-block-nested-in-object-and-array.toml">test/toml/string-block-nested-in-object-and-array.toml</a></div><pre><code>[parrot]&#10;condition = &quot;&quot;&quot;&#10;No, no, it&#x27;s just resting!&#10;&quot;&quot;&quot;&#10;remarks = [&quot;&quot;&quot;&#10;Remarkable bird, the Norwegian Blue.&#10;Beautiful plumage, innit?&#10;&quot;&quot;&quot;, &quot;&quot;&quot;&#10;It&#x27;s probably pining for the fjords.&#10;Lovely plumage.&#10;&quot;&quot;&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-property"><div class="name">string-block-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-property.toml" data-case="test/toml/string-block-property.toml">test/toml/string-block-property.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;By Grabthar&#x27;s hammer, we live to tell the tale.&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-property-empty-middle"><div class="name">string-block-property-empty-middle</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-property-empty-middle.toml" data-case="test/toml/string-block-property-empty-middle.toml">test/toml/string-block-property-empty-middle.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;It&#x27;s not pining!&#10;&#10;It&#x27;s passed on! This parrot is no more!&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-property-trailing-empty"><div class="name">string-block-property-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-property-trailing-empty.toml" data-case="test/toml/string-block-property-trailing-empty.toml">test/toml/string-block-property-trailing-empty.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;By Grabthar&#x27;s hammer... what a savings.&#10;&quot;&quot;&quot;&#10;next = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-root-hash"><div class="name">string-block-root-hash</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-root-hash.error" data-case="test/toml/string-block-root-hash.error">test/toml/string-block-root-hash.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-root-next-line"><div class="name">string-block-root-next-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-root-next-line.error" data-case="test/toml/string-block-root-next-line.error">test/toml/string-block-root-next-line.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-root-same-line"><div class="name">string-block-root-same-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-root-same-line.error" data-case="test/toml/string-block-root-same-line.error">test/toml/string-block-root-same-line.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-separated-array"><div class="name">string-block-separated-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-separated-array.toml" data-case="test/toml/string-block-separated-array.toml">test/toml/string-block-separated-array.toml</a></div><pre><code>items = [&quot;&quot;&quot;&#10;&#10;Bare.&#10;&quot;&quot;&quot;, &quot;&quot;&quot;&#10;Same line.&#10;&quot;&quot;&quot;, { body = &quot;&quot;&quot;&#10;Last property of a list item.&#10;&quot;&quot;&quot;, title = &quot;a&quot; }, { body = &quot;&quot;&quot;&#10;First property of a list item.&#10;&quot;&quot;&quot;, title = &quot;b&quot; }]&#10;next = 1&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-separated-end"><div class="name">string-block-separated-end</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-separated-end.toml" data-case="test/toml/string-block-separated-end.toml">test/toml/string-block-separated-end.toml</a></div><pre><code>body = &quot;&quot;&quot;&#10;The last thing in the file&#10;&#10;ends at the end of the file.&#10;&quot;&quot;&quot;&#10;title = &quot;end&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-separated-nested"><div class="name">string-block-separated-nested</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-separated-nested.toml" data-case="test/toml/string-block-separated-nested.toml">test/toml/string-block-separated-nested.toml</a></div><pre><code>after = 1&#10;&#10;[outer]&#10;sibling = &quot;&quot;&quot;&#10;One level in.&#10;&quot;&quot;&quot;&#10;&#10;[outer.inner]&#10;text = &quot;&quot;&quot;&#10;Two levels in.&#10;&quot;&quot;&quot;&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-block-separated-property"><div class="name">string-block-separated-property</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-separated-property.toml" data-case="test/toml/string-block-separated-property.toml">test/toml/string-block-separated-property.toml</a></div><pre><code>message = &quot;&quot;&quot;&#10;We shall fight on the beaches.&#10;&#10;We shall never surrender.&#10;&quot;&quot;&quot;&#10;next = 1&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-block-trailing-empty"><div class="name">string-block-trailing-empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-block-trailing-empty.error" data-case="test/toml/string-block-trailing-empty.error">test/toml/string-block-trailing-empty.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-apostrophe"><div class="name">string-inline-doublequote-apostrophe</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-apostrophe.error" data-case="test/toml/string-inline-doublequote-apostrophe.error">test/toml/string-inline-doublequote-apostrophe.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-basic"><div class="name">string-inline-doublequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-basic.error" data-case="test/toml/string-inline-doublequote-basic.error">test/toml/string-inline-doublequote-basic.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-escaped-quote"><div class="name">string-inline-doublequote-escaped-quote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-escaped-quote.error" data-case="test/toml/string-inline-doublequote-escaped-quote.error">test/toml/string-inline-doublequote-escaped-quote.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-escapes"><div class="name">string-inline-doublequote-escapes</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-escapes.error" data-case="test/toml/string-inline-doublequote-escapes.error">test/toml/string-inline-doublequote-escapes.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-space"><div class="name">string-inline-doublequote-space</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-space.error" data-case="test/toml/string-inline-doublequote-space.error">test/toml/string-inline-doublequote-space.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-unicode-emoji"><div class="name">string-inline-doublequote-unicode-emoji</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-unicode-emoji.error" data-case="test/toml/string-inline-doublequote-unicode-emoji.error">test/toml/string-inline-doublequote-unicode-emoji.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-doublequote-unicode-surrogate-pair"><div class="name">string-inline-doublequote-unicode-surrogate-pair</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-doublequote-unicode-surrogate-pair.error" data-case="test/toml/string-inline-doublequote-unicode-surrogate-pair.error">test/toml/string-inline-doublequote-unicode-surrogate-pair.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-singlequote-basic"><div class="name">string-inline-singlequote-basic</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-singlequote-basic.error" data-case="test/toml/string-inline-singlequote-basic.error">test/toml/string-inline-singlequote-basic.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case nay" id="toml-string-inline-singlequote-doublequote"><div class="name">string-inline-singlequote-doublequote</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-inline-singlequote-doublequote.error" data-case="test/toml/string-inline-singlequote-doublequote.error">test/toml/string-inline-singlequote-doublequote.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<div class="case yay" id="toml-string-multiline-concat"><div class="name">string-multiline-concat</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/string-multiline-concat.toml" data-case="test/toml/string-multiline-concat.toml">test/toml/string-multiline-concat.toml</a></div><pre><code>confession = &quot;I&#x27;m not dead yet. I feel happy!&quot;&#10;</code></pre>
</div>
<div class="case nay" id="toml-whitespace-leading-lines"><div class="name">whitespace-leading-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/toml/whitespace-leading-lines.error" data-case="test/toml/whitespace-leading-lines.error">test/toml/whitespace-leading-lines.error</a></div><pre><code>Error: Cannot convert to TOML: TOML requires the top-level value to be a table/object&#10;</code></pre>
</div>
<h2 id="from-toml">TOML, to YAY</h2><p>TOML read as YAY, and the TOML that has no YAY value.</p><p class="dim">11 cases in <code>test/from-toml/</code>.</p>
<div class="case yay" id="from-toml-array-of-tables"><div class="name">array-of-tables</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/array-of-tables.toml" data-case="test/from-toml/array-of-tables.toml">test/from-toml/array-of-tables.toml</a></div><pre><code>[[fruits]]&#10;name = &quot;apple&quot;&#10;color = &quot;red&quot;&#10;&#10;[[fruits]]&#10;name = &quot;banana&quot;&#10;color = &quot;yellow&quot;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/array-of-tables.yay" data-case="test/from-toml/array-of-tables.yay">test/from-toml/array-of-tables.yay</a></div><pre><code>fruits:&#10;  - {color: &quot;red&quot;, name: &quot;apple&quot;}&#10;  - {color: &quot;yellow&quot;, name: &quot;banana&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-arrays"><div class="name">arrays</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/arrays.toml" data-case="test/from-toml/arrays.toml">test/from-toml/arrays.toml</a></div><pre><code>integers = [1, 2, 3]&#10;strings = [&quot;a&quot;, &quot;b&quot;, &quot;c&quot;]&#10;nested = [[1, 2], [3, 4]]&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/arrays.yay" data-case="test/from-toml/arrays.yay">test/from-toml/arrays.yay</a></div><pre><code>integers: [1, 2, 3]&#10;nested:&#10;  - [1, 2]&#10;  - [3, 4]&#10;strings: [&quot;a&quot;, &quot;b&quot;, &quot;c&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-datetime"><div class="name">datetime</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/datetime.toml" data-case="test/from-toml/datetime.toml">test/from-toml/datetime.toml</a></div><pre><code>created = 1979-05-27T07:32:00Z&#10;updated = 1979-05-27&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/datetime.yay" data-case="test/from-toml/datetime.yay">test/from-toml/datetime.yay</a></div><pre><code>{created: &quot;1979-05-27T07:32:00Z&quot;, updated: &quot;1979-05-27&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-dotted-keys"><div class="name">dotted-keys</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/dotted-keys.toml" data-case="test/from-toml/dotted-keys.toml">test/from-toml/dotted-keys.toml</a></div><pre><code>a.b.c = 1&#10;a.b.d = 2&#10;a.e = 3&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/dotted-keys.yay" data-case="test/from-toml/dotted-keys.yay">test/from-toml/dotted-keys.yay</a></div><pre><code>a:&#10;  b: {c: 1, d: 2}&#10;  e: 3&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-inline-table"><div class="name">inline-table</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/inline-table.toml" data-case="test/from-toml/inline-table.toml">test/from-toml/inline-table.toml</a></div><pre><code>point = {x = 1, y = 2}&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/inline-table.yay" data-case="test/from-toml/inline-table.yay">test/from-toml/inline-table.yay</a></div><pre><code>point: {x: 1, y: 2}&#10;</code></pre>
</div>
<div class="case nay" id="from-toml-invalid-duplicate-key"><div class="name">invalid-duplicate-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/invalid-duplicate-key.error" data-case="test/from-toml/invalid-duplicate-key.error">test/from-toml/invalid-duplicate-key.error</a></div><pre><code>test/from-toml/invalid-duplicate-key.toml: TOML parse error: TOML parse error at line 2, column 1&#10;  |&#10;2 | name = &quot;second&quot;&#10;  | ^&#10;duplicate key `name` in document root&#10;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/invalid-duplicate-key.toml" data-case="test/from-toml/invalid-duplicate-key.toml">test/from-toml/invalid-duplicate-key.toml</a></div><pre><code>name = &quot;first&quot;&#10;name = &quot;second&quot;&#10;</code></pre>
</div>
<div class="case nay" id="from-toml-invalid-syntax"><div class="name">invalid-syntax</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/invalid-syntax.error" data-case="test/from-toml/invalid-syntax.error">test/from-toml/invalid-syntax.error</a></div><pre><code>test/from-toml/invalid-syntax.toml: TOML parse error: TOML parse error at line 1, column 5&#10;  |&#10;1 | bad toml [&#10;  |     ^&#10;expected `.`, `=`&#10;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/invalid-syntax.toml" data-case="test/from-toml/invalid-syntax.toml">test/from-toml/invalid-syntax.toml</a></div><pre><code>bad toml [&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-multiline-strings"><div class="name">multiline-strings</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/multiline-strings.toml" data-case="test/from-toml/multiline-strings.toml">test/from-toml/multiline-strings.toml</a></div><pre><code>basic = &quot;&quot;&quot;&#10;line one&#10;line two&quot;&quot;&quot;&#10;literal = &#x27;&#x27;&#x27;&#10;line one&#10;line two&#x27;&#x27;&#x27;&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/multiline-strings.yay" data-case="test/from-toml/multiline-strings.yay">test/from-toml/multiline-strings.yay</a></div><pre><code>{basic: &quot;line one\nline two&quot;, literal: &quot;line one\nline two&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-scalars"><div class="name">scalars</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/scalars.toml" data-case="test/from-toml/scalars.toml">test/from-toml/scalars.toml</a></div><pre><code>string = &quot;hello&quot;&#10;integer = 42&#10;float = 3.14&#10;bool_true = true&#10;bool_false = false&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/scalars.yay" data-case="test/from-toml/scalars.yay">test/from-toml/scalars.yay</a></div><pre><code>bool_false: false&#10;bool_true: true&#10;float: 3.14&#10;integer: 42&#10;string: &quot;hello&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-special-floats"><div class="name">special-floats</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/special-floats.toml" data-case="test/from-toml/special-floats.toml">test/from-toml/special-floats.toml</a></div><pre><code>nan = nan&#10;inf = inf&#10;neg_inf = -inf&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/special-floats.yay" data-case="test/from-toml/special-floats.yay">test/from-toml/special-floats.yay</a></div><pre><code>{inf: infinity, nan: nan, neg_inf: -infinity}&#10;</code></pre>
</div>
<div class="case yay" id="from-toml-tables"><div class="name">tables</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/tables.toml" data-case="test/from-toml/tables.toml">test/from-toml/tables.toml</a></div><pre><code>[server]&#10;host = &quot;localhost&quot;&#10;port = 8080&#10;&#10;[database]&#10;url = &quot;postgres://localhost/mydb&quot;&#10;max_connections = 100&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-toml/tables.yay" data-case="test/from-toml/tables.yay">test/from-toml/tables.yay</a></div><pre><code>database: {max_connections: 100, url: &quot;postgres://localhost/mydb&quot;}&#10;server: {host: &quot;localhost&quot;, port: 8080}&#10;</code></pre>
</div>
<h2 id="to-md">Markdown, from YAY</h2><p>An object written as Markdown with YAY front matter: its <code>content</code> property becomes the body.</p><p class="dim">27 cases in <code>test/to-md/</code>.</p>
<div class="case yay" id="to-md-array"><div class="name">array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/array.error" data-case="test/to-md/array.error">test/to-md/array.error</a></div><pre><code>Cannot convert to markdown: markdown needs an object at the top level (front matter properties and content), not an array&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/array.yay" data-case="test/to-md/array.yay">test/to-md/array.yay</a></div><pre><code>- &quot;an array&quot;&#10;- &quot;of strings&quot;&#10;</code></pre>
</div>
<div class="case yay" id="to-md-blank-lines"><div class="name">blank-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/blank-lines.md" data-case="test/to-md/blank-lines.md">test/to-md/blank-lines.md</a></div><pre><code>---&#10;content: &quot;\n\n# Heading\n\n\n&quot;&#10;title: &quot;Blank lines&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/blank-lines.yay" data-case="test/to-md/blank-lines.yay">test/to-md/blank-lines.yay</a></div><pre><code>{content: &quot;\n\n# Heading\n\n\n&quot;, title: &quot;Blank lines&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-body-is-rule"><div class="name">body-is-rule</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-is-rule.md" data-case="test/to-md/body-is-rule.md">test/to-md/body-is-rule.md</a></div><pre><code>---&#10;---&#10;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-is-rule.yay" data-case="test/to-md/body-is-rule.yay">test/to-md/body-is-rule.yay</a></div><pre><code>{content: &quot;---\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-body-opens-with-rule"><div class="name">body-opens-with-rule</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-opens-with-rule.md" data-case="test/to-md/body-opens-with-rule.md">test/to-md/body-opens-with-rule.md</a></div><pre><code>---&#10;---&#10;&#10;---&#10;A rule opens the body, so empty fences come first.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-opens-with-rule.yay" data-case="test/to-md/body-opens-with-rule.yay">test/to-md/body-opens-with-rule.yay</a></div><pre><code>{content: &quot;---\nA rule opens the body, so empty fences come first.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-body-rule-after-head"><div class="name">body-rule-after-head</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-rule-after-head.md" data-case="test/to-md/body-rule-after-head.md">test/to-md/body-rule-after-head.md</a></div><pre><code>---&#10;title: &quot;Rule&quot;&#10;---&#10;&#10;---&#10;A rule after the front matter needs no more fences.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/body-rule-after-head.yay" data-case="test/to-md/body-rule-after-head.yay">test/to-md/body-rule-after-head.yay</a></div><pre><code>{content: &quot;---\nA rule after the front matter needs no more fences.\n&quot;, title: &quot;Rule&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-content-array"><div class="name">content-array</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-array.md" data-case="test/to-md/content-array.md">test/to-md/content-array.md</a></div><pre><code>---&#10;content: [&quot;a&quot;, &quot;b&quot;]&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-array.yay" data-case="test/to-md/content-array.yay">test/to-md/content-array.yay</a></div><pre><code>content: [&quot;a&quot;, &quot;b&quot;]&#10;</code></pre>
</div>
<div class="case yay" id="to-md-content-null"><div class="name">content-null</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-null.md" data-case="test/to-md/content-null.md">test/to-md/content-null.md</a></div><pre><code>---&#10;content: null&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-null.yay" data-case="test/to-md/content-null.yay">test/to-md/content-null.yay</a></div><pre><code>{content: null}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-content-number"><div class="name">content-number</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-number.md" data-case="test/to-md/content-number.md">test/to-md/content-number.md</a></div><pre><code>---&#10;content: 42&#10;title: &quot;A number&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-number.yay" data-case="test/to-md/content-number.yay">test/to-md/content-number.yay</a></div><pre><code>{content: 42, title: &quot;A number&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-content-object"><div class="name">content-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-object.md" data-case="test/to-md/content-object.md">test/to-md/content-object.md</a></div><pre><code>---&#10;content:&#10;  lead: &quot;Not a string, so not the body&quot;&#10;  more: true&#10;  most: 3&#10;  rest: null&#10;title: &quot;An object&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-object.yay" data-case="test/to-md/content-object.yay">test/to-md/content-object.yay</a></div><pre><code>content:&#10;  lead: &quot;Not a string, so not the body&quot;&#10;  more: true&#10;  most: 3&#10;  rest: null&#10;title: &quot;An object&quot;&#10;</code></pre>
</div>
<div class="case yay" id="to-md-content-only"><div class="name">content-only</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-only.md" data-case="test/to-md/content-only.md">test/to-md/content-only.md</a></div><pre><code># Only content&#10;&#10;No other properties, so no front matter.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/content-only.yay" data-case="test/to-md/content-only.yay">test/to-md/content-only.yay</a></div><pre><code>{content: &quot;# Only content\n\nNo other properties, so no front matter.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-dash-keys"><div class="name">dash-keys</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/dash-keys.md" data-case="test/to-md/dash-keys.md">test/to-md/dash-keys.md</a></div><pre><code>---&#10;&quot;---&quot;: &quot;A key that looks like a fence, quoted so it is not one&quot;&#10;&quot;-a&quot;: &quot;A key that would read as a list item&quot;&#10;---&#10;&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/dash-keys.yay" data-case="test/to-md/dash-keys.yay">test/to-md/dash-keys.yay</a></div><pre><code>{&quot;---&quot;: &quot;A key that looks like a fence, quoted so it is not one&quot;, &quot;-a&quot;: &quot;A key that would read as a list item&quot;, content: &quot;Body.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-empty-content"><div class="name">empty-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-content.md" data-case="test/to-md/empty-content.md">test/to-md/empty-content.md</a></div><pre><code>---&#10;content: &quot;&quot;&#10;title: &quot;Empty content&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-content.yay" data-case="test/to-md/empty-content.yay">test/to-md/empty-content.yay</a></div><pre><code>{content: &quot;&quot;, title: &quot;Empty content&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-empty-content-alone"><div class="name">empty-content-alone</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-content-alone.md" data-case="test/to-md/empty-content-alone.md">test/to-md/empty-content-alone.md</a></div><pre><code>---&#10;content: &quot;&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-content-alone.yay" data-case="test/to-md/empty-content-alone.yay">test/to-md/empty-content-alone.yay</a></div><pre><code>{content: &quot;&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-empty-object"><div class="name">empty-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-object.md" data-case="test/to-md/empty-object.md">test/to-md/empty-object.md</a></div><pre><code></code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/empty-object.yay" data-case="test/to-md/empty-object.yay">test/to-md/empty-object.yay</a></div><pre><code>{}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-escaped-keys"><div class="name">escaped-keys</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/escaped-keys.md" data-case="test/to-md/escaped-keys.md">test/to-md/escaped-keys.md</a></div><pre><code>---&#10;&quot;&quot;: &quot;The empty key&quot;&#10;&quot;a\&quot;b&quot;: &quot;An escaped quote&quot;&#10;&quot;a/b&quot;: &quot;A slash, which needs no escape&quot;&#10;&quot;a\\b&quot;: &quot;An escaped backslash&quot;&#10;&quot;line\nbreak&quot;: &quot;An escaped newline&quot;&#10;---&#10;&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/escaped-keys.yay" data-case="test/to-md/escaped-keys.yay">test/to-md/escaped-keys.yay</a></div><pre><code>&quot;&quot;: &quot;The empty key&quot;&#10;&quot;a\&quot;b&quot;: &quot;An escaped quote&quot;&#10;&quot;a/b&quot;: &quot;A slash, which needs no escape&quot;&#10;&quot;a\\b&quot;: &quot;An escaped backslash&quot;&#10;content: &quot;Body.\n&quot;&#10;&quot;line\nbreak&quot;: &quot;An escaped newline&quot;&#10;</code></pre>
</div>
<div class="case yay" id="to-md-final-newline"><div class="name">final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/final-newline.md" data-case="test/to-md/final-newline.md">test/to-md/final-newline.md</a></div><pre><code>---&#10;title: &quot;Terminated&quot;&#10;---&#10;&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/final-newline.yay" data-case="test/to-md/final-newline.yay">test/to-md/final-newline.yay</a></div><pre><code>{content: &quot;Body.\n&quot;, title: &quot;Terminated&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-final-newline-alone"><div class="name">final-newline-alone</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/final-newline-alone.md" data-case="test/to-md/final-newline-alone.md">test/to-md/final-newline-alone.md</a></div><pre><code>hi&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/final-newline-alone.yay" data-case="test/to-md/final-newline-alone.yay">test/to-md/final-newline-alone.yay</a></div><pre><code>{content: &quot;hi\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-leading-blank-line-alone"><div class="name">leading-blank-line-alone</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/leading-blank-line-alone.md" data-case="test/to-md/leading-blank-line-alone.md">test/to-md/leading-blank-line-alone.md</a></div><pre><code>&#10;A body that begins with a blank line, alone.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/leading-blank-line-alone.yay" data-case="test/to-md/leading-blank-line-alone.yay">test/to-md/leading-blank-line-alone.yay</a></div><pre><code>{content: &quot;\nA body that begins with a blank line, alone.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-nested-content"><div class="name">nested-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/nested-content.md" data-case="test/to-md/nested-content.md">test/to-md/nested-content.md</a></div><pre><code>---&#10;meta: {content: &quot;Deeper content is an ordinary property&quot;, title: &quot;Meta&quot;}&#10;---&#10;&#10;The top-level content.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/nested-content.yay" data-case="test/to-md/nested-content.yay">test/to-md/nested-content.yay</a></div><pre><code>content: &quot;The top-level content.\n&quot;&#10;meta: {content: &quot;Deeper content is an ordinary property&quot;, title: &quot;Meta&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-no-content"><div class="name">no-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-content.md" data-case="test/to-md/no-content.md">test/to-md/no-content.md</a></div><pre><code>---&#10;title: &quot;No content&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-content.yay" data-case="test/to-md/no-content.yay">test/to-md/no-content.yay</a></div><pre><code>{title: &quot;No content&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-no-final-newline-alone"><div class="name">no-final-newline-alone</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-final-newline-alone.md" data-case="test/to-md/no-final-newline-alone.md">test/to-md/no-final-newline-alone.md</a></div><pre><code>---&#10;content: &quot;hi&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-final-newline-alone.yay" data-case="test/to-md/no-final-newline-alone.yay">test/to-md/no-final-newline-alone.yay</a></div><pre><code>{content: &quot;hi&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-no-trailing-newline"><div class="name">no-trailing-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-trailing-newline.md" data-case="test/to-md/no-trailing-newline.md">test/to-md/no-trailing-newline.md</a></div><pre><code>---&#10;content: &quot;The last line has no newline.&quot;&#10;title: &quot;Unterminated&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/no-trailing-newline.yay" data-case="test/to-md/no-trailing-newline.yay">test/to-md/no-trailing-newline.yay</a></div><pre><code>{content: &quot;The last line has no newline.&quot;, title: &quot;Unterminated&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-null"><div class="name">null</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/null.error" data-case="test/to-md/null.error">test/to-md/null.error</a></div><pre><code>Cannot convert to markdown: markdown needs an object at the top level (front matter properties and content), not null&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/null.yay" data-case="test/to-md/null.yay">test/to-md/null.yay</a></div><pre><code>null&#10;</code></pre>
</div>
<div class="case yay" id="to-md-quoted-key"><div class="name">quoted-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/quoted-key.md" data-case="test/to-md/quoted-key.md">test/to-md/quoted-key.md</a></div><pre><code>---&#10;meta:&#10;  &quot;A quoted key&quot;: &quot;first, so it opens the nested object&quot;&#10;  b: 2&#10;  c: 3&#10;  d: 4&#10;---&#10;&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/quoted-key.yay" data-case="test/to-md/quoted-key.yay">test/to-md/quoted-key.yay</a></div><pre><code>content: &quot;Body.\n&quot;&#10;meta:&#10;  &quot;A quoted key&quot;: &quot;first, so it opens the nested object&quot;&#10;  b: 2&#10;  c: 3&#10;  d: 4&#10;</code></pre>
</div>
<div class="case yay" id="to-md-rule-without-final-newline"><div class="name">rule-without-final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/rule-without-final-newline.md" data-case="test/to-md/rule-without-final-newline.md">test/to-md/rule-without-final-newline.md</a></div><pre><code>---&#10;content: &quot;---&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/rule-without-final-newline.yay" data-case="test/to-md/rule-without-final-newline.yay">test/to-md/rule-without-final-newline.yay</a></div><pre><code>{content: &quot;---&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="to-md-string"><div class="name">string</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/string.error" data-case="test/to-md/string.error">test/to-md/string.error</a></div><pre><code>Cannot convert to markdown: markdown needs an object at the top level (front matter properties and content), not a string&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/string.yay" data-case="test/to-md/string.yay">test/to-md/string.yay</a></div><pre><code>&quot;a string&quot;&#10;</code></pre>
</div>
<div class="case yay" id="to-md-unicode"><div class="name">unicode</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/unicode.md" data-case="test/to-md/unicode.md">test/to-md/unicode.md</a></div><pre><code>---&#10;languages: [&quot;Français&quot;, &quot;日本語&quot;]&#10;title: &quot;Café&quot;&#10;---&#10;&#10;# Ünïcödé 😀&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/to-md/unicode.yay" data-case="test/to-md/unicode.yay">test/to-md/unicode.yay</a></div><pre><code>content: &quot;# Ünïcödé 😀\n&quot;&#10;languages: [&quot;Français&quot;, &quot;日本語&quot;]&#10;title: &quot;Café&quot;&#10;</code></pre>
</div>
<h2 id="from-md">Markdown, to YAY</h2><p>Markdown with front matter read as an object: Mehdown, <code>-f md</code>.</p><p class="dim">23 cases in <code>test/from-md/</code>.</p>
<div class="case yay" id="from-md-array-item-empty-key"><div class="name">array-item-empty-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-empty-key.md" data-case="test/from-md/array-item-empty-key.md">test/from-md/array-item-empty-key.md</a></div><pre><code>---&#10;items:&#10;  - &quot;&quot;: &quot;The empty key opens this item&quot;&#10;    b: 2&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-empty-key.yay" data-case="test/from-md/array-item-empty-key.yay">test/from-md/array-item-empty-key.yay</a></div><pre><code>items:&#10;  - {&quot;&quot;: &quot;The empty key opens this item&quot;, b: 2}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-array-item-nested-object"><div class="name">array-item-nested-object</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-nested-object.md" data-case="test/from-md/array-item-nested-object.md">test/from-md/array-item-nested-object.md</a></div><pre><code>---&#10;steps:&#10;  - run:&#10;      command: &quot;make&quot;&#10;  - &quot;A plain item after an item holding an object&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-nested-object.yay" data-case="test/from-md/array-item-nested-object.yay">test/from-md/array-item-nested-object.yay</a></div><pre><code>steps:&#10;  - run: {command: &quot;make&quot;}&#10;  - &quot;A plain item after an item holding an object&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-md-array-item-quoted-key"><div class="name">array-item-quoted-key</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-quoted-key.md" data-case="test/from-md/array-item-quoted-key.md">test/from-md/array-item-quoted-key.md</a></div><pre><code>---&#10;people:&#10;  - &quot;full name&quot;: &quot;Ada Lovelace&quot;&#10;    born: 1815&#10;  - born: 1906&#10;    &quot;full name&quot;: &quot;Grace Hopper&quot;&#10;---&#10;Two array items, each an object with a quoted key.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/array-item-quoted-key.yay" data-case="test/from-md/array-item-quoted-key.yay">test/from-md/array-item-quoted-key.yay</a></div><pre><code>content: &quot;Two array items, each an object with a quoted key.\n&quot;&#10;people:&#10;  - {born: 1815, &quot;full name&quot;: &quot;Ada Lovelace&quot;}&#10;  - {born: 1906, &quot;full name&quot;: &quot;Grace Hopper&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-blank-line-missing"><div class="name">blank-line-missing</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/blank-line-missing.md" data-case="test/from-md/blank-line-missing.md">test/from-md/blank-line-missing.md</a></div><pre><code>---&#10;title: &quot;Missing blank line&quot;&#10;---&#10;# Heading&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/blank-line-missing.yay" data-case="test/from-md/blank-line-missing.yay">test/from-md/blank-line-missing.yay</a></div><pre><code>{content: &quot;# Heading\n&quot;, title: &quot;Missing blank line&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-body-rules"><div class="name">body-rules</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/body-rules.md" data-case="test/from-md/body-rules.md">test/from-md/body-rules.md</a></div><pre><code>---&#10;kind: &quot;rules&quot;&#10;---&#10;Above.&#10;&#10;---&#10;&#10;Below a rule.&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/body-rules.yay" data-case="test/from-md/body-rules.yay">test/from-md/body-rules.yay</a></div><pre><code>{content: &quot;Above.\n\n---\n\nBelow a rule.\n---\n&quot;, kind: &quot;rules&quot;}&#10;</code></pre>
</div>
<div class="case nay" id="from-md-content-and-body"><div class="name">content-and-body</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/content-and-body.error" data-case="test/from-md/content-and-body.error">test/from-md/content-and-body.error</a></div><pre><code>&quot;content&quot; is both in the front matter and the body&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/content-and-body.md" data-case="test/from-md/content-and-body.md">test/from-md/content-and-body.md</a></div><pre><code>---&#10;title: &quot;Both&quot;&#10;content: &quot;In the front matter&quot;&#10;---&#10;And in the body.&#10;</code></pre>
</div>
<div class="case yay" id="from-md-content-in-front-matter"><div class="name">content-in-front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/content-in-front-matter.md" data-case="test/from-md/content-in-front-matter.md">test/from-md/content-in-front-matter.md</a></div><pre><code>---&#10;title: &quot;Front&quot;&#10;content: &quot;Held in the front matter.\n&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/content-in-front-matter.yay" data-case="test/from-md/content-in-front-matter.yay">test/from-md/content-in-front-matter.yay</a></div><pre><code>{content: &quot;Held in the front matter.\n&quot;, title: &quot;Front&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-empty"><div class="name">empty</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty.md" data-case="test/from-md/empty.md">test/from-md/empty.md</a></div><pre><code></code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty.yay" data-case="test/from-md/empty.yay">test/from-md/empty.yay</a></div><pre><code>{}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-empty-content"><div class="name">empty-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty-content.md" data-case="test/from-md/empty-content.md">test/from-md/empty-content.md</a></div><pre><code>---&#10;content: &quot;&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty-content.yay" data-case="test/from-md/empty-content.yay">test/from-md/empty-content.yay</a></div><pre><code>{content: &quot;&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-empty-fences"><div class="name">empty-fences</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty-fences.md" data-case="test/from-md/empty-fences.md">test/from-md/empty-fences.md</a></div><pre><code>---&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/empty-fences.yay" data-case="test/from-md/empty-fences.yay">test/from-md/empty-fences.yay</a></div><pre><code>{}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-fence-at-end"><div class="name">fence-at-end</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/fence-at-end.md" data-case="test/from-md/fence-at-end.md">test/from-md/fence-at-end.md</a></div><pre><code>---&#10;title: &quot;No newline after the fence&quot;&#10;---</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/fence-at-end.yay" data-case="test/from-md/fence-at-end.yay">test/from-md/fence-at-end.yay</a></div><pre><code>{title: &quot;No newline after the fence&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-front-matter"><div class="name">front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/front-matter.md" data-case="test/from-md/front-matter.md">test/from-md/front-matter.md</a></div><pre><code>---&#10;title: &quot;Front matter&quot;&#10;tags: [&quot;one&quot;, &quot;two&quot;]&#10;count: 3&#10;---&#10;&#10;# Heading&#10;&#10;Prose.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/front-matter.yay" data-case="test/from-md/front-matter.yay">test/from-md/front-matter.yay</a></div><pre><code>content: &quot;# Heading\n\nProse.\n&quot;&#10;count: 3&#10;tags: [&quot;one&quot;, &quot;two&quot;]&#10;title: &quot;Front matter&quot;&#10;</code></pre>
</div>
<div class="case yay" id="from-md-head-types"><div class="name">head-types</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/head-types.md" data-case="test/from-md/head-types.md">test/from-md/head-types.md</a></div><pre><code>---&#10;big: 12345678901234567890&#10;bytes: &lt;cafe&gt;&#10;---&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/head-types.yay" data-case="test/from-md/head-types.yay">test/from-md/head-types.yay</a></div><pre><code>{big: 12345678901234567890, bytes: &lt;cafe&gt;, content: &quot;Body.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-leading-blank-line"><div class="name">leading-blank-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/leading-blank-line.md" data-case="test/from-md/leading-blank-line.md">test/from-md/leading-blank-line.md</a></div><pre><code>---&#10;content: &quot;\nA body that begins with a blank line.\n&quot;&#10;title: &quot;Leading blank line&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/leading-blank-line.yay" data-case="test/from-md/leading-blank-line.yay">test/from-md/leading-blank-line.yay</a></div><pre><code>{content: &quot;\nA body that begins with a blank line.\n&quot;, title: &quot;Leading blank line&quot;}&#10;</code></pre>
</div>
<div class="case nay" id="from-md-list-head"><div class="name">list-head</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/list-head.error" data-case="test/from-md/list-head.error">test/from-md/list-head.error</a></div><pre><code>in front matter: expected an object (key: value lines), found an array&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/list-head.md" data-case="test/from-md/list-head.md">test/from-md/list-head.md</a></div><pre><code>---&#10;- &quot;a&quot;&#10;- &quot;b&quot;&#10;---&#10;A list head.&#10;</code></pre>
</div>
<div class="case yay" id="from-md-nested-content"><div class="name">nested-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/nested-content.md" data-case="test/from-md/nested-content.md">test/from-md/nested-content.md</a></div><pre><code>---&#10;meta:&#10;  content: &quot;deep&quot;&#10;---&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/nested-content.yay" data-case="test/from-md/nested-content.yay">test/from-md/nested-content.yay</a></div><pre><code>content: &quot;Body.\n&quot;&#10;meta: {content: &quot;deep&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-no-final-newline"><div class="name">no-final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-final-newline.md" data-case="test/from-md/no-final-newline.md">test/from-md/no-final-newline.md</a></div><pre><code>---&#10;title: &quot;Unterminated&quot;&#10;---&#10;&#10;The last line has no newline.</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-final-newline.yay" data-case="test/from-md/no-final-newline.yay">test/from-md/no-final-newline.yay</a></div><pre><code>{content: &quot;The last line has no newline.\n&quot;, title: &quot;Unterminated&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-no-front-matter"><div class="name">no-front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-front-matter.md" data-case="test/from-md/no-front-matter.md">test/from-md/no-front-matter.md</a></div><pre><code># Only prose&#10;&#10;No front matter, so nothing changes.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-front-matter.yay" data-case="test/from-md/no-front-matter.yay">test/from-md/no-front-matter.yay</a></div><pre><code>{content: &quot;# Only prose\n\nNo front matter, so nothing changes.\n&quot;}&#10;</code></pre>
</div>
<div class="case yay" id="from-md-no-front-matter-no-final-newline"><div class="name">no-front-matter-no-final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-front-matter-no-final-newline.md" data-case="test/from-md/no-front-matter-no-final-newline.md">test/from-md/no-front-matter-no-final-newline.md</a></div><pre><code>No front matter, and no final newline.</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/no-front-matter-no-final-newline.yay" data-case="test/from-md/no-front-matter-no-final-newline.yay">test/from-md/no-front-matter-no-final-newline.yay</a></div><pre><code>{content: &quot;No front matter, and no final newline.\n&quot;}&#10;</code></pre>
</div>
<div class="case nay" id="from-md-null-content-and-body"><div class="name">null-content-and-body</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/null-content-and-body.error" data-case="test/from-md/null-content-and-body.error">test/from-md/null-content-and-body.error</a></div><pre><code>&quot;content&quot; is both in the front matter and the body&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/null-content-and-body.md" data-case="test/from-md/null-content-and-body.md">test/from-md/null-content-and-body.md</a></div><pre><code>---&#10;content: null&#10;---&#10;A body beside a null content.&#10;</code></pre>
</div>
<div class="case nay" id="from-md-scalar-head"><div class="name">scalar-head</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/scalar-head.error" data-case="test/from-md/scalar-head.error">test/from-md/scalar-head.error</a></div><pre><code>in front matter: expected an object (key: value lines), found a string&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/scalar-head.md" data-case="test/from-md/scalar-head.md">test/from-md/scalar-head.md</a></div><pre><code>---&#10;&quot;just a string&quot;&#10;---&#10;Body.&#10;</code></pre>
</div>
<div class="case yay" id="from-md-unicode"><div class="name">unicode</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/unicode.md" data-case="test/from-md/unicode.md">test/from-md/unicode.md</a></div><pre><code>---&#10;title: &quot;Café&quot;&#10;---&#10;# Ünïcödé 😀&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/unicode.yay" data-case="test/from-md/unicode.yay">test/from-md/unicode.yay</a></div><pre><code>{content: &quot;# Ünïcödé 😀\n&quot;, title: &quot;Café&quot;}&#10;</code></pre>
</div>
<div class="case nay" id="from-md-unterminated"><div class="name">unterminated</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/unterminated.error" data-case="test/from-md/unterminated.error">test/from-md/unterminated.error</a></div><pre><code>unterminated front matter: no closing `---` line&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/from-md/unterminated.md" data-case="test/from-md/unterminated.md">test/from-md/unterminated.md</a></div><pre><code>---&#10;open: &quot;but never closed&quot;&#10;</code></pre>
</div>
<h2 id="md">Markdown, loose spellings</h2><p>Front matter spelled loosely, and the formatted document it becomes.</p><p class="dim">13 cases in <code>test/md/</code>.</p>
<div class="case yay" id="md-blank-line"><div class="name">blank-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line.md" data-case="test/md/blank-line.md">test/md/blank-line.md</a></div><pre><code>---&#10;title: &quot;Blank line&quot;&#10;---&#10;&#10;One blank line separates the front matter from the content.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line.none.md" data-case="test/md/blank-line.none.md">test/md/blank-line.none.md</a></div><pre><code>---&#10;title: &quot;Blank line&quot;&#10;---&#10;One blank line separates the front matter from the content.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line.spaces.md" data-case="test/md/blank-line.spaces.md">test/md/blank-line.spaces.md</a></div><pre><code>---&#10;title: &quot;Blank line&quot;&#10;---&#10;  	&#10;One blank line separates the front matter from the content.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line.three.md" data-case="test/md/blank-line.three.md">test/md/blank-line.three.md</a></div><pre><code>---&#10;title: &quot;Blank line&quot;&#10;---&#10;&#10;&#10;&#10;One blank line separates the front matter from the content.&#10;</code></pre>
</div>
<div class="case yay" id="md-blank-line-no-content"><div class="name">blank-line-no-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line-no-content.md" data-case="test/md/blank-line-no-content.md">test/md/blank-line-no-content.md</a></div><pre><code>---&#10;title: &quot;Front matter only&quot;&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/blank-line-no-content.trailing.md" data-case="test/md/blank-line-no-content.trailing.md">test/md/blank-line-no-content.trailing.md</a></div><pre><code>---&#10;title: &quot;Front matter only&quot;&#10;---&#10;&#10;&#10;</code></pre>
</div>
<div class="case yay" id="md-body-exact"><div class="name">body-exact</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/body-exact.md" data-case="test/md/body-exact.md">test/md/body-exact.md</a></div><pre><code>---&#10;kind: &quot;exact&quot;&#10;---&#10;&#10;Trailing spaces stay   &#10;	and tabs stay&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/body-exact.plain.md" data-case="test/md/body-exact.plain.md">test/md/body-exact.plain.md</a></div><pre><code>---&#10;kind: &quot;exact&quot;&#10;---&#10;Trailing spaces stay   &#10;	and tabs stay&#10;</code></pre>
</div>
<div class="case yay" id="md-body-rules"><div class="name">body-rules</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/body-rules.loose.md" data-case="test/md/body-rules.loose.md">test/md/body-rules.loose.md</a></div><pre><code>---&#10;kind:  &quot;rules&quot;&#10;---&#10;Above.&#10;&#10;---&#10;&#10;Below a rule.&#10;---&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/body-rules.md" data-case="test/md/body-rules.md">test/md/body-rules.md</a></div><pre><code>---&#10;kind: &quot;rules&quot;&#10;---&#10;&#10;Above.&#10;&#10;---&#10;&#10;Below a rule.&#10;---&#10;</code></pre>
</div>
<div class="case yay" id="md-content-in-front-matter"><div class="name">content-in-front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/content-in-front-matter.md" data-case="test/md/content-in-front-matter.md">test/md/content-in-front-matter.md</a></div><pre><code>---&#10;title: &quot;Front&quot;&#10;---&#10;&#10;Held in the front matter.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/content-in-front-matter.moved.md" data-case="test/md/content-in-front-matter.moved.md">test/md/content-in-front-matter.moved.md</a></div><pre><code>---&#10;title:  &quot;Front&quot;&#10;content: &quot;Held in the front matter.\n&quot;&#10;---&#10;</code></pre>
</div>
<div class="case yay" id="md-empty-front-matter"><div class="name">empty-front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/empty-front-matter.fences.md" data-case="test/md/empty-front-matter.fences.md">test/md/empty-front-matter.fences.md</a></div><pre><code>---&#10;---&#10;# Body&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/empty-front-matter.md" data-case="test/md/empty-front-matter.md">test/md/empty-front-matter.md</a></div><pre><code># Body&#10;</code></pre>
</div>
<div class="case yay" id="md-fenced-rule"><div class="name">fenced-rule</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/fenced-rule.md" data-case="test/md/fenced-rule.md">test/md/fenced-rule.md</a></div><pre><code>---&#10;---&#10;&#10;---&#10;A rule opens the body, so the empty fences stay.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/fenced-rule.plain.md" data-case="test/md/fenced-rule.plain.md">test/md/fenced-rule.plain.md</a></div><pre><code>---&#10;---&#10;---&#10;A rule opens the body, so the empty fences stay.&#10;</code></pre>
</div>
<div class="case yay" id="md-front-matter"><div class="name">front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/front-matter.loose.md" data-case="test/md/front-matter.loose.md">test/md/front-matter.loose.md</a></div><pre><code>---&#10;title:  &quot;Front matter&quot;&#10;tags: [&quot;one&quot;,&quot;two&quot;]&#10;count:3&#10;---&#10;&#10;# Heading&#10;&#10;Prose.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/front-matter.md" data-case="test/md/front-matter.md">test/md/front-matter.md</a></div><pre><code>---&#10;title: &quot;Front matter&quot;&#10;tags: [&quot;one&quot;, &quot;two&quot;]&#10;count: 3&#10;---&#10;&#10;# Heading&#10;&#10;Prose.&#10;</code></pre>
</div>
<div class="case yay" id="md-head-block-string"><div class="name">head-block-string</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/head-block-string.joined.md" data-case="test/md/head-block-string.joined.md">test/md/head-block-string.joined.md</a></div><pre><code>---&#10;title: &quot;Block strings in front matter&quot;&#10;summary: `&#10;  A summary that runs&#10;  to two lines.&#10;author: &quot;Ada Lovelace&quot;&#10;notes: `&#10;  The last field.&#10;---&#10;&#10;# Heading&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/head-block-string.md" data-case="test/md/head-block-string.md">test/md/head-block-string.md</a></div><pre><code>---&#10;title: &quot;Block strings in front matter&quot;&#10;summary: `&#10;  A summary that runs&#10;  to two lines.&#10;&#10;author: &quot;Ada Lovelace&quot;&#10;notes: `&#10;  The last field.&#10;---&#10;&#10;# Heading&#10;</code></pre>
</div>
<div class="case yay" id="md-head-comments"><div class="name">head-comments</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/head-comments.loose.md" data-case="test/md/head-comments.loose.md">test/md/head-comments.loose.md</a></div><pre><code>---&#10;# A comment in the head&#10;author:  &quot;kris&quot;  # trailing comment&#10;---&#10;Body.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/head-comments.md" data-case="test/md/head-comments.md">test/md/head-comments.md</a></div><pre><code>---&#10;# A comment in the head&#10;author: &quot;kris&quot;  # trailing comment&#10;---&#10;&#10;Body.&#10;</code></pre>
</div>
<div class="case yay" id="md-no-front-matter"><div class="name">no-front-matter</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/no-front-matter.md" data-case="test/md/no-front-matter.md">test/md/no-front-matter.md</a></div><pre><code># Only prose&#10;&#10;No front matter, so nothing changes.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/no-front-matter.plain.md" data-case="test/md/no-front-matter.plain.md">test/md/no-front-matter.plain.md</a></div><pre><code># Only prose&#10;&#10;No front matter, so nothing changes.&#10;</code></pre>
</div>
<div class="case yay" id="md-reference"><div class="name">reference</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/reference.loose.md" data-case="test/md/reference.loose.md">test/md/reference.loose.md</a></div><pre><code>---&#10;home:  &lt;https://kriskowal.com/&gt;&#10;thumb: &lt;https://example.com/cat.png&gt;(image/png)&#10;links: [&lt;mailto:kris@example.com&gt;, &lt;urn:isbn:0451450523&gt;]&#10;---&#10;&#10;The front matter holds references as YAY does.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/reference.md" data-case="test/md/reference.md">test/md/reference.md</a></div><pre><code>---&#10;home: &lt;https://kriskowal.com/&gt;&#10;thumb: &lt;https://example.com/cat.png&gt; (image/png)&#10;links: [&lt;mailto:kris@example.com&gt;, &lt;urn:isbn:0451450523&gt;]&#10;---&#10;&#10;The front matter holds references as YAY does.&#10;</code></pre>
</div>
<div class="case yay" id="md-tagged"><div class="name">tagged</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/tagged.loose.md" data-case="test/md/tagged.loose.md">test/md/tagged.loose.md</a></div><pre><code>---&#10;duration: 1  (ms)&#10;where: (point)&#10;  x: 1&#10;  y: 2&#10;kinds: [1(a)(b), &quot;c&quot; (d\)e)]&#10;---&#10;&#10;The front matter holds tags as YAY does.&#10;</code></pre>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/md/tagged.md" data-case="test/md/tagged.md">test/md/tagged.md</a></div><pre><code>---&#10;duration: 1 (ms)&#10;where: (point)&#10;  x: 1&#10;  y: 2&#10;kinds: [1 (a) (b), &quot;c&quot; (d\)e)]&#10;---&#10;&#10;The front matter holds tags as YAY does.&#10;</code></pre>
</div>
<h2 id="nmd">Markdown that is not Mehdown</h2><p>Markdown the reader refuses.</p><p class="dim">13 cases in <code>test/nmd/</code>.</p>
<div class="case yay" id="nmd-bare-string"><div class="name">bare-string</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/bare-string.md" data-case="test/nmd/bare-string.md">test/nmd/bare-string.md</a></div><pre><code>---&#10;title: bare&#10;---&#10;&#10;x&#10;</code></pre>
</div>
<div class="case yay" id="nmd-blank-line-no-content"><div class="name">blank-line-no-content</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/blank-line-no-content.md" data-case="test/nmd/blank-line-no-content.md">test/nmd/blank-line-no-content.md</a></div><pre><code>---&#10;title: &quot;Front matter only&quot;&#10;---&#10;&#10;</code></pre>
</div>
<div class="case yay" id="nmd-blank-line-spaces"><div class="name">blank-line-spaces</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/blank-line-spaces.md" data-case="test/nmd/blank-line-spaces.md">test/nmd/blank-line-spaces.md</a></div><pre><code>---&#10;title: &quot;Spaces&quot;&#10;---&#10;  &#10;The blank line holds spaces.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-content-and-body"><div class="name">content-and-body</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/content-and-body.md" data-case="test/nmd/content-and-body.md">test/nmd/content-and-body.md</a></div><pre><code>---&#10;title: &quot;Both&quot;&#10;content: &quot;In the front matter&quot;&#10;---&#10;&#10;And in the body.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-empty-fences-no-blank-line"><div class="name">empty-fences-no-blank-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/empty-fences-no-blank-line.md" data-case="test/nmd/empty-fences-no-blank-line.md">test/nmd/empty-fences-no-blank-line.md</a></div><pre><code>---&#10;---&#10;Empty fences and no blank line.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-list-head"><div class="name">list-head</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/list-head.md" data-case="test/nmd/list-head.md">test/nmd/list-head.md</a></div><pre><code>---&#10;- &quot;a&quot;&#10;- &quot;b&quot;&#10;---&#10;&#10;A list head.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-no-blank-line"><div class="name">no-blank-line</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/no-blank-line.md" data-case="test/nmd/no-blank-line.md">test/nmd/no-blank-line.md</a></div><pre><code>---&#10;title: &quot;No blank line&quot;&#10;---&#10;The content begins on the line after the closing fence.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-no-final-newline"><div class="name">no-final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/no-final-newline.md" data-case="test/nmd/no-final-newline.md">test/nmd/no-final-newline.md</a></div><pre><code>---&#10;title: &quot;Unterminated&quot;&#10;---&#10;&#10;The last line has no newline.</code></pre>
</div>
<div class="case yay" id="nmd-no-front-matter-no-final-newline"><div class="name">no-front-matter-no-final-newline</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/no-front-matter-no-final-newline.md" data-case="test/nmd/no-front-matter-no-final-newline.md">test/nmd/no-front-matter-no-final-newline.md</a></div><pre><code>No front matter, and no final newline.</code></pre>
</div>
<div class="case yay" id="nmd-space-after-colon"><div class="name">space-after-colon</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/space-after-colon.md" data-case="test/nmd/space-after-colon.md">test/nmd/space-after-colon.md</a></div><pre><code>---&#10;title:  &quot;two spaces&quot;&#10;---&#10;&#10;x&#10;</code></pre>
</div>
<div class="case yay" id="nmd-two-blank-lines"><div class="name">two-blank-lines</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/two-blank-lines.md" data-case="test/nmd/two-blank-lines.md">test/nmd/two-blank-lines.md</a></div><pre><code>---&#10;title: &quot;Two blank lines&quot;&#10;---&#10;&#10;&#10;Two blank lines before the content.&#10;</code></pre>
</div>
<div class="case yay" id="nmd-unterminated"><div class="name">unterminated</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/unterminated.md" data-case="test/nmd/unterminated.md">test/nmd/unterminated.md</a></div><pre><code>---&#10;x: &quot;y&quot;&#10;</code></pre>
</div>
<div class="case yay" id="nmd-yaml-date"><div class="name">yaml-date</div>
<div class="label"><a class="src" href="https://github.com/kriskowal/yay/blob/main/test/nmd/yaml-date.md" data-case="test/nmd/yaml-date.md">test/nmd/yaml-date.md</a></div><pre><code>---&#10;created: 2026-10-10&#10;---&#10;&#10;x&#10;</code></pre>
</div>

<p class="dim">Generated by <code>www/ref/gen.py</code> from the YAY test corpus. Each example is a file under <code>test/</code>, linked beside it.</p>
