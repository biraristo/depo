# Kullanım: goruntuleyici.py <depo>  — alimler/*/<slug>.json'lardan index.html + GAS_Alimler_Goruntuleyici.html gömülü verisini yeniden üretir
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import sys, json, gzip, base64, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gomulu import oku, backlinks
R = sys.argv[1]
h = open(f'{R}/index.html', encoding='utf-8').read(); m, db = oku(h)
order = [x['id'] for x in json.load(open(f'{R}/alimler/ilk_100_alim.json', encoding='utf-8'))]
var = [d for d in sorted(os.listdir(f'{R}/alimler')) if os.path.exists(f'{R}/alimler/{d}/{d}.json')]
sira = [s for s in order if s in var] + [s for s in db['sira'] if s in var and s not in order] + [s for s in var if s not in order and s not in db['sira']]
db['sira'] = sira
db['alimler'] = {s: json.load(open(f'{R}/alimler/{s}/{s}.json', encoding='utf-8')) for s in sira}
db['backlinks'] = backlinks(db['alimler'], sira)
db['sehirler_koordinat'] = json.load(open(f'{R}/alimler/sehirler_koordinat.json', encoding='utf-8'))
for s in sira:
    for kk, f in (('claude', 'claude_inceleme.md'), ('chatgpt', 'chatgpt_katki.md')):
        p = f'{R}/alimler/{s}/{f}'
        if os.path.exists(p): db['incelemeler'].setdefault(s, {})[kk] = open(p, encoding='utf-8').read()
raw = json.dumps(db, ensure_ascii=False, separators=(',', ':')).encode()
b64 = base64.b64encode(gzip.compress(raw, compresslevel=9, mtime=0)).decode()
h2 = h[:m.start(1)] + b64 + h[m.end(1):]
for f in ('index.html', 'GAS_Alimler_Goruntuleyici.html'): open(f'{R}/{f}', 'w', encoding='utf-8').write(h2)
print('görüntüleyici:', len(sira), 'âlim')
