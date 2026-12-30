# Curated by Paata Ivanisvili
"""rounding of a certificate: slim(c, d, D): multipliers to d digits, matrices and coefficients of c to D digits; the matrices B get a small multiple of their diagonal; theta (H) is computed again from the other multipliers"""
import copy
from decimal import Decimal, Context, ROUND_HALF_EVEN, ROUND_CEILING
from fractions import Fraction as F
def rd(q, d, up=False):
    """decimal with d digits next to the rational number q (up: not smaller)"""
    if q == 0: return '0'
    x = Context(prec=d+8, rounding=ROUND_CEILING if up else ROUND_HALF_EVEN).divide(Decimal(q.numerator), Decimal(q.denominator)); x = Context(prec=d, rounding=ROUND_CEILING if up else ROUND_HALF_EVEN).plus(x).normalize(); s = '%s' % x; t = format(x, 'f'); return t if len(t) <= len(s)+2 else s
def mat(z, D, eps):
    if isinstance(z[0], list):
        n = len(z); assert all(len(r) == n for r in z); t = mat([z[l][k] for k in range(n) for l in range(k+1)], D, eps); M = [[None]*n for _ in range(n)]; i = 0
        for k in range(n):
            for l in range(k+1): M[l][k] = M[k][l] = t[i]; i += 1
        return M
    return mat0(z, D, eps)
def mat0(z, D, eps):
    """upper triangle, columns after each other or rows? : only the positions of the diagonal matter; order of the file: k-th column holds rows 0..k"""
    n = 0
    while n*(n+1)//2 < len(z): n += 1
    q = [F(w) for w in z]; dg = [q[k*(k+1)//2+k] for k in range(n)]; out = []; i = 0
    for k in range(n):
        for l in range(k+1):
            s = (float(dg[k])*float(dg[l]))**.5
            if l == k: v = q[i]*(1+eps); out.append(rd(v, D, True))
            else:
                e = abs(float(q[i]))/s if s else 0
                import math
                out.append('0' if q[i] == 0 or e < 10**-D else rd(q[i], max(1, D+math.floor(math.log10(e))+1)))
            i += 1
    return out
SC = ['k0', 'h1', 'k', 'l', 'bg', 'bD', 'a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'G', 'P0', 'J', 'P', 'Qd', 'Qt', 'DY', 'U0', 'Ud', 'Ut', 'Bg', 'DX', 'Dd', 'Dt', 'Dg', 'DD', 'p11', 'p12', 'p22', 'Bff', 'Bfg', 'Bgg', 'BfD', 'BgD', 'BDD']
def slim(c, d, D, fa=F(1, 2), eps=None, R=None, d2=None):
    d2 = d2 or d; f2 = lambda z: [rd(F(w), d2) for w in z]
    c = copy.deepcopy(c); p = c['p']; eps = eps if eps is not None else F(1, 10**(D-3)); f = lambda z: [f(w) for w in z] if isinstance(z, list) else rd(F(z), d)
    for k in ('BE', 'Bk'):
        if c.get(k): c[k] = {a: mat(b, D, eps) for a, b in c[k].items()}
    for k in SC:
        if k in p: p[k] = rd(F(p[k]), D+4)
    for k in ('xm', 'kap'):
        if c.get(k): c[k] = [{a: rd(F(b), D+4) for a, b in z.items()} for z in c[k]] if isinstance(c[k], list) else {a: rd(F(b), D+4) for a, b in c[k].items()}
    for k in ('la', 'ga', 'be'): p[k] = f2(p[k])
    if c.get('ks'): c['ks'] = f2(c['ks'])
    for k in ('eta', 'psi', 'y1', 'N', 'M', 'W1', 'W2', 'W3', 'W4', 'tau', 'taug', 'tauD', 'bb'):
        if k in p: p[k] = f(p[k])
    for k in ('pe', 'vV', 'vG', 'vY', 'vD'):
        if c.get(k): c[k] = f(c[k])
    for k in ('lat', 'wu', 'sg', 'cap', 't2', 'tr', 'pb'):
        if c.get(k): c[k] = [z[:-1]+[f(z[-1])] for z in c[k]]
    kn = [F(z) for z in c['kn']]; i0 = F(c['i0']); N = len(kn)-1; Nx = [F(z) for z in p['N']] if 'N' in p else [F(p['M'])]*(N+1); Hn = []
    for i in range(N):
        h = kn[i+1]-kn[i]; cc = F(p['eta'][i])+F(p['bb'])-(F(p['psi'][i+1])-F(p['psi'][i]))/h; dN = (Nx[i+1]-Nx[i])/h; need = max((cc-dN*dd)**2/(4*Nx[k]) if Nx[k] else (F(0) if cc == dN*dd else F(10)**30) for k in (i, i+1) for dd in (R-i0, kn[k]-i0)); A0 = F(p['bb'])+(F(p['y1'][i+1])-F(p['y1'][i]))/h; Hn.append(max(F(0), need-A0))
    old = [F(z) for z in p['H']]; p['H'] = [rd(z*(1+F(1, 10**d)), d, True) if z else '0' for z in Hn]; c['a'] = rd(F(c['a'])*fa, 3); c['_dH'] = max(float(abs(F(a)-b)/(abs(b)+F(1, 10**9))) for a, b in zip(p['H'], old)); return c
