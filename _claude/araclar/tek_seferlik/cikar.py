# Kullanım: cikar.py <depo> <slug> [ek_regex]  -> _claude/is/<slug>/ham.txt
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import json,re,sys,os,unicodedata
R=sys.argv[1]; slug=sys.argv[2]
L={x['id']:x for x in json.load(open(f'{R}/alimler/ilk_100_alim.json'))}
pat=L[slug]['sorgu'] + ('|'+sys.argv[3] if len(sys.argv)>3 else '')
def norm(s):
    s=s.replace('ı','i').replace('İ','i')
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r"[‘’'ʿʾ`´]",'',s.lower())
    return s
rx=re.compile(pat)
os.makedirs(f'{IS}/{slug}',exist_ok=True)
out=[];n=0
for v in range(1,18):
    t=open(f'{R}/metin/cilt_{v:02d}.md',encoding='utf-8').read()
    paras=re.split(r'\n\s*\n',t)
    page='?'
    for i,p in enumerate(paras):
        ms=re.findall(r'\[(\d{1,4})\]',p)
        if rx.search(norm(p)):
            pg=page
            ctx=p.strip()
            # bir sonraki paragrafı da bağlam olarak ekle (kısa ise)
            out.append(f'=== GAS {v} s.{pg}{("→"+ms[-1]) if ms else ""}\n{ctx}')
            n+=1
        if ms: page=ms[-1]
open(f'{IS}/{slug}/ham.txt','w',encoding='utf-8').write('\n'.join(out))
print(slug,n,'paragraf',sum(len(x) for x in out)//1000,'KB')
