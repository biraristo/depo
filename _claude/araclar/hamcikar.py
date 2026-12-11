# Yeni âlim için ham çıkarım.
# Kullanım: hamcikar.py <depo> <slug>
# Çıktı: _claude/is/<slug>/ana.txt  (yoğun kümeler: ana madde ve geniş bölümler, aradaki isimsiz paragraflar dahil)
#        _claude/is/<slug>/dagilik.txt (diğer tekil geçişler, isim çevresi pencereli)
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); from yol import ARAC, DEPO, IS
import json, re, sys, os, pickle
R, slug = sys.argv[1], sys.argv[2]
sys.path.insert(0, ARAC)
V = __import__('onbellek').yukle()
L = {x['id']: x for x in json.load(open(f'{R}/alimler/ilk_100_alim.json', encoding='utf-8'))}
rx = re.compile(L[slug]['sorgu'])
GAP, MINHIT, AFTER = 6, 4, 4
os.makedirs(f'{IS}/{slug}', exist_ok=True)
ana, dag = [], []
def is_head(p):
    t = p.strip()
    if not t or len(t) > 90 or t.startswith(('[^', '|', '(', '-')): return False
    letters = [c for c in t if c.isalpha()]
    return len(letters) >= 4 and sum(c.isupper() for c in letters) / len(letters) > 0.85
for v, rows in V.items():
    heads = [i for i, r in enumerate(rows) if is_head(r[2])]
    inmain = set()
    for k, h in enumerate(heads):
        if rx.search(rows[h][3]):
            end = heads[k + 1] if k + 1 < len(heads) else len(rows)
            blk = [rows[i][2] for i in range(h, end)]
            ana.append(f'##### GAS {v}, s.{rows[h][0]} — ANA MADDE: {rows[h][2].strip()} ({end-h} paragraf)\n' + '\n\n'.join(blk))
            inmain |= set(range(h, end))
    hits = [i for i, (pg, ms, p, n) in enumerate(rows) if rx.search(n) and i not in inmain]
    if not hits: continue
    clusters, cur = [], [hits[0]]
    for i in hits[1:]:
        if i - cur[-1] <= GAP: cur.append(i)
        else: clusters.append(cur); cur = [i]
    clusters.append(cur)
    for c in clusters:
        if len(c) >= MINHIT:
            a, b = c[0], min(len(rows) - 1, c[-1] + AFTER)
            blk = []
            for i in range(a, b + 1):
                pg, ms, p, n = rows[i]
                blk.append(p)
            pg0 = rows[a][0]
            ana.append(f'##### GAS {v}, s.{pg0} — küme ({len(c)} isabet, {b-a+1} paragraf)\n' + '\n\n'.join(blk))
        else:
            for i in c:
                pg, ms, p, n = rows[i]
                if len(p) > 900:
                    r = len(p) / max(1, len(n)); segs = []
                    for m in rx.finditer(n):
                        x = max(0, int(m.start() * r) - 400); y = min(len(p), int(m.end() * r) + 500)
                        if segs and x <= segs[-1][1]: segs[-1][1] = max(segs[-1][1], y)
                        else: segs.append([x, y])
                    p = ' […] '.join(p[x:y] for x, y in segs)
                dag.append(f'=== GAS {v}, s.{pg}{("→"+ms[-1]) if ms else ""}\n{p}')
open(f'{IS}/{slug}/ana.txt', 'w', encoding='utf-8').write('\n\n'.join(ana))
open(f'{IS}/{slug}/dagilik.txt', 'w', encoding='utf-8').write('\n'.join(dag))
print(f'{slug}: ana {len(ana)} küme {sum(len(x) for x in ana)//1000}KB | dağınık {len(dag)} blok {sum(len(x) for x in dag)//1000}KB')
