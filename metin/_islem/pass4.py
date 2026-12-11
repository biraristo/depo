import json,re,collections,glob,unicodedata,os
def sk(t):
    t=unicodedata.normalize('NFC',t)
    t=t.replace('s̱','s').replace('S̱','S')
    for a,b in [('ḥ','h'),('Ḥ','H'),('ḫ','h'),('Ḫ','H'),('ḳ','k'),('Ḳ','K'),('ṭ','t'),('Ṭ','T'),('ṣ','ş'),('Ṣ','Ş'),('ẓ','z'),('Ẓ','Z'),('ẕ','z'),('Ẕ','Z'),('ḍ','d'),('Ḍ','D'),('ġ','ğ'),('Ġ','Ğ'),('ʿ',"'"),('ʾ',"'"),('’',"'"),('İ','I'),('ä','â')]:
        t=t.replace(a,b)
    return t
L=collections.Counter()
for f in sorted(glob.glob('lex*.txt')):
    for tok in [x for ln in open(f) if '=' not in ln for x in ln.split()]:
        tok=tok.strip('.,;()')
        for piece in tok.split('-'):
            if re.fullmatch(r"e[a-zçşğıöüḥḫḳṭṣẓẕḍ]{1,2}|'[a-zşḥḫḳṭṣẓẕḍ]{1,2}|[a-zşḥḳṭṣẓḍ]{1,3}'[a-zşḥḳṭṣẓḍ]{1,2}",piece): continue
            if piece[0].islower() and not re.search(r"[âîûÂÎÛʿʾ]",piece): continue
            if len(piece)>=2 and re.search(r"[ḥḫḳṭṣẓẕḍġʿʾḤḪḲṬṢẒẔḌĠ]|s̱|S̱",piece): L[piece]+=1
M={}; amb=collections.defaultdict(set)
EXC={}
for f in sorted(glob.glob('lex*.txt')):
    for ln in open(f):
        if '=' in ln:
            a,b=ln.strip().split('=',1); EXC[sk(a)]=b
for p in L: amb[sk(p)].add(p)
for k,s in amb.items():
    if len(s)==1: M[k]=next(iter(s))
for k,s in list(amb.items()):
    if len(s)==1:
        v=next(iter(s))
        if 'ṣ' in v or 'Ṣ' in v:
            k4=sk(v.replace('ṣ','s').replace('Ṣ','S'))
            if k4 not in M and k4 not in amb: M[k4]=v
        if 'ġ' in v or 'Ġ' in v:
            k3=sk(v).replace('ğ','g').replace('Ğ','G')
            if k3 not in M: M[k3]=v
        if 's̱' in v or 'S̱' in v:
            k2=sk(v.replace('s̱','ş').replace('S̱','Ş'))
            if k2 not in M: M[k2]=v
M.update(EXC)
print('sözlük parçası',len(M),'çakışan',sum(1 for s in amb.values() if len(s)>1))
SUF=re.compile(r"^(.+?)(['’](?:[a-zçğıöşü]{1,8}))$")
def mapp(piece):
    k=sk(piece)
    if k in M: return M[k]
    if piece[:1].isupper() and ("'"+k) in M and len(piece)>=4: return M["'"+k]
    m=SUF.match(piece)
    if m and sk(m.group(1)) in M: return M[sk(m.group(1))]+m.group(2)
    return None
TOK=re.compile(r"[\wâîûÂÎÛʿʾḥḳṣṭẓḍḫġṢṬḤḲẒḌḪİ'’\-]+")
def fix(text):
    def rt(mm):
        tok=mm.group(); ps=tok.split('-'); ch=False
        for i,pc in enumerate(ps):
            r=mapp(pc)
            if r and r!=pc: ps[i]=r; ch=True
        return '-'.join(ps)
    # pre-joins
    text=re.sub(r"(?<![\wâîû])(el|e[sşrdtznṣṭ])- (?=[A-ZÇŞĞÜÖİḤḪḲṢṬẒʿ])",r"\1-",text)
    def jn(mm):
        a,b=mm.group(1),mm.group(2)
        k=sk(a+"'"+b.lstrip("ʿ'"))
        return M[k] if k in M else mm.group(0)
    text=re.sub(r"(?<![\wâîûʿ'])([A-Za-zÂÎÛâîûÇŞĞÜÖİçşğüöı]{1,6}) ([ʿ']?[a-zâîûçşğüöı]{2,10})(?![\wâîû])",jn,text)
    text=TOK.sub(rt,text)
    # roman numeral fixes
    text=re.sub(r"(?<=\bS )1(?=[,\s])","I",text)
    text=re.sub(r"(?<=[A-Za-zâîûÂÎÛḥḳṭṣ\.] )1(?=, \d)","I",text)
    text=re.sub(r"(?<=[A-Za-zâîûÂÎÛḥḳṭṣ\.] )1I(?=[,\s])","II",text)
    # article assimilation: e?- / '?- before word
    SUN='tṭsṣşdḍzẓẕrn'
    def art(mm):
        pre,cons,nxt=mm.group(1),mm.group(2),mm.group(3)
        f=nxt[0]
        fl=f.lower()
        if nxt.startswith(('S̱','s̱')): return pre+'s̱-'+nxt
        if fl in SUN: return pre+fl+'-'+nxt
        if cons!='l' and cons.lower() in SUN: return pre+'l-'+nxt
        return mm.group(0)
    text=re.sub(r"((?<![\wâîû])[eE]|['’ʿʾ])([a-zşṭṣḍẓẕ])-([\wʿḤḪḲṬṢẒḌ]\S*)",art,text)
    return text
if __name__=='__main__':
    os.makedirs('c4',exist_ok=True); changed=0
    for v in range(1,18):
        R=json.load(open(f'c3/{v}.json'))
        for o in R:
            for P in o['paras']:
                n=fix(P['text'])
                if n!=P['text']: changed+=sum(1 for a,b in zip(P['text'].split(),n.split()) if a!=b)
                P['text']=n
        json.dump(R,open(f'c4/{v}.json','w'),ensure_ascii=False)
    print('değişen kelime',changed)
