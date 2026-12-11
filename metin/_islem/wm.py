import os,glob,re,json
from PIL import Image
import numpy as np
tot={}
allres={}
for v in range(1,18):
    res=[]
    for f in sorted(glob.glob(f'{v} sayfalar/*.png')):
        if os.path.getsize(f)>200000: continue
        im=np.asarray(Image.open(f).convert('RGB').resize((270,360))).astype(int)[20:330]
        a=im.mean(axis=2)
        if (a<200).mean()>=0.02: continue
        sat=(im.max(axis=2)-im.min(axis=2))
        wm=(sat>12).mean()
        n=int(re.findall(r'\d+',os.path.basename(f))[0])
        res.append((n,round(float(wm),4)))
    allres[v]=res
    white=[n for n,w in res if w<0.005]
    wmk=[n for n,w in res if w>=0.005]
    print(f'C{v}: tamamen beyaz {len(white)} {white}  | filigranlı boş {len(wmk)} {wmk}')
json.dump(allres,open(os.path.expanduser('~/w/wm.json'),'w'))
