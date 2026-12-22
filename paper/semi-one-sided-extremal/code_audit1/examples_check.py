# Curated by Paata Ivanisvili
# Paper audit 1: Proposition 1.4(b),(c) recomputed from the description in the text only (own code, mpmath, 60 digits; formula (8.1) for (b), linear system for (c)).
import mpmath as mp
mp.mp.dps = 60
def delta(at, N):
    z = [mp.expjpi(-2*x) for _, x in at]; pw = [mp.mpc(m) for m, _ in at]; c = [None]
    for q in range(1, N+1): pw = [p*t for p, t in zip(pw, z)]; c.append(mp.fsum(pw))
    d = [mp.mpc(1)]
    for k in range(1, N+1): d.append(-mp.mpf(2)/k*mp.fsum(q*c[q]*d[k-q] for q in range(1, k+1)))
    return d
val = lambda v, x: abs(mp.polyval(v[::-1], mp.expjpi(2*x)))**2
# (b)
g = lambda t: 600*t+mp.mpf('.35')*mp.cot(t/2); s0 = 2*mp.asin(mp.sqrt(mp.mpf('.175')/600)); lo, hi = g(s0)/(2*mp.pi), g(2*mp.pi-s0)/(2*mp.pi); js = [j for j in range(0, 601) if lo < j < hi]; ts = []
for j in js:
    a, b = s0, 2*mp.pi-s0
    for _ in range(60): c = (a+b)/2; a, b = (c, b) if g(c) < 2*mp.pi*j else (a, c)
    ts.append(a)
w = [1/max(600-mp.mpf('.175')/mp.sin(t/2)**2, 120) for t in ts]; S = mp.fsum(w); r = lambda x, k: mp.nint(x*10**k)/mp.mpf(10)**k; ms = [r(mp.mpf('.9')*x/S, 9) for x in w]; ms[0] += mp.mpf('.9')-mp.fsum(ms)
at = [(mp.mpf('.4'), mp.mpf(0))]+[(4*m, r(t/(2*mp.pi), 7)) for m, t in zip(ms, ts)]; d = delta(at, 600); G = mp.fsum(abs(t)**2 for t in d[:600]); v = [mp.mpc(1)]+[-d[600]/G*mp.conj(d[600-i]) for i in range(1, 601)]
print('(b) j from %d to %d (%d values), total mass %s, |v|^2 = %s, int |v|^2 dmu = %s, 4 Lambda(4,1)^2 = 324, 1+4M^2 = 65' % (js[0], js[-1], len(js), mp.nstr(mp.fsum(m for m, _ in at), 15), mp.nstr(mp.fsum(abs(t)**2 for t in v), 10), mp.nstr(mp.fsum(m*val(v, x) for m, x in at), 10)))
for j in (7,): print('    solutions of 600t+0.35cot(t/2) = 14 pi:', [mp.nstr(mp.findroot(lambda t: g(t)-14*mp.pi, s), 8) for s in (.023, .05)], '; the left side increases for %s < t < 2pi - %s' % (mp.nstr(s0, 6), mp.nstr(s0, 6)))
# (c)
W = [mp.mpf(s) for s in '.3513 .2839 .0185 .0429 .0106 .2929'.split()]; X = [mp.mpf(s) for s in '.62066 .95487 .96006 .96457 .75003 .2908'.split()]; K = [3, 6, 9, 12]; M = mp.mpf('1.0275'); at = [(M*a/mp.mpf('1.0001'), x) for a, x in zip(W, X)]; d = delta(at, 12)
A = mp.matrix(4, 12); b = mp.matrix(4, 1)
for i, k in enumerate(K):
    b[i] = -d[k]
    for l in range(1, k+1): A[i, l-1] = d[k-l]
v = [mp.mpc(1)]+list(A.H*mp.lu_solve(A*A.H, b)); E = [mp.mpf(1)]
for q in range(1, 5): E.append(2*M/q*mp.fsum((q-p)*E[p] for p in range(q)))
print('(c) total mass %s, cost = %s, D(M,4) = %s, |v(0.28385)| = %s, Lambda(M,4) = %s' % (mp.nstr(mp.fsum(m for m, _ in at), 10), mp.nstr(mp.sqrt(mp.fsum(abs(t)**2 for t in v)), 8), mp.nstr(mp.sqrt(mp.fsum(t*t for t in E)), 8), mp.nstr(mp.sqrt(val(v, mp.mpf('.28385'))), 8), mp.nstr(mp.fsum(E), 8)))
cu = [(M/3, mp.mpf(j)/3) for j in range(3)]; d = delta(cu, 12)
for i, k in enumerate(K):
    b[i] = -d[k]
    for l in range(1, k+1): A[i, l-1] = d[k-l]
print('    equal masses at the cube roots of 1 (Theorem 2(c), d = 3): cost = %s' % mp.nstr(mp.sqrt(1+mp.fsum(abs(t)**2 for t in A.H*mp.lu_solve(A*A.H, b))), 8))
