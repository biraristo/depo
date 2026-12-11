# Kullanım: yerlestir.py <depo> <slug>...  — _claude/is/<slug>/<slug>.json -> depo; md, durum, liste, görüntüleyici
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json, os, sys, shutil, subprocess, datetime, gzip, base64
sys.path.insert(0, ARAC)
from gomulu import oku, backlinks
R = sys.argv[1]; slugs = sys.argv[2:]
now = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
for slug in slugs:
    src = f'{IS}/{slug}/{slug}.json'
    j = json.load(open(src, encoding='utf-8'))
    d = f'{R}/alimler/{slug}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/{slug}.json', 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, indent=2) + '\n')
    subprocess.run(['python3', '-I', f'{ARAC}/mdyaz.py', R, slug], check=True, stdout=subprocess.DEVNULL)
    dp = f'{d}/durum.json'
    du = json.load(open(dp, encoding='utf-8')) if os.path.exists(dp) else {"id": slug, "ad": j['ad_kisa'], "gemini_durum": "bekliyor", "claude_durum": "bekliyor", "chatgpt_durum": "bekliyor"}
    du.update({"claude_durum": "tamamlandi", "claude_guncelleme": now,
               "notlar": "Claude iş hattı (2026-12-11): betikle 17 ciltten çıkarım → Sonnet yazar ajan → betik denetimi (şema, enum, slug, sayfa-isim doğrulaması) → ana ajan son kontrolü. .md JSON'dan betikle üretildi.",
               "eser_sayisi": len(j['eserler']), "katki_sayisi": len(j['katkilar'])})
    open(dp, 'w', encoding='utf-8').write(json.dumps(du, ensure_ascii=False, indent=2) + '\n')
    for lf in ('ilk_100_alim.json', 'bilim_oncelikli_41.json'):
        p = f'{R}/alimler/{lf}'
        if not os.path.exists(p): continue
        L = json.load(open(p, encoding='utf-8'))
        for x in L:
            if x['id'] == slug: x['durum'] = 'tamamlandi'
        open(p, 'w', encoding='utf-8').write(json.dumps(L, ensure_ascii=False, indent=2) + '\n')
    print(slug, 'yerleştirildi:', len(j['katkilar']), 'katkı,', len(j['eserler']), 'eser')
# görüntüleyici
h = open(f'{R}/index.html', encoding='utf-8').read()
m, db = oku(h)
order = [x['id'] for x in json.load(open(f'{R}/alimler/ilk_100_alim.json', encoding='utf-8'))]
for s in slugs:
    if s not in db['sira']: db['sira'].append(s)
db['sira'] = [s for s in order if s in db['sira']] + [s for s in db['sira'] if s not in order]
db['alimler'] = {s: json.load(open(f'{R}/alimler/{s}/{s}.json', encoding='utf-8')) for s in db['sira']}
db['backlinks'] = backlinks(db['alimler'], db['sira'])
for s in db['sira']:
    for kk, f in (('claude', 'claude_inceleme.md'), ('chatgpt', 'chatgpt_katki.md')):
        p = f'{R}/alimler/{s}/{f}'
        if os.path.exists(p): db['incelemeler'].setdefault(s, {})[kk] = open(p, encoding='utf-8').read()
raw = json.dumps(db, ensure_ascii=False, separators=(',', ':')).encode()
b64 = base64.b64encode(gzip.compress(raw, compresslevel=9, mtime=0)).decode()
h2 = h[:m.start(1)] + b64 + h[m.end(1):]
for f in ('index.html', 'GAS_Alimler_Goruntuleyici.html'): open(f'{R}/{f}', 'w', encoding='utf-8').write(h2)
print('görüntüleyici:', len(db['sira']), 'âlim')
