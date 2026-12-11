import json,re,collections,pickle,sys
sys.path.insert(0,'.')
big=collections.Counter()
for v in range(1,18):
    for t in re.findall(r"[\wâîûÂÎÛʿʾ'\-]+",open(f'txt/{v}.txt',encoding='utf-8').read()): big[t]+=1
for k,n in json.load(open('filled.json')): big[k]+=n
pickle.dump(dict(big),open('big.pkl','wb')); print(len(big))
