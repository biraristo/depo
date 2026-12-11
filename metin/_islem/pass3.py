import json,re,collections,pickle,sys,os
sys.path.insert(0,'.')
from repair import score
m=pickle.load(open('model.pkl','rb'))
vols={v:json.load(open(f'c2/{v}.json')) for v in range(1,18)}
FR=['müelli','Müelli','hale','Hale','sele','Sele','tara','Vak','coğra','Coğra','kartogra','Kartogra','etra','biyogra','Biyogra','bibliyogra','monogra','topogra','Serti','stereogra','doksogra','epigra','kozmogra']
fre=re.compile(r"(?<![\wâîû'ʿ-])("+'|'.join(FR)+r") (?=([a-zçğışöüâî][\wâîû']*))?")
def fixfrag(t):
    def rep(mm):
        A=mm.group(1); B=mm.group(2)
        if B and B not in ('ve','de','da','ile','ki','bir','bu'):
            best=max(((score(m,A+X+B),A+X) for X in ('fi','fı','fl')))
            return best[1]
        x='fı' if A in('Vak','tara','etra') else 'fi'
        return A+x+' '
    return fre.sub(rep,t)
t2=re.compile(r"(?<![\wâîû'ʿ-])(lolog|loloji|lozof|lozo)")
def fixfi(t): return t2.sub(lambda mm:'fi'+mm.group(1),t)
# pass3
for R in vols.values():
    for o in R:
        for P in o['paras']:
            P['text']=fixfi(fixfrag(P['text']))
# normalizer counts
TOK=re.compile(r"[\wâîûÂÎÛʿʾḥḳṣṭẓḍḫġṢṬḤḲẒḌḪİ'’\-]+")
def key(t): return t.replace('ṣ','ş').replace('Ṣ','Ş').replace('ṭ','t').replace('Ṭ','T').replace('İ','I')
cnt=collections.Counter(); groups=collections.defaultdict(collections.Counter)
for R in vols.values():
    for o in R:
        for P in o['paras']:
            for t in TOK.findall(P['text']): groups[key(t)][t]+=1
canon={}
SCL={'ş':'s','ṣ':'s','Ş':'S','Ṣ':'S'}; TCL={'t':'t','ṭ':'t','T':'T','Ṭ':'T'}; ICL={'I':'I','İ':'I'}
for k,g in groups.items():
    if len(g)<2 or re.fullmatch(r'[IVXLC]+',k): continue
    L=len(k); tot=sum(g.values())
    if any(len(t)!=L for t in g): continue
    res=list(k)
    for i,ch in enumerate(k):
        col=collections.Counter()
        for t,n in g.items(): col[t[i]]+=n
        if ch in ('ş','Ş'):
            ns=col.get('ṣ',0)+col.get('Ṣ',0)
            if tot>=8: res[i]=({'ş':'ṣ','Ş':'Ṣ'}[ch] if (ns/tot>=0.12 and ns>=3) else ch)
            else: res[i]=None
        elif ch in ('t','T'):
            nt=col.get('ṭ',0)+col.get('Ṭ',0)
            res[i]={'t':'ṭ','T':'Ṭ'}[ch] if nt>tot-nt else ch
        elif ch=='I':
            nd=col.get('İ',0)
            res[i]='İ' if (nd>=2 or nd/tot>=0.1) else 'I'
    for t in g:
        tgt=''.join(r if r is not None else t[i] for i,r in enumerate(res))
        if tgt!=t: canon[t]=tgt
print('varyant eşlemesi',len(canon))
def norm(text):
    return TOK.sub(lambda mm: canon.get(mm.group(),mm.group()),text)
os.makedirs('c3',exist_ok=True)
for v,R in vols.items():
    for o in R:
        for P in o['paras']: P['text']=norm(P['text'])
        o['hdr']=[norm(h) for h in o['hdr']]
    json.dump(R,open(f'c3/{v}.json','w'),ensure_ascii=False)
import random
random.seed(1)
print([ (a,b) for a,b in random.sample(sorted(canon.items()),40)])
