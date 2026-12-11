from shell import page
body = r"""
<div class="head"><div><p class="eyebrow">Off the map</p><h1>Nothing <em>here</em></h1><p class="lede">That page does not exist or has moved. The battlefield is this way.</p></div></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn pri" href="/game">Play solo</a><a class="btn" href="/">Back to the front page</a></div>
"""
page('moneyfront-404.html', 'Moneyfront Not found', '', body, '', '')
