import json,os,re,math,statistics,sys,collections,unicodedata
W=os.path.expanduser('~/w')
# ---------- character maps ----------
CMAP={'ș':'ṣ','Ș':'Ṣ','ț':'ṭ','Ț':'Ṭ','ẩ':'â','ầ':'â','ấ':'â','ậ':'â','ả':'â','å':'â','ằ':'â',
      'ĩ':'î','ỉ':'î','ị':'î','ì':'î','ů':'û','ũ':'û','ù':'û','ồ':'ô','ỗ':'ô','ạ':'a','ư':'u'}
CYR={'а':'a','е':'e','о':'o','р':'p','с':'c','у':'y','х':'x','і':'i','т':'t','к':'k','м':'m','н':'h','в':'b','п':'n','л':'l',
     'А':'A','В':'B','Е':'E','К':'K','М':'M','Н':'H','О':'O','Р':'P','С':'C','Т':'T','У':'Y','Х':'X','І':'I','Г':'r','б':'6','є':'e','ї':'i','и':'u','д':'d'}
def is_cyr(c): return 'Ѐ'<=c<='ӿ'
def fix_token(t):
    # ayn garbage at start: ẠỊ / Ị / Ạ before capital
    t=re.sub(r'^[ẠỊ]{1,2}(?=[A-ZÂÎÛİÇŞĞÖÜ])','ʿ',t)
    t=re.sub(r'^\(([ẠỊ]{1,2})(?=[A-Z])','(ʿ',t)
    if any(is_cyr(c) for c in t) and any(('a'<=c.lower()<='z') or c in 'çğışöüâîû' for c in t):
        t=''.join(CYR.get(c,c) for c in t)
    elif t and all(is_cyr(c) or not c.isalpha() for c in t) and len([c for c in t if is_cyr(c)])<=3 and all(c in CYR for c in t if is_cyr(c)):
        t=''.join(CYR.get(c,c) for c in t)
    out=[]
    for i,c in enumerate(t):
        if c=='ã' and i+1<len(t) and t[i+1] in 'oe': out.append(c); continue
        if c=='ã': out.append('â'); continue
        out.append(CMAP.get(c,c))
    t=''.join(out)
    # word-initial straight apostrophe before letter -> ayn
    t=re.sub(r"^([\(\[„\"]?)'(?=[A-Za-zÂÎÛİâîû])",r"\1ʿ",t)
    return t
# ---------- trigram model for ligature choice ----------
def build_model(texts):
    c=collections.Counter()
    for t in texts:
        s=' '+re.sub(r'\s+',' ',t.lower())+' '
        for i in range(len(s)-2): c[s[i:i+3]]+=1
    return c
def score(m,s):
    s=s.lower(); tot=0
    for i in range(len(s)-2): tot+=math.log(m.get(s[i:i+3],0)+0.5)
    return tot
# ---------- page processing ----------
LIGS=['fi','fı','fl']
def line_gaps(ln):
    h=statistics.median([w[3]-w[1] for w in ln]) or 1
    gs=[(ln[i+1][0]-ln[i][2])/h for i in range(len(ln)-1)]
    med=statistics.median(gs) if len(gs)>=3 else 0.27
    return h,gs,max(min(med,0.4),0.18)
def options(L,R,g):
    # returns list of (string_for_gap_region, lig)
    o=[]
    for x in LIGS:
        if g<0.62: o.append((L+x+R,x))
        else:
            o.append((L+' '+x+R,x)); o.append((L+x+' '+R,x))
    return o
def process_page(p,model,lex=None):
    nfi=sum(1 for l in p['lig'] if l=='fi'); nfl=sum(1 for l in p['lig'] if l=='fl')
    nl=nfi+nfl
    lines=[]
    for bi,bl in enumerate(p['b']):
        for li,ln in enumerate(bl):
            lines.append({'b':bi,'w':[list(w) for w in ln]})
    # candidates
    cands=[]
    for k,L in enumerate(lines):
        ln=L['w']
        if len(ln)<2: continue
        h,gs,med=line_gaps(ln)
        for i,g in enumerate(gs):
            if g>0.36 and g/med>1.55:
                a,b=ln[i][4],ln[i+1][4]
                # skip number columns/dots leaders
                if re.fullmatch(r'[\d\.\-–,]+',a) or re.fullmatch(r'[\d\.\-–,;]+',b): continue
                cands.append([g/med,g,k,i])
    cands.sort(reverse=True)
    if nl and len(cands)>nl: cands=cands[:nl]
    if not nl: cands=[]
    # choose glyph & spacing
    fills=[]
    for r,g,k,i in cands:
        ln=lines[k]['w']; L,R=ln[i][4],ln[i+1][4]
        best=None
        for s,x in options(L,R,g):
            sc=score(model,s)
            if best is None or sc>best[0]: best=(sc,s,x)
        fills.append([k,i,best[1],best[2],best[0]])
    # enforce fl count
    nfl_used=sum(1 for f in fills if f[3]=='fl')
    if nfl_used>nfl:
        for f in sorted([f for f in fills if f[3]=='fl'],key=lambda f:f[4])[:nfl_used-nfl]:
            ln=lines[f[0]]['w'];L,R=ln[f[1]][4],ln[f[1]+1][4]; g=0.5 if ' ' not in f[2][len(L):len(f[2])-len(R)] else 0.8
            alt=max(((score(model,s),s,x) for s,x in options(L,R,g) if x!='fl'))
            f[2],f[3]=alt[1],alt[2]
    # apply fills: merge words
    for k,i,s,x,_ in sorted(fills,key=lambda f:(f[0],-f[1])):
        ln=lines[k]['w']
        a,b=ln[i],ln[i+1]
        merged=[a[0],min(a[1],b[1]),b[2],max(a[3],b[3]),s]
        ln[i:i+2]=[merged]
    return lines,len(fills),nl
# ---------- post-fill normalization ----------
FI_OK=re.compile(r'(taraf|etraf|Taraf|Etraf|Vakf|vakf|zarf|Zarf|Hâf|Naf|sıf|Sıf|sınıf|Sınıf|harf)ı|fırsat|Fırsat|fıkı|Fıkı|fıkh|Fıkh')
KEEP={'fimâ','fihi','fihâ','fima','fiha','fîmâ'}
def norm_fill(tok,big):
    # fı only in whitelist
    if 'fı' in tok:
        t2=tok.replace('fı','fi')
        # restore whitelisted positions
        out=[];i=0
        s=tok
        res=''
        idx=0
        for m in re.finditer('fı',s):
            seg=s[max(0,m.start()-6):m.end()+5]
            ok=bool(FI_OK.search(s[max(0,m.start()-6):m.end()+4]))
            res+=s[idx:m.start()]+('fı' if ok else 'fi'); idx=m.end()
        res+=s[idx:]; tok=res
    # fi glued to capital: fiK -> fi K
    tok=re.sub(r'(^|[\s\(])fi(?=[A-ZÇŞĞÜÖİÂ])',r'\1fi ',tok)
    m=re.match(r"^(fi)([a-zçğışöüâîû][\w'ʿʾâîû\-]{3,})$",tok)
    if m and tok not in KEEP:
        rest=m.group(2)
        if big.get(rest,0)>=20*max(1,big.get(tok,0)) : tok='fi '+rest
    return tok
