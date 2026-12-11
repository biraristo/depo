import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,re,sys,glob,os
R=sys.argv[1]
def sec_re(md):
    for m in re.finditer(r'^## [^\n]*$',md,re.M):
        h=m.group(0)
        if re.search(r'öne çıkan',h,re.I): continue
        if re.search(r'Bilimsel Katk|[Kk]atkılar|[Kk]atkıları',h): return m
    return None
fixed=0
for slug in sorted(os.listdir(IS)):
    fs=[f for f in (f'{IS}/{slug}/sonuc1.json',f'{IS}/{slug}/sonuc.json') if os.path.exists(f)]
    if not fs or not os.path.exists(f'{R}/alimler/{slug}/{slug}.json'): continue
    j=json.load(open(f'{R}/alimler/{slug}/{slug}.json',encoding='utf-8'))
    titles={k['baslik'].strip() for f in fs for k in json.load(open(f,encoding='utf-8')).get('yeni_katkilar',[])}
    nos=[k for k in j['katkilar'] if k['baslik'] in titles]
    if not nos: continue
    mdp=f'{R}/alimler/{slug}/{slug}.md'; md=open(mdp,encoding='utf-8').read()
    blocks=[]
    for k in nos:
        h=f"### {k['no']}. {k['baslik']} — *"
        i=md.find(h)
        if i<0: print('bulunamadı',slug,k['no']); continue
        e=re.compile(r'^#{2,3} ',re.M).search(md,i+5); e=e.start() if e else len(md)
        blocks.append(md[i:e].rstrip('\n')+'\n\n'); md=md[:i]+md[e:]
    m=sec_re(md)
    if not m: print('bölüm yok',slug); continue
    nxt=re.compile(r'^## ',re.M).search(md,m.end()); pos=nxt.start() if nxt else len(md)
    md=md[:pos].rstrip('\n')+'\n\n'+''.join(blocks)+md[pos:]
    md=re.sub(r'\n{3,}','\n\n',md)
    open(mdp,'w',encoding='utf-8').write(md); fixed+=1
    print(slug,len(blocks),'blok ->',m.group(0)[:60])
print('düzeltilen',fixed)
