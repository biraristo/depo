import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json,re,gzip,base64,os,sys
def oku(h):
    m=re.search(r'window\.GAS_DB_GZ = "([^"]+)"',h); return m, json.loads(gzip.decompress(base64.b64decode(m.group(1))))
def backlinks(alimler,sira):
    bl={}
    for s in sira:
        a=alimler[s]
        for r in a.get('iliskiler',[]):
            t=r.get('hedef')
            if t in alimler and t!=s:
                bl.setdefault(t,[]).append({"kaynak_id":s,"kaynak_ad":a.get('ad_kisa'),"tur":r.get('tur'),"ozet":r.get('ozet'),"gas":r.get('gas')})
    return bl
