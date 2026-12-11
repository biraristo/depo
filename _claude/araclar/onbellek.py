# 17 cildin paragraf önbelleği (_claude/is/_cache.pkl). Yoksa metin/cilt_XX.md'den kurar.
import os, re, pickle, unicodedata
from yol import DEPO, IS
def norm(s):
    s = s.replace('ı', 'i').replace('İ', 'i')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[‘’'ʿʾ`´]", '', s.lower())
def yukle():
    C = os.path.join(IS, '_cache.pkl')
    if os.path.exists(C): return pickle.load(open(C, 'rb'))
    V = {}
    for v in range(1, 18):
        t = open(f'{DEPO}/metin/cilt_{v:02d}.md', encoding='utf-8').read()
        page = '?'; rows = []
        for p in re.split(r'\n\s*\n', t):
            ms = re.findall(r'\[(\d{1,4})\]', p)
            rows.append((page, ms, p.strip(), norm(p)))
            if ms: page = ms[-1]
        V[v] = rows
    pickle.dump(V, open(C, 'wb'))
    return V
