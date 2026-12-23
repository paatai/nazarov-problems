# Curated by Paata Ivanisvili
# Paper audit 1, test 3 (own code): (C) the exchange links of Section 7.3 (Lemma 7.3, (7.17)-(7.21)) for a cube with m cells, dimension 4, p < 2 < q;
# (D) the zone kernels and connecting kernels of Section 8.3 (Lemma 8.2), dimension 3.  Finite model as in chains.py, exact up to rounding.
import numpy as np
from chains import consts, rank_kernel, T, Ts
rng = np.random.default_rng(11)
class Balls:                                                           # a list of balls with radius, a, a'
    def __init__(s, d, rho, a, a1):
        s.d, s.rho, s.a, s.a1 = d, np.array(rho), np.array(a), np.array(a1); s.nb = len(rho); s.I0, s.I1, s.sm = consts(d); s.vol = np.array([s.I0, s.I1])[None]*s.rho[:, None]**d
    def ip(s, u, f): return float(np.sum(u*f*s.vol))
    def n(s, i, k, prime=False): v = np.zeros((s.nb, 2)); v[i, k-1] = 1/((s.a1 if prime else s.a)[i]*s.vol[i, k-1]); return v
    def f(s, idx, c1, c2, prime=False): v = np.zeros((s.nb, 2)); a = (s.a1 if prime else s.a)[idx]; v[idx, 0] = c1*a; v[idx, 1] = c2*a; return v
def part_C(m, J=6, d=4, ka=2.4, kb=1.8):                               # default: p = 1.2, q = 1.6, kappa < 3/p, kappa' < 3/q, kappa + kappa' > 4
    before, after, onarc = 4, 5, 6                                     # balls of a chain before / after the exit (all radius rho_J, plus two larger ones)
    rho, a, a1, chain, arc = [], [], [], [], []
    def ball(i): b = min(i, J); rho.append(2.0**(-b-5)); a.append(.5*2.0**(ka*b)); a1.append(.5*2.0**(kb*b)); return len(rho)-1
    for l in range(m): chain.append([ball(i) for i in range(1, J+before+after)])
    for l in range(m-1): arc.append([ball(J) for _ in range(onarc)])
    B = Balls(d, rho, a, a1); ex = J+before-1                          # position (in the list) of the last ball in Q
    g, A, h = (rng.normal(size=m)*10**rng.uniform(-1, 1, m) for _ in range(3)); b = rng.normal(size=m); b += (np.sum(h*A)-np.sum(g*b))/np.sum(g*g)*g   # flux: sum(hA-gB)=0
    F = np.concatenate([[0], np.cumsum(h*A-g*b)]); F[-1] = 0
    K = []
    for l in range(m):
        c = chain[l]; e = [B.f(c, 1, 0), B.f(c, 0, 1)]; e1 = [B.f(c, 1, 0, True), B.f(c, 0, 1, True)]
        for j in range(len(c)-1):
            i, i1 = c[j], c[j+1]; be = B.n(i1, 1, True)-B.n(i, 1, True); be1 = B.n(i1, 1)-B.n(i, 1)
            if j != ex: K += [(be, B.n(i, 2)), (B.n(i, 2, True), be1)]; continue
            Hm = arc[l-1][-1] if l > 0 else None; Hp = arc[l][0] if l < m-1 else None; H = [x for x in (Hm, Hp) if x is not None]
            f3 = B.f([i], g[l], A[l])+B.f(H, 1, 0); f31 = B.f([i], h[l], b[l], True)+B.f(H, 1, 0, True)
            g3 = -A[l]*B.n(i, 1, True)+A[l]*B.n(i1, 1, True)-g[l]*B.n(i1, 2, True); g31 = -b[l]*B.n(i, 1)+b[l]*B.n(i1, 1)-h[l]*B.n(i1, 2)
            if Hm is not None: g3 = g3-F[l]*B.n(Hm, 1, True)
            if Hp is not None: g3 = g3+F[l+1]*B.n(Hp, 1, True)
            def third(x, y, pr):
                V = x*x+y*y
                return (x*(B.n(i, 1, pr)-B.n(i1, 1, pr))+y*(B.n(i, 2, pr)-B.n(i1, 2, pr)))/V if V > 1 else B.n(H[0], 1, pr)
            K += rank_kernel(B.ip, e+[f3], e1+[f31], [B.n(i1, 1), B.n(i1, 2), third(g[l], A[l], False)], [B.n(i1, 1, True), B.n(i1, 2, True), third(h[l], b[l], True)], [0*be, be, g3], [0*be, be1, g31])
    for l in range(m-1):
        for x, y in zip(arc[l], arc[l][1:]): K.append((F[l+1]*(B.n(y, 1, True)-B.n(x, 1, True)), B.n(x, 1)))
    pi = [x for r in arc for x in r]
    f1 = sum(B.f(chain[l][:ex+1], g[l], A[l]) for l in range(m))+B.f(pi, 1, 0); f2 = sum(B.f(chain[l][:ex+1], h[l], b[l], True) for l in range(m))+B.f(pi, 1, 0, True)
    inside = np.zeros(B.nb, bool); inside[pi] = True
    for l in range(m): inside[chain[l][:ex+1]] = True
    for nm, val, co, pr in (('Z  f_Q^1', T(B.ip, K, f1), A, True), ('Z* f_Q^2', Ts(B.ip, K, f2), b, False)):
        want = -sum(co[l]*B.n(chain[l][0], 1, pr) for l in range(m)); r = val-want; sc = np.max(np.abs(want))
        print('   m = %d, %s: error inside Q %.1e (relative), on the new balls %.1e, on the balls after the exits %.1e' % (m, nm, np.max(np.abs(r[inside]))/sc, np.max(np.abs(r[pi]))/sc, np.max(np.abs(r[~inside]))/sc))
