# Curated by Paata Ivanisvili
# Search for identities  sum_v A_v (H_v^2 + mu) = p(mu)  and  sum_v A_v H_v^2 = H_x  in U(sl_2),
# H_x = e0, H_y = e0 - em, H_z = e0 - ep ; em = d/dz, e0 = z d/dz, ep = z^2 d/dz.
# PBW basis em^i e0^j ep^k. [e0,em] = -em, [e0,ep] = ep, [em,ep] = 2 e0.
import sympy as sp
from functools import lru_cache
mu = sp.symbols('mu')

def add(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = sp.expand(r.get(k, 0) + c * v)
        if r[k] == 0: del r[k]
    return r

@lru_cache(None)
def left_e0(i, j, k):          # e0 * em^i e0^j ep^k = em^i (e0 - i) e0^j ep^k
    r = {(i, j + 1, k): sp.Integer(1)}
    if i: r[(i, j, k)] = sp.Integer(-i)
    return r

@lru_cache(None)
def left_ep(i, j, k):          # ep * em^i e0^j ep^k ; ep em = em ep - 2 e0
    if i == 0:                 # ep e0^j = (e0-1)^j ep
        r = {}
        for a in range(j + 1):
            r[(0, a, k + 1)] = sp.binomial(j, a) * (-1) ** (j - a)
        return r
    r = {}
    for (a, b, c), v in left_ep(i - 1, j, k).items():   # em * (ep * em^{i-1} ...)
        r = add(r, {(a + 1, b, c): v})
    for t, v in left_e0(i - 1, j, k).items():
        r = add(r, {t: -2 * v})
    return r

def lmul(g, p):
    r = {}
    for (i, j, k), v in p.items():
        if g == 'm': r = add(r, {(i + 1, j, k): v})
        elif g == '0': r = add(r, left_e0(i, j, k), v)
        else: r = add(r, left_ep(i, j, k), v)
    return r

def lin(c, p):                 # (cm em + c0 e0 + cp ep) * p
    r = {}
    for g, x in zip('m0p', c):
        if x: r = add(r, lmul(g, p), x)
    return r

one = {(0, 0, 0): sp.Integer(1)}
H = {'x': (0, 1, 0), 'y': (-1, 1, 0), 'z': (0, 1, -1)}
Q = {v: add(lin(H[v], lin(H[v], one)), one, mu) for v in H}

def monos(d):
    return [(i, j, k) for i in range(d + 1) for j in range(d + 1 - i) for k in range(d + 1 - i - j)]

def mono_times(m, p):
    r = p
    for g, n in (('p', m[2]), ('0', m[1]), ('m', m[0])):
        for _ in range(n): r = lmul(g, r)
    return r

def solve(target, d, sub=None):
    cols, names = [], []
    for v in 'xyz':
        for m in monos(d):
            q = Q[v] if sub is None else {k: sp.expand(c).subs(mu, sub) for k, c in Q[v].items() if sp.expand(c).subs(mu, sub) != 0}
            cols.append(mono_times(m, q)); names.append((v, m))
    keys = sorted({k for c in cols for k in c} | set(target))
    A = sp.Matrix(len(keys), len(cols), lambda i, j: cols[j].get(keys[i], 0))
    b = sp.Matrix(len(keys), 1, lambda i, _: target.get(keys[i], 0))
    aug = A.row_join(b)
    R, piv = aug.rref(simplify=True)
    if len(cols) in piv: return None
    sol = {names[p]: sp.factor(R[i, len(cols)]) for i, p in enumerate(piv) if R[i, len(cols)] != 0}
    return sol

if __name__ == '__main__':
    for d in (1, 2):
        s = solve(one, d, sub=sp.Rational(3, 7)); print('mu=3/7, 1 in ideal with deg A <=', d, ':', s is not None, flush=True)
        if s is not None: break
    for val in (0, sp.Rational(-1, 4), -1, 1):
        s = solve(one, d, sub=val); print('   mu =', val, ': 1 in ideal (deg <= %d):' % d, s is not None, flush=True)
    for v in 'xyz':
        t = lin(H[v], one)
        for dd in (0, 1, 2):
            s = solve(t, dd, sub=0)
            if s is not None: print('H_%s = sum A_v H_v^2, deg A <= %d:' % (v, dd), s, flush=True); break
        else: print('H_%s not found' % v, flush=True)
