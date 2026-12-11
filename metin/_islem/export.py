import json,os
out=os.path.expanduser('~/mnt/Güncel/metin'); os.makedirs(out,exist_ok=True)
tot=0
for v in range(1,18):
    R=json.load(open(f'c4/{v}.json'))
    md=[]; js=[]
    for o in R:
        md.append(f"\n<!-- sayfa pdf={o['pdf']} tr={o.get('pno') or ''} -->")
        if o['hdr']: md.append(f"<!-- üstbilgi: {' | '.join(o['hdr'])} -->")
        for P in o['paras']:
            t=P['text'].strip()
            if not t: continue
            md.append(t if P['cls']!='foot' else t.replace('[^','[^',1))
            tot+=len(t.split())
        js.append({'pdf':o['pdf'],'sayfa':o.get('pno'),'ustbilgi':o['hdr'],'paragraflar':[{'tur':{'normal':'ana','small':'kucuk','foot':'dipnot'}.get(P['cls'],P['cls']),'metin':P['text']} for P in o['paras'] if P['text'].strip()]})
    open(f'{out}/cilt_{v:02d}.md','w').write(f'# Arap-İslam Bilimler Tarihi – Cilt {v}\n'+'\n\n'.join(md)+'\n')
    json.dump(js,open(f'{out}/cilt_{v:02d}.json','w'),ensure_ascii=False,indent=0)
print('toplam kelime',tot)
