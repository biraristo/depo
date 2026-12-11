import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,os,re,sys,collections
R=sys.argv[1]; A=f'{R}/alimler'
ROOT=["id","ad_kisa","ad_tam","arapca_ad","lakaplar","bati_adlari","madde_seviyesi","sablon_tipi","donem","yuzyil_hicri","dogum","vefat","sehirler","cografya_ve_rota","disiplinler","epigraf_ozet","metodoloji_notu","adas_uyarisi","one_cikan_katkilar","biyografi","ilmi_sahsiyet","katkilar","kuramsal_kopus","harita_belge","iliskiler","eserler","nusha_dagilimi","kaynakca","tenkitler","gas_dizin","cilt_matrisi"]
SAB={"polimat","doga-mat","islami-ilimler","dil-edebiyat","cografya"}
STA={"Mevcut","İktibas","Tercüme","Kayıp","Şüpheli","Reddedilen"}
KAT={"aile-ogrenci","oncul","polemik","islam-etki","bati"}
KB=["dayanak","dayanak_turu","onculler","ihtiyat_kaydi","sonraki_etki","gas","baslik","metin","no","alan","alt_baslik"]
KAY=["klasik","nesir_tercume","incelemeler","kataloglar","genel_tarihler"]
top100={x['id'] for x in json.load(open(f'{A}/ilk_100_alim.json'))}
sehir=set(json.load(open(f'{A}/sehirler_koordinat.json')))
P=collections.defaultdict(list)
for d in sorted(os.listdir(A)):
    p=f'{A}/{d}/{d}.json'
    if not os.path.exists(p): continue
    try: j=json.load(open(p))
    except Exception as e: P[d].append(f'JSON BOZUK {e}'); continue
    def a(m): P[d].append(m)
    for k in ROOT:
        if k not in j: a(f'eksik alan {k}')
    for k in j:
        if k not in ROOT: a(f'fazla alan {k}')
    if j.get('id')!=d: a(f'id {j.get("id")}')
    if j.get('madde_seviyesi') not in {"A","B","C"}: a(f'seviye {j.get("madde_seviyesi")}')
    if j.get('sablon_tipi') not in SAB: a(f'sablon {j.get("sablon_tipi")}')
    if not isinstance(j.get('yuzyil_hicri'),int): a(f'yuzyil {j.get("yuzyil_hicri")!r}')
    for i,e in enumerate(j.get('eserler',[])):
        if e.get('statu') not in STA: a(f'statu eser{i+1}: {e.get("statu")}')
        for f in ["no","ad","alan","statu","ozet","nushalar","nesir_tercume","gas"]:
            if f not in e: a(f'eser{i+1} eksik {f}')
        if 'nushalar' in e and not isinstance(e['nushalar'],list): a(f'eser{i+1} nushalar liste değil')
        if e.get('no')!=i+1: a(f'eser no sırası {i+1}:{e.get("no")}')
    for i,k in enumerate(j.get('katkilar',[])):
        for f in KB:
            if not k.get(f) and k.get(f)!=0: a(f'katki{i+1} eksik/boş {f}')
        if k.get('no')!=i+1: a(f'katki no sırası {i+1}:{k.get("no")}')
    for r in j.get('iliskiler',[]):
        if r.get('kategori') not in KAT: a(f'iliski kategori {r.get("kategori")} ({r.get("hedef")})')
        h=r.get('hedef','')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',h or ''): a(f'iliski hedef slug {h!r}')
    for k in j.get('kuramsal_kopus',[]):
        if set(k)-{"konu","oncul","katki","modern","gas"} or not {"konu","oncul","katki","modern"}<=set(k): a(f'kopus anahtar {sorted(k)}')
    cm=j.get('cilt_matrisi',[])
    if [c.get('cilt') for c in cm]!=list(range(1,18)): a('cilt_matrisi sira')
    for c in cm:
        if c.get('durum') not in {"ana","var","yok"}: a(f'cilt durum {c.get("durum")}')
    kay=j.get('kaynakca',{})
    if not isinstance(kay,dict) or set(kay)!=set(KAY): a(f'kaynakca anahtar {sorted(kay) if isinstance(kay,dict) else type(kay)}')
    c=j.get('cografya_ve_rota',{})
    if not isinstance(c,dict) or not {"dogum_yeri","olum_yeri","faaliyet_merkezleri","seyahat_rotasi"}<=set(c): a(f'cografya anahtar {sorted(c) if isinstance(c,dict) else c}')
    txt=json.dumps(j,ensure_ascii=False)
    for s,_ in re.findall(r'\[\[([^\]|]+)\|([^\]]+)\]\]',txt):
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',s): a(f'link slug {s!r}')
    for f in ['adas_uyarisi','one_cikan_katkilar','biyografi','ilmi_sahsiyet','harita_belge','nusha_dagilimi','tenkitler','gas_dizin','lakaplar','bati_adlari','sehirler','disiplinler']:
        if f in j and not isinstance(j[f],list): a(f'{f} liste değil')
    s=json.load(open(f'{A}/{d}/durum.json'))
    if s.get('eser_sayisi')!=len(j.get('eserler',[])) or s.get('katki_sayisi')!=len(j.get('katkilar',[])): a(f'durum sayım {s.get("eser_sayisi")}/{s.get("katki_sayisi")} vs {len(j.get("eserler",[]))}/{len(j.get("katkilar",[]))}')
    if not os.path.exists(f'{A}/{d}/{d}.md'): a('md yok')
tot=collections.Counter()
for d,L in P.items():
    for m in L: tot[re.sub(r'\d+','#',m.split(':')[0].split(' (')[0])[:40]]+=1
for k,v in tot.most_common(): print(v,k)
print('---')
for d,L in P.items(): print(d,len(L),'|',' ; '.join(L[:6])[:400])
