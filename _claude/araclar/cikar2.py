# Kullanım: cikar2.py <depo> <slug> [slug...]   -> _claude/is/<slug>/{yeni.txt,kapsam.txt}
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,re,sys,os,unicodedata,pickle
R=sys.argv[1]
def norm(s):
    s=s.replace('ı','i').replace('İ','i')
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[‘’'ʿʾ`´]",'',s.lower())
C=f'{IS}/_cache.pkl'
if os.path.exists(C): V=pickle.load(open(C,'rb'))
else:
    V={}
    for v in range(1,18):
        t=open(f'{R}/metin/cilt_{v:02d}.md',encoding='utf-8').read()
        ps=re.split(r'\n\s*\n',t); page='?'; rows=[]
        for p in ps:
            ms=re.findall(r'\[(\d{1,4})\]',p)
            rows.append((page,ms,p.strip(),norm(p)))
            if ms: page=ms[-1]
        V[v]=rows
    os.makedirs(IS,exist_ok=True); pickle.dump(V,open(C,'wb'))
ROMA={r:i for i,r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII".split(),1)}
def pages(gas):
    # "GAS VI, 151–154; VII, 206, 242–244" -> {(6,151),(6,152)...}
    out=set(); cur=None
    for tok in re.split(r'[;,]',gas.replace('GAS','')):
        tok=tok.strip()
        m=re.match(r'^(X{0,1}(?:IX|IV|V?I{0,3}))\b\s*(.*)$',tok)
        if m and m.group(1) and m.group(1) in ROMA:
            cur=ROMA[m.group(1)]; tok=m.group(2).strip()
        for a,b in re.findall(r'(\d+)\s*(?:[–-]\s*(\d+))?',tok):
            if cur:
                a=int(a); b=int(b) if b else a
                if b<a: b=a
                for x in range(a,min(b,a+40)+1): out.add((cur,x))
    return out
L={x['id']:x for x in json.load(open(f'{R}/alimler/ilk_100_alim.json'))}
for slug in sys.argv[2:]:
    j=json.load(open(f'{R}/alimler/{slug}/{slug}.json',encoding='utf-8'))
    cov=set()
    for k in j['katkilar']: cov|=pages(k.get('gas',''))
    rx=re.compile(L[slug]['sorgu'])
    cit=re.compile(r'^[\s,.:;()]*(?:[a-z\-]{0,25}[\s,.]*){0,3}?(?:s\.|vr\.|i{1,3}|iv|v|\(|nr\.)?\s*\d')
    yeni=[];kap=[];kapt=[];atif=0
    for v,rows in V.items():
        for page,ms,p,n in rows:
            hits=[m for m in rx.finditer(n)]
            if not hits: continue
            # yalnız kaynak atfı mı? (her isabetten sonra kısa kitap adı + sayı)
            if all(cit.match(n[m.end():m.end()+40]) for m in hits) and len(hits)<=3 and len(p)>0:
                atif+=1; continue
            pg=[int(page)] if page.isdigit() else []
            pg+= [int(x) for x in ms]
            if pg and any((v,x) in cov for x in pg):
                kap.append(f'{v}:{pg[0]}'); kapt.append(f'=== GAS {v}, s.{page}{("→"+ms[-1]) if ms else ""}\n{p}'); continue
            # isabet çevresinde pencere (norm metin ile asıl metin aynı uzunlukta olmayabilir; oranla eşle)
            if len(p)>900:
                r=len(p)/max(1,len(n)); segs=[]
                for m in hits:
                    a=max(0,int(m.start()*r)-350); b=min(len(p),int(m.end()*r)+450)
                    if segs and a<=segs[-1][1]: segs[-1][1]=max(segs[-1][1],b)
                    else: segs.append([a,b])
                txt=' […] '.join(p[a:b] for a,b in segs)
            else: txt=p
            yeni.append(f'=== GAS {v}, s.{page}{("→"+ms[-1]) if ms else ""}\n{txt}')
    os.makedirs(f'{IS}/{slug}',exist_ok=True)
    open(f'{IS}/{slug}/yeni.txt','w',encoding='utf-8').write('\n'.join(yeni))
    open(f'{IS}/{slug}/kapsam.txt','w').write(' '.join(kap))
    if '--kapsanan' in sys.argv[2:3] or True: open(f'{IS}/{slug}/kapsanan.txt','w',encoding='utf-8').write('\n'.join(kapt))
    print(f'{slug} katki={len(j["katkilar"])} yeni={len(yeni)} ({sum(len(x) for x in yeni)//1000}KB) kapsanan={len(kap)} atif={atif}')
