import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,sys,subprocess,re
R=sys.argv[1]
chk=subprocess.run(['python3','-I',f'{ARAC}/atifdogrula.py',R]+sys.argv[2:],capture_output=True,text=True).stdout.splitlines()[1:]
for slug in sys.argv[2:]:
    j=json.load(open(f'{R}/alimler/{slug}/{slug}.json',encoding='utf-8'))
    out=[f"# {j['ad_kisa']} ({slug}) — mevcut katkılar: {len(j['katkilar'])}"]
    for k in j['katkilar']:
        out.append(f"[{k['no']}] {k['baslik']} | {k['alan']} | gas: {k['gas']}\n    {k['metin'][:220]}…")
    out.append('\n# Eserler (no: ad | gas) — yalnız atıf düzeltmesi için')
    for e in j['eserler']: out.append(f"{e['no']}: {e['ad'][:70]} | gas: {e['gas']}")
    out.append('\n# Adaş uyarıları: '+'; '.join(a.get('ad','') for a in j.get('adas_uyarisi',[])))
    open(f'{IS}/{slug}/mevcut.txt','w',encoding='utf-8').write('\n'.join(out))
    k=[l for l in chk if l.startswith(slug+' ')]
    open(f'{IS}/{slug}/kontrol.txt','w',encoding='utf-8').write('\n'.join(k) if k else 'Sorunlu atıf yok.')
    print(slug, len(out), 'satır; kontrol', len(k))
