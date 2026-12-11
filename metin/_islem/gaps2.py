import json,os,statistics
from collections import Counter
def cands(p,r=1.55,amin=0.36):
    out=[]
    for bi,bl in enumerate(p['b']):
        for li,ln in enumerate(bl):
            if len(ln)<2: continue
            h=statistics.median([w[3]-w[1] for w in ln]) or 1
            gs=[(ln[i+1][0]-ln[i][2])/h for i in range(len(ln)-1)]
            med=statistics.median(gs) if len(gs)>=3 else 0.27
            med=max(min(med,0.4),0.18)
            for i,g in enumerate(gs):
                if g>amin and g/med>r: out.append((g,g/med,bi,li,i))
    return out
if __name__=='__main__':
    for v in range(1,18):
        P=json.load(open(f'pj/{v}.json')); d=Counter()
        for p in P:
            d[max(-3,min(3,len(cands(p))-len(p['lig'])))]+=1
        print(v,dict(sorted(d.items())))