def part_D(J=5, zones=3, per=22, d=3, ka=1.6, kb=1.6):
    M = J+zones*per; idx = list(range(M)); ib = np.minimum(np.arange(1, M+1), J); B = Balls(d, 2.0**(-ib-5), .5*2.0**(ka*ib), .5*2.0**(kb*ib))
    e = [B.f(idx, 1, 0), B.f(idx, 0, 1)]; e1 = [B.f(idx, 1, 0, True), B.f(idx, 0, 1, True)]
    V = {k: rng.normal(size=2)*10**rng.uniform(-1, 1) for k in range(1, zones+1)}; K = []
    for i in range(J-1): K += [(B.n(i+1, 1, True)-B.n(i, 1, True), B.n(i, 2)), (B.n(i, 2, True), B.n(i+1, 1)-B.n(i, 1))]     # ordinary links 1 <= i < J
    span = {k: (J+(zones-k)*per, J+(zones-k+1)*per-1) for k in V}      # zone number `zones` comes first
    nul = np.zeros((B.nb, 2))
    def dual(k, i, w, pr):
        a, b = span[k]
        if not a <= i <= b: return nul
        v1, v2 = V[k]/np.hypot(*V[k]); return v1*B.n(i, 1, pr)+v2*B.n(i, 2, pr) if w == 'V' else -v2*B.n(i, 1, pr)+v1*B.n(i, 2, pr)
    for k in V:
        for i in range(span[k][0], span[k][1]+1): K += [(dual(k, i, 'U', True), dual(k, i-1, 'V', False)-dual(k, i-2, 'V', False)), (dual(k, i, 'V', True), dual(k, i+1, 'U', False)-dual(k, i+2, 'U', False))]
    def co(k, x): v = V[k]/np.hypot(*V[k]); return x[0]*v[0]+x[1]*v[1], -x[0]*v[1]+x[1]*v[0]
    E = np.eye(2)
    for k in sorted(V, reverse=True):                                  # connecting kernel at the beginning of zone k
        a = span[k][0]; r, r1 = [], []
        for x in E:
            xv, xu = co(k, x); t = xv*dual(k, a+1, 'U', True); t1 = xv*dual(k, a+1, 'U', False)
            if k == zones: t = t+x[1]*B.n(J-1, 1, True); t1 = t1+x[1]*B.n(J-1, 1)
            else: yv, yu = co(k+1, x); bb = span[k+1][1]; t = t+yu*dual(k+1, bb-1, 'V', True); t1 = t1+yu*dual(k+1, bb-1, 'V', False)
            r.append(-t); r1.append(-t1)
        K += rank_kernel(B.ip, e, e1, [B.n(a, 1), B.n(a, 2)], [B.n(a, 1, True), B.n(a, 2, True)], r, r1)
    worst = {'Z ': 0, 'Z*': 0}; wrong = 0
    for k in V:
        a, b = span[k]; g, A = V[k]
        for c in range(a+5, (b if k == 1 else b-5)+1):
            for nm, pr, op in (('Z ', False, T), ('Z*', True, Ts)):
                val = op(B.ip, K, B.f(list(range(c+1)), g, A, pr)); val = val+A*B.n(0, 1, not pr); sc = np.max(np.abs(A*B.n(0, 1, not pr)))
                if c+2 < B.nb: val[c+2] = 0
                worst[nm] = max(worst[nm], np.max(np.abs(val))/sc)
            if k > 1:                                                  # control: the vector V_k cut in the zone k-1
                c2 = span[k-1][0]+9; val = T(B.ip, K, B.f(list(range(c2+1)), g, A))+A*B.n(0, 1, True); val[c2+2] = 0; wrong = max(wrong, np.max(np.abs(val))/np.max(np.abs(A*B.n(0, 1, True))))
    print('   %d zones: largest error of Lemma 8.2 over all zones and all allowed cuts: Z %.1e, Z* %.1e ; control, cut in the wrong zone: %.1e' % (zones, worst['Z '], worst['Z*'], wrong))
print('(C) dimension 4, exchange links: Z f_Q^1 = -A chi_I, Z* f_Q^2 = -B chi_I inside Q')
for m in (2, 3, 6, 9): part_C(m)
print('    the same for p = 1.1, q = 2.2: kappa = 2.72 < 3/p, kappa\' = 1.33 < 3/q, kappa + kappa\' > 4')
part_C(5, ka=2.72, kb=1.33)                                            # p = 1.1: kappa < 2.727 ; q = 2.2: kappa' < 1.364 ; 1/p + 1/q = 1.3636 > 4/3
print('(D) dimension 3, zones')
for z in (2, 3, 4): part_D(zones=z)
