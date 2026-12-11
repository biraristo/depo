import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import sys,re,glob,json
R=sys.argv[1]; sys.argv=['x',R]; sys.path.insert(0,ARAC)
import trcevir as T
# hangi pdf sayfalarında gövde işareti var
HAS={}
for v in range(1,18):
    for o in json.load(open(f'{R}/metin/cilt_{v:02d}.json',encoding='utf-8')):
        HAS[(v,o['pdf'])]=bool(re.search(r'\[\d{1,4}\]',' '.join(p['metin'] for p in o['paragraflar'] if p['tur']!='dipnot')))
TR2PDF={}
for (v,t),r in T.TRP.items(): pass
def fmt(rs):
    rs=sorted(set(rs)); out=[]
    for a,b in rs:
        if out and a<=out[-1][1]+1: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return ', '.join(f'{a}' if a==b else f'{a}–{b}' for a,b in out)
# TR -> pdf (aynı seçim mantığıyla): conv(v,t) sonucu ile aynı aralığa sahip ve işaretli sayfa var mı
def tr_ok(v,t):
    r=T.conv(v,t); return r if r and r[1] and r[1]<1500 else None
cnt={'cev':0,'kald':0,'atla':0}
U=re.compile(r'(?P<r>\b[IVX]{1,5}\b),\s*(?P<k>PDF|TR)(?:\s*s\.)?\s*(?P<n>\d+(?:\s*[–-]\s*\d+)?(?:,\s*\d+(?:\s*[–-]\s*\d+)?)*)(?![\d])')
def rep(m):
    v=T.ROMA.get(m.group('r'))
    if not v: return m.group(0)
    rs=[]
    for a,b in re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?',m.group('n')):
        a=int(a); b=int(b) if b else a
        for x in range(a,b+1):
            if m.group('k')=='PDF':
                if not HAS.get((v,x)): cnt['atla']+=1; return m.group(0)
                rs.append(T.conv(v,pdf=x))
            else:
                r=tr_ok(v,x)
                # TR sayfasının kendisi işaretli değilse (dizin vb.) atla
                if not r: cnt['atla']+=1; return m.group(0)
                rs.append(r)
    cnt['cev']+=1
    return f"{m.group('r')}, {fmt(rs)}"
SUP=re.compile(r'(?<=\d)\s*(?:\[(?:Dizin |İçindekiler )?(?:PDF|TR)[^\]\n"]{0,25}\]|\((?:PDF|TR)\s*(?:s\.\s*)?\d+(?:\s*[/,]\s*(?:PDF|TR)?\s*(?:s\.\s*)?\d+)*\))')
NOTE_OLD=['Atıflar Türkçe baskının ve taramadaki PDF’nin sayfalarını gösterir.','“TR” Türkçe baskının basılı sayfasını, “PDF” görüntü sırasını belirtir.']
NOTE_NEW='Atıflar özgün GAS (Almanca baskı) sayfa numaralarını gösterir; Türkçe baskı ve tarama (PDF) sayfaları metindeki [N] işaretlerinden özgün numaralara çevrilmiştir.'
for f in glob.glob(f'{R}/alimler/*/*.json')+glob.glob(f'{R}/alimler/*/*.md'):
    if 'inceleme' in f or 'katki.md' in f or 'UYUM' in f: continue
    t=open(f,encoding='utf-8').read(); t0=t
    t,k=SUP.subn('',t); cnt['kald']+=k
    t=U.sub(rep,t)
    for o in NOTE_OLD: t=t.replace(o,NOTE_NEW)
    if t!=t0: open(f,'w',encoding='utf-8').write(t)
print(cnt)
