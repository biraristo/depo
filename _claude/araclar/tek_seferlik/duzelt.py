import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from kategori import kategori
from kararlar import ALT, HEDEF, ILISKI, SABLON, statu_karar, NOT_BILINMEZ, NOT_IKTIBAS, NOT_SUPHELI

A = sys.argv[1]
STA = {"Mevcut", "İktibas", "Tercüme", "Kayıp", "Şüpheli", "Reddedilen"}
ROMA = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII".split(), 1)}
DURUM = {'—': 'yok', 'tespit edilmedi': 'yok', 'atif': 'var', 'kaynak': 'var'}
log = collections.defaultdict(list)

def dump(j, path, orig):
    for ind in (2, 1, 4, None):
        for ea in (False, True):
            s = json.dumps(j, ensure_ascii=ea, indent=ind)
            if json.dumps(json.loads(orig), ensure_ascii=ea, indent=ind) in (orig, orig.rstrip('\n')):
                out = json.dumps(j, ensure_ascii=ea, indent=ind)
                open(path, 'w', encoding='utf-8').write(out + ('\n' if orig.endswith('\n') else ''))
                return
    open(path, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, indent=2) + '\n')

def md_sub_once(md, old, new, start=0, window=None):
    i = md.find(old, start, (start + window) if window else len(md))
    if i < 0: return md, False
    return md[:i] + new + md[i + len(old):], True

