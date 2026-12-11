import json,os,sys
from collections import Counter
def page_gaps(p):
    gs=[]
    for bi,bl in enumerate(p['b']):
        for li,ln in enumerate(bl):
            for wi in range(len(ln)-1):
                a,b=ln[wi],ln[wi+1]
                h=max(a[3]-a[1],1)
                gs.append(((b[0]-a[2])/h,bi,li,wi))
    return gs
if __name__=='__main__':
    tot=Counter()
    for v in range(1,18):
        P=json.load(open(os.path.expanduser(f'~/w/pj/{v}.json')))
        eq=more=less=0; diffs=Counter()
        for p in P:
            n=len(p['lig'])
            k=sum(1 for g in page_gaps(p) if g[0]>0.45)
            d=k-n; diffs[max(-3,min(3,d))]+=1
        print(v,dict(sorted(diffs.items())))
