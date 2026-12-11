import json,re,collections,os
TOK=re.compile(r"[\wâîûÂÎÛʿʾḥḳṣṭẓḍḫġṢṬḤḲẒḌḪ'’\-]+")
def strip(t): return re.sub(r"^[\-'’]+|[\-'’]+$",'',t)
vols={v:json.load(open(f'c1/{v}.json')) for v in range(1,18)}
cnt=collections.Counter()
for v,R in vols.items():
    for o in R:
        for P in o['paras']:
            for t in TOK.findall(P['text']): cnt[strip(t)]+=1
F={k:n for k,n in cnt.items() if re.search('fi|fı|fl',k) and n>=3}
added=0
for v,R in vols.items():
    for o in R:
        d=o.get('ligdef',0)
        if d<=0: continue
        cands=[]
        for pi,P in enumerate(o['paras']):
            t=P['text']
            for m in re.finditer(r"(?<![\wâîû])([\wâîûʿ'’\-]*[\wâîû])? ?([\wâîûʿ'’]*)",t):
                pass
            words=list(re.finditer(r"[\wâîûÂÎÛʿ'’\-]+",t))
            for i,wm in enumerate(words):
                A=strip(wm.group())
                nxt=words[i+1] if i+1<len(words) else None
                for X in ('fi','fı','fl'):
                    if nxt and t[wm.end():nxt.start()]==' ':
                        B=strip(nxt.group()); full=A+X+B
                        if full in F and cnt.get(A,0)<F[full]*3 and re.fullmatch(r'[^\W\d_][\w\'’ʿâîû\-]*[^\W\d_]',full) and len(full)>=5 and A not in ('ve','de','da','ile','bir'): cands.append((F[full],pi,wm.start(),nxt.end(),wm.group()+X+nxt.group() if False else t[wm.start():wm.end()]+X+t[nxt.start():nxt.end()]))
                    if A+X in F and F[A+X]>=5 and cnt.get(A,0)<F[A+X] and len(A)>=3 and re.fullmatch(r'[^\W\d_][\w\'’ʿâîû\-]*[^\W\d_]',A+X): cands.append((F[A+X]-1,pi,wm.start(),wm.end(),t[wm.start():wm.end()]+X))
                    if X+A in F and F[X+A]>=5 and cnt.get(A,0)<F[X+A] and len(A)>=3 and re.fullmatch(r'[^\W\d_][\w\'’ʿâîû\-]*[^\W\d_]',X+A): cands.append((F[X+A]-1,pi,wm.start(),wm.end(),X+t[wm.start():wm.end()]))
        cands.sort(reverse=True); used=set(); sel=[]
        for c in cands:
            if len(sel)>=d: break
            key=(c[1],c[2])
            if any(c[1]==s[1] and not (c[3]<=s[2] or c[2]>=s[3]) for s in sel): continue
            sel.append(c)
        for c in sorted(sel,key=lambda c:(c[1],-c[2])):
            P=o['paras'][c[1]]; P['text']=P['text'][:c[2]]+c[4]+P['text'][c[3]:]; added+=1
        o['ligdef']=d-len(sel)
print('pass2 added',added, 'kalan açık', sum(max(0,o.get('ligdef',0)) for R in vols.values() for o in R))
os.makedirs('c2',exist_ok=True)
for v,R in vols.items(): json.dump(R,open(f'c2/{v}.json','w'),ensure_ascii=False)
