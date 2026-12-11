# Her katkı/eser gas atfında, atıf verilen sayfaların en az birinde âlimin adı geçiyor mu?
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,re,sys,pickle,glob,os
sys.path.insert(0,ARAC)
R=sys.argv[1]
V=__import__('onbellek').yukle()
from importlib import util
spec=util.spec_from_file_location('c2',f'{ARAC}/cikar2.py')
src=open(f'{ARAC}/cikar2.py').read()
pages_src=src[src.index('ROMA='):src.index('L={x')]
exec(pages_src)
PAGE={}
for v,rows in V.items():
    for page,ms,p,n in rows:
        for pg in ([page] if page!='?' else [])+ms:
            PAGE.setdefault((v,int(pg)),[]).append(n)
L={x['id']:x for x in json.load(open(f'{R}/alimler/ilk_100_alim.json'))}
tot=bad=0; out=[]
for slug in sys.argv[2:]:
    j=json.load(open(os.environ.get('GAS_TEK_JSON') or f'{R}/alimler/{slug}/{slug}.json',encoding='utf-8'))
    rx=re.compile(L[slug]['sorgu'])
    for sec in ('katkilar','eserler'):
        for k in j[sec]:
            ps=pages(k.get('gas',''))
            if not ps: continue
            tot+=1
            ok=any(rx.search(n) for p in ps for x in [(p[0],p[1]-1),p,(p[0],p[1]+1)] for n in PAGE.get(x,[]))
            if not ok: bad+=1; out.append(f"{slug} {sec[:5]} {k.get('no')}: {k.get('gas')}")
print(f'atıf={tot} isimsiz={bad}'); print('\n'.join(out[:40]))
