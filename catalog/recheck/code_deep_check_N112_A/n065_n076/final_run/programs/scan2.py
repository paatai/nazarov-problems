# Curated by Paata Ivanisvili
"""second scan of all records for n = 65 to 76 (points 1 and 2 of READER_A.md): first knot, fields outside the proof text, order of the iota-intervals"""
import json, lzma, tarfile, collections
from fractions import Fraction as F
EX = '/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n112_middle'; val = collections.defaultdict(collections.Counter); kn0 = []; io = 0; nz = collections.Counter(); xf = collections.Counter(); Xk = collections.Counter(); pk = collections.Counter(); rat = []
for n in range(65, 77):
    t = tarfile.open('%s/certs_%d.tgz' % (EX, n)); C = [json.loads(l) for l in lzma.decompress(t.extractfile('certs_%d/n%d_strip.jsonl.xz' % (n, n)).read()).decode().split('\n') if l.strip()]
    for c in C:
        io += not F(c['iota'][0]) < F(c['iota'][1])
        if c['type'] != 'sdp': continue
        kn0.append(F(c['kn'][0]))
        for k in ('zl', 'phi', 'l-', 'l+', 'g-', 'g+', 'ext', 'eid', 'Be', 'Bphi', 'ph', 'ce', 'pe', 'ul', 'vm', 'gm', 'V1ap'):
            if k in c: v = c[k]; val[k][str(v)[:40] if not isinstance(v, (list, dict)) else '%s of length %d' % (type(v).__name__, len(v))] += 1
        for z in c['xf']: xf[(z[0], z[1] if z[0] == 'D' else 's')] += 1
        for z in c['xm']: Xk.update(z.keys())
        pk.update(c['p'].keys()); rat += [float(F(y)/F(c['kn'][k])) for k, y, w in c['t2']]
print('first knot in [%.4f,%.4f]; intervals of iota in the wrong order: %d' % (min(kn0), max(kn0), io))
for k in val: print('field', k, dict(val[k]) if len(val[k]) < 8 else '%d different values, e.g. %s' % (len(val[k]), list(val[k])[:3]))
print('extra functions xf:', dict(xf)); print('keys of xm:', sorted(Xk)); print('keys of p:', sorted(pk)); print('t2: y*/x_k in [%.4f,%.4f]' % (min(rat), max(rat)))
