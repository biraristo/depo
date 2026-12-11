# Kullanım: tekdenetle.py <json_yolu>   (yeni yazılan madde için tam denetim; depo yolu sabit)
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,re,sys,os,subprocess,tempfile,shutil
R=DEPO; p=sys.argv[1]
j=json.load(open(p,encoding='utf-8')); slug=j.get('id')
tmp=tempfile.mkdtemp(); os.makedirs(f'{tmp}/alimler/{slug}')
for f in ('ilk_100_alim.json','sehirler_koordinat.json'): shutil.copy(f'{R}/alimler/{f}',f'{tmp}/alimler/{f}')
shutil.copy(p,f'{tmp}/alimler/{slug}/{slug}.json')
json.dump({'eser_sayisi':len(j.get('eserler',[])),'katki_sayisi':len(j.get('katkilar',[]))},open(f'{tmp}/alimler/{slug}/durum.json','w'))
open(f'{tmp}/alimler/{slug}/{slug}.md','w').write('x')
out=subprocess.run(['python3','-I',f'{ARAC}/denetle.py',tmp],capture_output=True,text=True).stdout
sorun=[l for l in out.split('---')[-1].strip().splitlines() if l.strip()]
# ek kontroller
ek=[]
sk=set(json.load(open(f'{R}/alimler/sehirler_koordinat.json',encoding='utf-8')))
for s in j.get('sehirler',[]):
    if s not in sk: ek.append(f'sehirler: "{s}" sehirler_koordinat.json anahtarı değil')
txt=json.dumps(j,ensure_ascii=False)
for m in re.finditer(r'\b(TR s\.|PDF s\.|TR \d|PDF \d)',txt): ek.append('Türkçe baskı/PDF sayfası kullanılmış: '+txt[max(0,m.start()-40):m.end()+10]); break
for k in j.get('katkilar',[]):
    n=len(k.get('metin','').split())
    if n<110: ek.append(f'katki {k.get("no")}: metin {n} kelime (en az 120)')
    if not re.search(r'GAS [IVX]+, \d',k.get('gas','')): ek.append(f'katki {k.get("no")}: gas biçimi "{k.get("gas")}"')
for i,e in enumerate(j.get('eserler',[]),1):
    if not re.search(r'GAS [IVX]+, \d',e.get('gas','')): ek.append(f'eser {i}: gas biçimi "{e.get("gas")}"')
for f in ('biyografi','ilmi_sahsiyet'):
    for i,x in enumerate(j.get(f,[]) if isinstance(j.get(f),list) else []):
        if not re.search(r'\(GAS [IVX]+',x): ek.append(f'{f}[{i}]: parantez içi GAS atfı yok')
# sayfa doğrulaması
r=subprocess.run(['python3',f'{ARAC}/atifdogrula.py',R,slug],capture_output=True,text=True,env=dict(os.environ,GAS_TEK_JSON=os.path.abspath(p)))
at=r.stdout.strip().splitlines()
print('ŞEMA:', 'temiz' if not sorun else ''); [print('  ',x[:300]) for x in sorun]
print('EK:', 'temiz' if not ek else ''); [print('  ',x[:300]) for x in ek]
print('SAYFA:', at[0] if at else r.stderr[-300:]); [print('  ',x) for x in at[1:30]]
