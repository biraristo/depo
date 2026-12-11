import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import json,re,sys,glob
R=sys.argv[1]
ROMA={r:i for i,r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII".split(),1)}
TRP={};PDF={}
import statistics
for v in range(1,18):
    d=json.load(open(f'{R}/metin/cilt_{v:02d}.json',encoding='utf-8'))
    raw=[]
    for i,o in enumerate(d):
        ms=[int(x) for p in o['paragraflar'] if p['tur']!='dipnot' for x in re.findall(r'\[(\d{1,4})\]',p['metin'])]
        raw.append(ms)
    offs=[(i,m-i) for i,ms in enumerate(raw) for m in ms]
    clean=[]
    for i,ms in enumerate(raw):
        loc=[o for j,o in offs if abs(j-i)<=15]
        med=statistics.median(loc) if loc else None
        clean.append(sorted(m for m in ms if med is not None and abs((m-i)-med)<=3))
    prev=None
    idx=[i for i,ms in enumerate(clean) if ms]
    first,last=(idx[0],idx[-1]) if idx else (0,-1)
    for i,o in enumerate(d):
        if i<first or i>last:
            PDF[(v,o['pdf'])]=None
            try: TRP.setdefault((v,int(o['sayfa'])),[]).append((o['pdf'],None))
            except: pass
            continue
        ms=clean[i]
        if ms:
            lo=ms[0]-1 if prev is not None and prev<ms[0] else ms[0]
            rng=(lo,ms[-1]); prev=ms[-1]
        else: rng=(prev,prev) if prev is not None else None
        PDF[(v,o['pdf'])]=rng
        try: t=int(o['sayfa'])
        except: t=None
        if t is not None:
            TRP.setdefault((v,t),[]).append((o['pdf'],rng))
    # her TR sayfası için, pdf-tr farkı ciltteki tipik farka en yakın adayı seç
    import collections
    mode=collections.Counter(p-t for (vv,t),L in TRP.items() if vv==v for p,_ in L).most_common(1)[0][0]
    for (vv,t),L in list(TRP.items()):
        if vv!=v or not isinstance(L,list): continue
        p,r=min(L,key=lambda x:abs((x[0]-t)-mode))
        TRP[(vv,t)]=r if abs((p-t)-mode)<=6 else PDF.get((v,t+mode))
def conv(v,tr=None,pdf=None):
    r=PDF.get((v,pdf)) if pdf else TRP.get((v,tr))
    return r
if __name__=='__main__':
    for v,tr in [(7,253),(5,319),(4,252),(6,238)]:
        print(v,tr,conv(v,tr))
    print('pdf 7,275:',conv(7,pdf=275),' tr 7,255:',conv(7,255))
    print(sum(1 for k,x in TRP.items() if x is None),'boş', len(TRP))
