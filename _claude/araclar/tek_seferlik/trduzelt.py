import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import sys,re,glob,json
R=sys.argv[1]; sys.argv=['x',R]; sys.path.insert(0,ARAC)
import trcevir as T
P=re.compile(r'(?P<g>GAS\s+)?(?P<r>\b[IVX]{1,5}\b),\s*TR s\.\s*(?P<tr>\d+(?:\s*[–-]\s*\d+)?(?:(?:,\s*|\s+ve\s+)\d+(?:\s*[–-]\s*\d+)?(?!\s*[–-]?\s*PDF))*)(?:(?:,\s*|\s+ve\s+)PDF s\.\s*(?P<pdf>\d+(?:\s*[–-]\s*\d+)?))?')
fail=[]
def fmt(rs):
    rs=sorted(set(rs)); out=[]
    for a,b in rs:
        if out and a<=out[-1][1]+1: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ', '.join(f'{a}' if a==b else f'{a}–{b}' for a,b in out)
def rep(m):
    v=T.ROMA.get(m.group('r'))
    if not v: return m.group(0)
    rs=[]
    if m.group('pdf'):
        ps=[int(x) for x in re.findall(r'\d+',m.group('pdf'))]
        trs=[int(x) for x in re.findall(r'\d+',m.group('tr'))]
        if len(ps)==2: ps=list(range(ps[0],ps[1]+1))
        for p in ps:
            r=T.conv(v,pdf=p)
            if not r: fail.append((m.group(0),p)); return m.group(0)
            rs.append(r)
        # TR listesi PDF'den uzunsa kalanları TR'den çevir
        if len(re.findall(r'\d+',m.group('tr')))>1 or not rs:
            pass
    if not rs:
        for a,b in re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?',m.group('tr')):
            a=int(a); b=int(b) if b else a
            for t in range(a,b+1):
                r=T.conv(v,t)
                if r and r[0] and r[1] and r[1]<1500: rs.append(r)
                else: fail.append((m.group(0),t)); return m.group(0)
    if not rs: return m.group(0)
    return f"{m.group('g') or ''}{m.group('r')}, {fmt(rs)}"
files=[f for f in glob.glob(f'{R}/alimler/*/*.json')+glob.glob(f'{R}/alimler/*/*.md') if 'TR s.' in open(f,encoding='utf-8').read()]
n=0
for f in files:
    t=open(f,encoding='utf-8').read()
    t2,k=P.subn(rep,t); n+=k
    if t2!=t: open(f,'w',encoding='utf-8').write(t2)
print('dönüştürülen',n,'dosya',len(files),'başarısız',len(fail),fail[:5])
