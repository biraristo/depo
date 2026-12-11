# Kullanım: birlestir.py <depo> <slug>...   _claude/is/<slug>/sonuc.json -> depo
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json, re, sys, os, datetime
R = sys.argv[1]
KEYS = ["baslik", "alt_baslik", "alan", "metin", "dayanak_turu", "dayanak", "onculler", "ihtiyat_kaydi", "sonraki_etki", "gas"]
ROM = r'(?:XVII|XVI|XV|XIV|XIII|XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)'
GASRX = re.compile(r'GAS ' + ROM + r', \d')
ok_all = True

def dump(j, path, orig):
    for ind in (2, 1, 4, None):
        for ea in (False, True):
            if json.dumps(json.loads(orig), ensure_ascii=ea, indent=ind) in (orig, orig.rstrip('\n')):
                open(path, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=ea, indent=ind) + ('\n' if orig.endswith('\n') else ''))
                return
    open(path, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, indent=2) + '\n')

def md_katki(k):
    return (f"### {k['no']}. {k['baslik']} — *{k['alt_baslik']}* (`{k['alan']}`)\n\n{k['metin']}\n\n"
            f"- **Dayanak ({k['dayanak_turu']}):** {k['dayanak']}\n- **Öncüller:** {k['onculler']}\n"
            f"- **Sezgin'in İhtiyat Kaydı:** {k['ihtiyat_kaydi']}\n- **Sonraki Etki:** {k['sonraki_etki']}\n"
            f"- **GAS:** {k['gas']}\n\n")

for slug in sys.argv[2:]:
    sp = f'{IS}/{slug}/sonuc.json'
    rep = []
    try: S = json.load(open(sp, encoding='utf-8'))
    except Exception as e: print(slug, 'SONUÇ YOK/BOZUK', e); ok_all = False; continue
    p = f'{R}/alimler/{slug}/{slug}.json'; orig = open(p, encoding='utf-8').read(); j = json.loads(orig)
    mdp = f'{R}/alimler/{slug}/{slug}.md'; md = open(mdp, encoding='utf-8').read()
    n0 = len(j['katkilar'])
    # 1. düzeltmeler (yalnız birebir eşleşen)
    nd = 0
    for d in S.get('duzeltmeler', []):
        sec = d.get('bolum'); no = d.get('no'); al = d.get('alan')
        arr = j.get(sec, [])
        it = next((x for x in arr if x.get('no') == no), None)
        if it is None or it.get(al) != d.get('eski') or not d.get('yeni'):
            rep.append(f"düzeltme atlandı ({sec} {no} {al}): eski değer eşleşmedi"); continue
        it[al] = d['yeni']; nd += 1
        if isinstance(d['eski'], str) and d['eski'] in md and len(d['eski']) > 6:
            md = md.replace(d['eski'], d['yeni'], 1)
        rep.append(f"düzeltme {sec} {no} {al}: {d['eski']} -> {d['yeni']} ({d.get('gerekce','')})")
    # 2. eklemeler
    ne = 0
    for e in S.get('eklemeler', []):
        it = next((x for x in j['katkilar'] if x.get('no') == e.get('no')), None)
        al = e.get('alan', 'metin')
        if it is None or al not in KEYS or not e.get('ek'): rep.append(f"ekleme atlandı: {e.get('no')}"); continue
        old = it[al]; it[al] = old.rstrip() + ' ' + e['ek'].strip(); ne += 1
        if old and old in md: md = md.replace(old, it[al], 1)
        rep.append(f"ekleme katkı {e['no']} ({al})")
    # 3. yeni katkılar
    yeni = []
    for k in S.get('yeni_katkilar', []):
        miss = [x for x in KEYS if not str(k.get(x, '')).strip()]
        if miss: rep.append(f"yeni katkı atlandı ({k.get('baslik')}): boş {miss}"); continue
        if not GASRX.search(k['gas']) or re.search(r'\b(TR|PDF)\b', k['gas']):
            rep.append(f"yeni katkı atlandı ({k['baslik']}): atıf biçimi {k['gas']}"); continue
        if any(k['baslik'].strip().lower() == x['baslik'].strip().lower() for x in j['katkilar']):
            rep.append(f"yeni katkı atlandı ({k['baslik']}): aynı başlık var"); continue
        kk = {'no': len(j['katkilar']) + 1}; kk.update({x: k[x].strip() for x in KEYS})
        j['katkilar'].append(kk); yeni.append(kk)
    if yeni:
        m = next((x for x in re.finditer(r'^## [^\n]*$', md, re.M) if not re.search(r'öne çıkan', x.group(0), re.I) and re.search(r'Bilimsel Katk|[Kk]atkılar|[Kk]atkıları', x.group(0))), None)
        if m:
            nxt = re.compile(r'^## ', re.M).search(md, m.end())
            pos = nxt.start() if nxt else len(md)
            md = md[:pos].rstrip('\n') + '\n\n' + ''.join(md_katki(k) for k in yeni) + md[pos:]
        else:
            md = md.rstrip('\n') + '\n\n## Bilimsel Katkılar (ek)\n\n' + ''.join(md_katki(k) for k in yeni)
            rep.append('md: katkı bölümü bulunamadı, sona eklendi')
    dump(j, p, orig); open(mdp, 'w', encoding='utf-8').write(md)
    # 4. durum.json
    dp = f'{R}/alimler/{slug}/durum.json'; do = open(dp, encoding='utf-8').read(); dj = json.loads(do)
    dj['eser_sayisi'] = len(j['eserler']); dj['katki_sayisi'] = len(j['katkilar'])
    if dj.get('claude_durum') != 'tamamlandi': dj['claude_durum'] = 'incelendi'
    dj['claude_guncelleme'] = datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    dump(dj, dp, do)
    # 5. inceleme notu
    ip = f'{R}/alimler/{slug}/claude_inceleme.md'
    head = '' if os.path.exists(ip) else f"# Claude İncelemesi — {j['ad_kisa']}\n"
    with open(ip, 'a', encoding='utf-8') as f:
        f.write(f"{head}\n## Bilimsel katkı taraması (2026-12-11)\n\n17 cildin tamamında âlimin adının geçtiği ve maddede atıf verilmemiş paragraflar tarandı. "
                f"Katkı sayısı {n0} → {len(j['katkilar'])} (yeni {len(yeni)}), mevcut katkılara ekleme {ne}, atıf düzeltmesi {nd}.\n\n")
        if yeni: f.write('Yeni katkılar:\n' + ''.join(f"- {k['no']}. {k['baslik']} ({k['gas']})\n" for k in yeni) + '\n')
        if S.get('notlar'): f.write(f"Notlar: {S['notlar']}\n")
        skip = [r for r in rep if 'atlandı' in r]
        if skip: f.write('Uygulanmayan öneriler:\n' + ''.join(f'- {r}\n' for r in skip))
    print(f"{slug}: katkı {n0}->{len(j['katkilar'])} ekleme={ne} düzeltme={nd} atlanan={sum('atlandı' in r for r in rep)}")
    for r in rep:
        if 'atlandı' in r: print('   ', r)
