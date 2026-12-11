import json,sys,pickle,collections,re
sys.path.insert(0,'.')
from repair import *
m=pickle.load(open('model.pkl','rb'))
C=collections.Counter(); stats=[]
for v in range(1,18):
    P=json.load(open(f'pj/{v}.json')); tf=tn=0
    for p in P:
        lines,nf,nl=process_page(p,m); tf+=nf; tn+=nl
        for L in lines:
            for w in L['w']:
                if any(x in w[4] for x in ('fi','fı','fl')): 
                    for tok in w[4].split(' '):
                        if any(x in tok for x in ('fi','fı','fl')): C[re.sub(r"^[\(\[\"„']+|[\.,;:\)\]\"'!?]+$",'',tok)]+=1
    stats.append((v,tf,tn))
print(stats, sum(s[1] for s in stats), sum(s[2] for s in stats))
json.dump(C.most_common(),open('filled.json','w'),ensure_ascii=False)
print(len(C))
print(' | '.join(f'{k}:{n}' for k,n in C.most_common(260)))
