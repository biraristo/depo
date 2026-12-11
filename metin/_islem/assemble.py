import json,sys,pickle,re,statistics,os,collections
sys.path.insert(0,os.path.expanduser('~/w'))
from repair import *
m=pickle.load(open(os.path.expanduser('~/w/model.pkl'),'rb')); big=pickle.load(open(os.path.expanduser('~/w/big.pkl'),'rb'))
FNM={"'":1,"‘":1,"’":1,"?":2,"²":2,"*":4,"+":4,"s":5,"•":6,"°":0,"º":0}
ARTIC=re.compile(r"(^|[\s\-'ʿʾ(])(el|eş|er|ed|et|ez|en|es|eṣ|eṭ|eẓ|ed|ez|e|li|bi|ve|fi|alâ|ilâ|min|an|ibn|b|'l|'ş|'r|'d|'t|'z|'n|'s|'ṣ|'ṭ)-$",re.I)
def tok_clean(t):
    return ' '.join(norm_fill(fix_token(x),big) for x in t.split(' '))
def page(p,vol):
    lines,nf,nl=process_page(p,m)
    info=[]
    for L in lines:
        ws=L['w']; x0=ws[0][0]; x1=ws[-1][2]; y0=min(w[1] for w in ws); y1=max(w[3] for w in ws)
        text=' '.join(tok_clean(w[4]) for w in ws)
        info.append(dict(L=L,x0=x0,x1=x1,y0=y0,y1=y1,text=text,d=len(text)/max(x1-x0,1)))
    out={'hdr':[], 'pno':None,'paras':[]}
    body=[]
    for I in info:
        t=I['text'].strip()
        if I['y1']<120 or (I['y0']>770 and re.fullmatch(r'[\dIVXLC]{1,4}',t)):
            if re.fullmatch(r'[\dIVXLC]{1,4}',t): out['pno']=t
            else: out['hdr'].append(t)
        else: body.append(I)
    if body:
        W=max(I['x1']-I['x0'] for I in body)
        full=[I for I in body if I['x1']-I['x0']>0.8*W]
        left=sorted(I['x0'] for I in full)[len(full)//10] if full else min(I['x0'] for I in body)
    MK=re.compile(r"^(\d{1,2}|['‘’?²*+s•°ºı1])\s+(?=\S)")
    fzi=None
    for k in range(1,len(body)):
        I=body[k]; g=I['y0']-body[k-1]['y0']
        if I['y0']>330 and g>27 and MK.match(I['text']) and I['d']>0.17: fzi=k
    foot=body[fzi:] if fzi else []
    body=body[:fzi] if fzi else body
    fn=[]
    for I in foot:
        if MK.match(I['text']) or not fn: fn.append([MK.sub('',I['text'],1)])
        else: fn[-1].append(I['text'])
    cur=None; prev=None; lastcls='normal'
    for I in body:
        w=I['x1']-I['x0']
        if w>0.6*W: cls='small' if I['d']>0.183 else 'normal'
        else: cls=lastcls if prev and I['y0']-prev['y0']<22 else ('small' if I['d']>0.19 else 'normal')
        newp = cur is None
        if not newp:
            gap=I['y0']-prev['y0']
            if gap>24 or gap<0: newp=True
            elif I['x0']>left+6 and I['x0']<left+60: newp=True
            elif prev['x1']-prev['x0']<0.75*W and not prev['text'].endswith('-'): newp=True
        if newp:
            cur={'cls':cls,'lines':[],'y':I['y0'],'gap':(I['y0']-prev['y0']) if prev else 0}; out['paras'].append(cur)
        cur['lines'].append(I['text']); cur.setdefault('cl',[]).append(cls); prev=I; lastcls=cls
    for i,f in enumerate(fn): out['paras'].append({'cls':'foot','lines':f,'gap':0,'y':0,'n':i+1})
    for P in out['paras']:
        if 'cl' in P:
            P['cls']='small' if P['cl'].count('small')*2>len(P['cl']) else 'normal'; del P['cl']
    # join lines with hyphen logic
    for P in out['paras']:
        s=''
        for ln in P['lines']:
            if not s: s=ln; continue
            if s.endswith('-') and not s.endswith('--') and re.match(r'^[a-zçğıöşüâîûḥḳṣṭẓḍ]',ln) and not ARTIC.search(s) and not re.search(r'\d-$',s):
                s=s[:-1]+ln
            else: s=s+' '+ln
        P['text']=s; del P['lines']
    # footnotes: small paragraphs after last normal para, starting with marker
    n=len(fn)
    for P in out['paras']:
        if P['cls']=='foot': P['text']=f"[^{P['n']}] "+P['text']
    out['nfoot']=n
    # text-level fixes
    for P in out['paras']:
        t=P['text']
        t=re.sub(r"(?<=['ʿʾ])[1I](?=-)", 'l', t)
        t=re.sub(r"(?<=[aeıioöuüâîû])\s[I1]-(?=[a-zçğışöüâîûḥḳṣṭẓ])", "'l-", t)
        # folio verso
        t=re.sub(r'\(([^()]*ª[^()]*)\)', lambda g:'('+re.sub(r'(\d)[°"%*]'+"(?=[-,;\\s)]|$)",r'\1ᵇ',g.group(1))+')', t)
        if vol==1:
            t=re.sub(r'\s[©®]\s*$',' ⊙',t)
            t=re.sub(r'[©®](?=\s*$)','⊙',t)
            t=re.sub(r'[©®]','⊕',t)
            t=re.sub(r'(?<=[\.\)]) [DO] (?=[A-ZÇŞĞÜÖİṬẒḲ])',' ⊕ ',t)
            t=re.sub(r'(?<=[\.\)]) [O0]$',' ⊙',t)
        P['text']=t
    return out,nf,nl
if __name__=='__main__':
    v=int(sys.argv[1])
    P=json.load(open(os.path.expanduser(f'~/w/pj/{v}.json')))
    res=[];tf=tn=0
    for i,p in enumerate(P):
        o,nf,nl=page(p,v); o['pdf']=i+1; o['ligdef']=nl-nf; res.append(o); tf+=nf; tn+=nl
    os.makedirs(os.path.expanduser('~/w/c1'),exist_ok=True)
    json.dump(res,open(os.path.expanduser(f'~/w/c1/{v}.json'),'w'),ensure_ascii=False)
    print(v,'lig',tf,tn)
