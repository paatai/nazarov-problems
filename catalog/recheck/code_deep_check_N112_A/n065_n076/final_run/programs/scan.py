# Curated by Paata Ivanisvili
"""the added input tests P1 to P8 of the repaired checkers on all records for n = 65 to 76, read directly from the packed files: field names, latitudes xi, cap radii b1, no fields mu, mm, pre, rR, passes, ax"""
import json, lzma, tarfile, glob, collections
from fractions import Fraction as F
EX = '/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n112_middle'; K = collections.Counter(); tot = 0; bad = 0
for n in range(65, 77):
    t = tarfile.open('%s/certs_%d.tgz' % (EX, n)); C = [json.loads(l) for l in lzma.decompress(t.extractfile('certs_%d/n%d_strip.jsonl.xz' % (n, n)).read()).decode().split('\n') if l.strip()]
    xi = [F(z[2]) for c in C for z in c.get('lat', [])]+[F(z[1]) for c in C for z in c.get('zl', [])]; b1 = [F(z[1]) for c in C for z in c.get('cap', [])]; ty = collections.Counter(c['type'] for c in C); K.update(k for c in C for k in c); tot += len(C)
    forb = [k for c in C for k in ('mu', 'mm', 'pre', 'rR', 'passes', 'ax', 'ball') if k in c]; ok = all(0 < x < 1 for x in xi) and all(0 < b <= 3 for b in b1) and not forb and all(c['n'] == n for c in C); bad += not ok
    print(n, dict(ty), 'xi in [%.4f,%.4f] (%d)' % (min(xi), max(xi), len(xi)), 'b1 in [%.3f,%.3f] (%d)' % (min(b1), max(b1), len(b1)) if b1 else 'no caps', 'forbidden fields:', forb, 'OK' if ok else 'NOT OK', flush=True)
print('records', tot, 'fields', dict(K), '; dimensions with a violation:', bad)
