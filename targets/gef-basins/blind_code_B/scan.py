import numpy as np, pickle
from explore import *
from gef_land import GEFLand
L_c, sk = pickle.load(open('sk100.pkl','rb'))
L = GEFLand(None, coeffs=L_c)
sad, mx = sk['sad'], sk['mx']; nz = sk['nz']
for k in range(len(sad)):
    dp, dm, ap, am = sk['dplus'][k], sk['dminus'][k], sk['aplus'][k], sk['aminus'][k]
    flag = ''
    if dp == dm: flag += ' SELF-ZERO'
    if ap == am: flag += ' SAME-MAX'
    print(k, np.round(sad[k],3), 'U=%.3f' % L.U(sad[k]), 'desc', dp, dm, 'asc', ap, am, flag)
pairs = {}
for k in range(len(sad)):
    dp, dm = sk['dplus'][k], sk['dminus'][k]
    if 0 <= dp < nz and 0 <= dm < nz and dp != dm:
        pairs.setdefault(tuple(sorted((dp, dm))), []).append(k)
print('double pairs', {p: v for p, v in pairs.items() if len(v) > 1})
for i, m in enumerate(mx): print('max', i, np.round(m, 3), 'U=%.3f' % L.U(m), '|psi|=%.3f' % abs(L.psi(m)))
