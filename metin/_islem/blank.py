import sys,os,glob,json
from PIL import Image
import numpy as np
v=sys.argv[1]
res=[]
for f in sorted(glob.glob(f'{v} sayfalar/*.png')):
    sz=os.path.getsize(f)
    if sz>250000: continue
    im=Image.open(f).convert('L').resize((270,360))
    a=np.asarray(im)[:340]  # alt şeridi at
    dark=(a<200).mean()
    res.append((os.path.basename(f),sz,round(float(dark),4)))
print(v,json.dumps(res))
