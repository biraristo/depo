import re,html,json,sys,os
v=sys.argv[1]
t=open(os.path.expanduser(f'~/w/bb/{v}.html'),encoding='utf-8').read()
pages=re.split(r'<page ',t)[1:]
out=[]
wre=re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>')
for pg in pages:
    lig=[]; blocks=[]
    for bl in re.findall(r'<block[^>]*>(.*?)</block>',pg,re.S):
        lines=[]
        for ln in re.findall(r'<line[^>]*>(.*?)</line>',bl,re.S):
            ws=[[round(float(a),1),round(float(b),1),round(float(c),1),round(float(d),1),html.unescape(e)] for a,b,c,d,e in wre.findall(ln)]
            ws2=[w for w in ws if not (w[1]>=841 and w[4] in('fi','fl','ff','ffi','ffl'))]
            lig+= [w[4] for w in ws if w[1]>=841 and w[4] in('fi','fl','ff','ffi','ffl')]
            if ws2: lines.append(ws2)
        if lines: blocks.append(lines)
    out.append({'lig':lig,'b':blocks})
json.dump(out,open(os.path.expanduser(f'~/w/pj/{v}.json'),'w'),ensure_ascii=False)
from collections import Counter
print(v,len(out),'lig',Counter(l for p in out for l in p['lig']))
