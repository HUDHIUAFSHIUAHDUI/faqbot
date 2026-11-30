"""Build my-pay.html: the personal pay & residuals tracker.

Reuses the commission tracker's design (styles, logo, marble background), its pay math
(tracker/commission.js) and the current commission schedule from tracker/rates.json.
Run tracker/make_rates.py first when a new commission schedule arrives.
"""
import base64
import json
import pathlib

here = pathlib.Path(__file__).resolve().parent
tracker = here.parent / 'tracker'
read = lambda p: p.read_text(encoding='utf-8')

page = read(here / 'template.html')
tpl = read(tracker / 'template.html')
base_css = tpl[tpl.index('<style>') + len('<style>'):tpl.index('</style>')]
page = page.replace('/*BASE_CSS*/', base_css)
page = page.replace('/*MARBLE*/', 'data:image/jpeg;base64,' + base64.b64encode((tracker / 'marble.jpg').read_bytes()).decode())
logo = 'data:image/jpeg;base64,' + base64.b64encode((tracker / 'logo.jpg').read_bytes()).decode()
page = page.replace('<!--LOGO-->', '<img class="logo" src="' + logo + '" alt="National Closers Collective logo" width="84" height="84">')
page = page.replace('/*COMMISSION_JS*/', read(tracker / 'commission.js'))
current = [r for r in json.loads(read(tracker / 'rates.json')) if not r.get('old')]
page = page.replace('/*RATES*/', json.dumps(current, separators=(',', ':')))
url_file = here / 'url.txt'
page = page.replace('/*SELF_URL*/', read(url_file).strip() if url_file.exists() else 'the tracker link Claude gave you')
(here / 'my-pay.html').write_text(page, encoding='utf-8')
print('built my-pay.html', len(page), 'bytes,', len(current), 'products')
