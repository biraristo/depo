import json,sys,pickle,os
sys.path.insert(0,'.')
from repair import *
if os.path.exists('model.pkl'): m=pickle.load(open('model.pkl','rb'))
else:
    texts=[open(f'txt/{v}.txt',encoding='utf-8').read() for v in range(1,18)]
    m=build_model(texts); pickle.dump(m,open('model.pkl','wb'))
v,pg=int(sys.argv[1]),int(sys.argv[2])
P=json.load(open(f'pj/{v}.json'))
lines,nf,nl=process_page(P[pg-1],m)
print('fills',nf,'of',nl)
for L in lines: print(' '.join(fix_token(w[4]) for w in L['w']))
