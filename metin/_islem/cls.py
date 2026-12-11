import sys,os,glob,re,json
from PIL import Image
import numpy as np
out=[]
summary={}
for v in range(1,18):
    pages=open(os.path.expanduser(f'~/w/txt/{v}.txt'),encoding='utf-8').read().split('\f')
    blanks=[]
    for f in sorted(glob.glob(f'{v} sayfalar/*.png')):
        if os.path.getsize(f)>200000: continue
        a=np.asarray(Image.open(f).convert('L').resize((270,360)))[:340]
        if (a<200).mean()<0.02: blanks.append(int(re.findall(r'\d+',os.path.basename(f))[0]))
    lost=[];ok=[]
    for b in blanks:
        i=b-1
        prev=[l.strip() for l in pages[i-1].split('\n') if l.strip() and l.strip() not in('fi','fl')] if i>0 else []
        nxt=[l.strip() for l in pages[i+1].split('\n') if l.strip() and l.strip() not in('fi','fl')] if i+1<len(pages) else []
        # remove page numbers/running heads
        body_prev=[l for l in prev if not re.fullmatch(r'[\dIVXLC]{1,4}',l)]
        last=body_prev[-1] if body_prev else ''
        body_next=[l for l in nxt if not re.fullmatch(r'[\dIVXLC]{1,4}',l)]
        first=' / '.join(body_next[:3])
        midsentence = bool(last) and (last.endswith('-') or not re.search(r'[\.\)\:\]"”]\s*$',last))
        # footnote line endings are periods; check next starts with lowercase after running head
        nb=body_next[1] if len(body_next)>1 else ''
        startslower = bool(re.match(r'^[a-zçğıöşüâîû]',nb))
        flag = 'KAYIP?' if (midsentence or startslower) else 'gerçek boş?'
        (lost if flag=='KAYIP?' else ok).append(b)
        out.append(f'C{v} s{b}: {flag} | önceki son: {last[-60:]!r} | sonraki: {first[:90]!r}')
    summary[v]=(len(blanks),len(lost),lost)
open(os.path.expanduser('~/w/blanks.txt'),'w').write('\n'.join(out))
for v,(n,l,ls) in summary.items(): print(f'C{v}: boş {n}, şüpheli kayıp {l}: {ls}')