for d in sorted(os.listdir(A)):
    p = f'{A}/{d}/{d}.json'
    if not os.path.exists(p): continue
    orig = open(p, encoding='utf-8').read(); j = json.loads(orig)
    mdp = f'{A}/{d}/{d}.md'; md = open(mdp, encoding='utf-8').read(); md0 = md
    L = log[d].append

    # 1. sablon_tipi
    if d in SABLON and j['sablon_tipi'] not in {'polimat','doga-mat','islami-ilimler','dil-edebiyat','cografya'}:
        old = j['sablon_tipi']; j['sablon_tipi'] = SABLON[d]; L(f'sablon_tipi {old} -> {SABLON[d]}')
        md, ok = md_sub_once(md, f'/ {old}', f'/ {SABLON[d]}')
        if not ok: L('  ! md şablon satırı bulunamadı')

    # 2. yuzyil_hicri
    if not isinstance(j['yuzyil_hicri'], int):
        old = j['yuzyil_hicri']; j['yuzyil_hicri'] = 5; L(f'yuzyil_hicri {old!r} -> 5 (vefat yüzyılı; aralık donem alanında korunuyor)')

    # 3. ilişkiler
    for r in j['iliskiler']:
        if not r.get('hedef'):
            r['hedef'] = HEDEF[(d, r['ad'])]; L(f"iliski hedef boş -> {r['hedef']} ({r['ad']})")
        k0 = r.get('kategori'); tur = r.get('tur', '')
        n = None
        for (dd, tt, ad), v in ILISKI.items():
            if dd == d and tt == tur and r.get('ad', '').startswith(ad): n = v; break
        if n is None:
            n, why = kategori(k0, tur)
            if n is None and k0 in ('etki', 'etkiledigi'): n = 'islam-etki'
        if n is None: raise SystemExit(f'karar yok: {d} {k0} {tur}')
        if n != k0:
            r['kategori'] = n
            md, _ = md_sub_once(md, f'[{k0} / {tur}', f'[{n} / {tur}')
            L(f"iliski {r['hedef']}: {k0} -> {n} ({tur})")

    # 4. kuramsal_kopus
    for k in j['kuramsal_kopus']:
        extra = [x for x in k if x not in ('konu', 'oncul', 'katki', 'modern', 'sonraki', 'gas')]
        if extra:
            vals = {k[x] for x in extra}
            assert len(vals) == 1, (d, k)
            if 'katki' in k: assert k['katki'] in vals
            v = vals.pop()
            new = {}
            for x, y in k.items():
                if x in extra:
                    if 'katki' not in new: new['katki'] = v
                elif x == 'sonraki': new['modern'] = y
                else: new[x] = y
            k.clear(); k.update(new)
        elif 'sonraki' in k:
            assert 'modern' not in k
            new = {('modern' if x == 'sonraki' else x): y for x, y in k.items()}
            k.clear(); k.update(new)
    order = ['konu', 'oncul', 'katki', 'modern', 'gas']
    j['kuramsal_kopus'] = [{x: k[x] for x in order if x in k} for k in j['kuramsal_kopus']]

    # 5. cilt_matrisi
    for c in j['cilt_matrisi']:
        if isinstance(c['cilt'], str): c['cilt'] = ROMA[c['cilt'].strip()]
        if c['durum'] in DURUM:
            L(f"cilt {c['cilt']} durum {c['durum']!r} -> {DURUM[c['durum']]}"); c['durum'] = DURUM[c['durum']]

    # 6. eserler
    for e in j['eserler']:
        if 'nushalar' not in e: e['nushalar'] = []; L(f"eser {e['no']} nushalar alanı eklendi (boş)")
        if 'nesir_tercume' not in e: e['nesir_tercume'] = ''; L(f"eser {e['no']} nesir_tercume alanı eklendi (boş)")
        if e['statu'] not in STA:
            old = e['statu']; new, tip = statu_karar(d, e)
            notlar = []
            if 'kayit' in tip: notlar.append(f'Özgün kayıt türü: {old}.')
            if tip == 'belirsiz':
                notlar.append({'Kayıp': NOT_BILINMEZ, 'İktibas': NOT_IKTIBAS, 'Şüpheli': NOT_SUPHELI}[new])
            elif 'bilinmez' in tip: notlar.append(NOT_BILINMEZ)
            e['ozet'] = ' '.join(notlar) + (' ' + e['ozet'] if e['ozet'] else '')
            e['statu'] = new
            L(f"eser {e['no']} statu {old} -> {new}")
            # md: eser başlığından sonra gelen ilk statü etiketini değiştir
            m = re.search(r'^#+ *' + str(e['no']) + r'\. ', md, re.M)
            if m:
                lab = f'{new} ({old})' if old != 'Belirsiz' else f"{new} (akıbeti GAS'ta belirtilmiyor)"
                seg_end = md.find('\n#', m.end())
                seg = md[m.end(): seg_end if seg_end > 0 else len(md)]
                cand = [f'**Statü:** {old}', f'· {old}']
                for c in cand:
                    if c in seg:
                        seg2 = seg.replace(c, c.replace(old, lab), 1)
                        md = md[:m.end()] + seg2 + md[m.end() + len(seg):]; break
                else: L(f'  ! md statü etiketi bulunamadı eser {e["no"]}')
            else: L(f'  ! md eser başlığı bulunamadı {e["no"]}')

    # 7. alt_baslik
    for k in j['katkilar']:
        if not k.get('alt_baslik'):
            k['alt_baslik'] = ALT[d][k['no']]; L(f"katki {k['no']} alt_baslik eklendi")
            h = f"### {k['baslik']}\n"
            i = md.find(h)
            if i >= 0:
                md = md[:i + len(h)] + f"\n*{k['alt_baslik']}*\n" + md[i + len(h):]
            else: L(f'  ! md katkı başlığı bulunamadı {k["no"]}')

    dump(j, p, orig)
    if md != md0: open(mdp, 'w', encoding='utf-8').write(md)

    # 8. durum.json sayımları
    sp = f'{A}/{d}/durum.json'; so = open(sp, encoding='utf-8').read(); s = json.loads(so)
    if s.get('eser_sayisi') != len(j['eserler']) or s.get('katki_sayisi') != len(j['katkilar']):
        L(f"durum sayım {s.get('eser_sayisi')}/{s.get('katki_sayisi')} -> {len(j['eserler'])}/{len(j['katkilar'])}")
        s['eser_sayisi'] = len(j['eserler']); s['katki_sayisi'] = len(j['katkilar'])
        dump(s, sp, so)

json.dump(log, open(f'{ARAC}/log.json', 'w'), ensure_ascii=False, indent=1)
print(sum(len(v) for v in log.values()), 'değişiklik;', len(log), 'madde')
for d, v in log.items():
    w = [x for x in v if '!' in x]
    if w: print(d, w[:5])
