# Curated by Paata Ivanisvili
"""Third reading for the record of part A2 (N134).  Own evaluation from the definitions, 60 digits (not interval arithmetic).

(1) Counterexamples to  int|v|^2 dmubar <= (1+2M)^2  for K={k}: the atoms are recomputed here from their description (roots of
    k t + a cot(t/2) = 2 pi j, masses proportional to 1/max(k-a/(2 sin^2(t/2)), k/5), rounded), then all quantities from
    j d_j = -2M sum_{q<=j} q mu^(q) d_{j-q},  v = 1-(d_k/G) sum_{i<k} conj(d_i) z^{k-i},  G = sum_{i<k}|d_i|^2.
(2) L_m(a)^2 <= T(a) := int_a^oo L_m(s)^2 e^{-(s-a)} ds  (one atom, K={1,..,n-1,k}, m=k-n):  T-L_m^2 as an exact polynomial in a, and the identity
    d/da [e^{-a}(m(T-L_m^2) - a L_m'(a)^2)] = (1-a) L_m'(a)^2 e^{-a}, checked exactly for m <= 25.
(3) cost^2 = sum |alpha_i|^2 and the system for the alpha_i (central difference), random measures and K, against the normal equations.
(4) For one atom at 1 and random K: e_i(1) = q_i(a)."""
import math, random
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 60


def nodes(k, s, a):
    g = lambda t: k*t+a/math.tan(t/2)
    t0 = 2*math.asin(math.sqrt(a/(2*k))); T = []
    j = math.ceil(g(t0)/(2*math.pi)+1e-9)
    while 2*math.pi*j <= g(2*math.pi-t0)-1e-9:
        l, h = t0, 2*math.pi-t0
        while h-l > 1e-15*h and (l+h)/2 not in (l, h):
            c = (l+h)/2
            l, h = (c, h) if g(c) < 2*math.pi*j else (l, c)
        T.append((l+h)/2); j += 1
    w = [1/max(k-a/2/math.sin(t/2)**2, k/5) for t in T]; S = sum(w)
    x = [Fr(round(t/(2*math.pi)*10**7), 10**7) for t in T]; m = [Fr(round((1-s)*c/S*10**9), 10**9) for c in w]
    m[0] += 1-Fr(str(s))-sum(m)
    return [Fr(0)]+x, [Fr(str(s))]+m


def one_element(k, M, x, w):
    z = [mp.expjpi(2*mp.mpf(t.numerator)/t.denominator) for t in x]; w = [mp.mpf(t.numerator)/t.denominator for t in w]
    cur = list(w); c = [mp.mpc(1)]; zb = [mp.conj(t) for t in z]
    for q in range(1, k+1):
        cur = [p*b for p, b in zip(cur, zb)]; c.append(mp.fsum(cur))
    d = [mp.mpc(1)]
    for j in range(1, k+1):
        d.append(-2*M*mp.fsum(q*c[q]*d[j-q] for q in range(1, j+1))/j)
    G = mp.fsum(abs(t)**2 for t in d[:k]); v = [mp.mpc(1)]+[-(d[k]/G)*mp.conj(d[k-j]) for j in range(1, k+1)]
    J = mp.fsum(b*abs(mp.polyval(v[::-1], t))**2 for t, b in zip(z, w))
    return 1+abs(d[k])**2/G, J, abs(mp.fsum(d[k-j]*v[j] for j in range(k+1)))


for k, M, s, a in ((300, mp.mpf(37)/10, .0676, .199), (600, mp.mpf(4), .1, .35)):
    x, w = nodes(k, s, a); c, J, chk = one_element(k, M, x, w)
    print("(1) K={%d}, M=%s, %d atoms: cost^2=%s < %s;  int|v|^2 dmubar=%s > (1+2M)^2=%s;  constraint %s" % (k, mp.nstr(M, 3), len(x), mp.nstr(c, 9), mp.nstr(1+4*M*M, 6), mp.nstr(J, 9), mp.nstr((1+2*M)**2, 6), mp.nstr(chk, 2)))

# (2)
pmul = lambda p, q: [sum(p[i]*q[n-i] for i in range(max(0, n-len(q)+1), min(n, len(p)-1)+1)) for n in range(len(p)+len(q)-1)]
der = lambda p: [i*p[i] for i in range(1, len(p))] or [Fr(0)]
def padd(*ps):
    return [sum((p[i] for p in ps if i < len(p)), Fr(0)) for i in range(max(map(len, ps)))]
lag = lambda m: [Fr((-1)**j*math.comb(m, j), math.factorial(j)) for j in range(m+1)]
for m in range(1, 26):
    L = lag(m); L2 = pmul(L, L); T, p = [Fr(0)], L2      # int_a^oo p(s)e^{-(s-a)}ds = sum of all derivatives of p at a
    while any(p):
        T = padd(T, p); p = der(p)
    D = der(L); F = padd([m*t for t in T], [-m*t for t in L2], [Fr(0)]+[-t for t in pmul(D, D)])
    lhs = padd(der(F), [-t for t in F]); rhs = pmul([Fr(1), Fr(-1)], pmul(D, D))
    assert not any(padd(lhs, [-t for t in rhs])) and F[0] == 0
print("(2) identity for m<=25: exact")

# (3), (4)
random.seed(7); worst = [mp.mpf(0)]*4
def setup(M, x, w, K):
    N = max(K); z = [mp.expjpi(2*t) for t in x]; c = [mp.fsum(b*mp.conj(t)**q for t, b in zip(z, w)) for q in range(N+1)]
    d = [mp.mpc(1)]
    for j in range(1, N+1):
        d.append(-2*M*mp.fsum(q*c[q]*d[j-q] for q in range(1, j+1))/j)
    phi = [mp.mpc(1)]
    for j in range(1, N+1):
        phi.append(-mp.fsum(d[q]*phi[j-q] for q in range(1, j+1)))
    C = lambda k: [mp.conj(d[k-i]) if i <= k else mp.mpc(0) for i in range(N+1)]
    ip = lambda f, g: mp.fsum(a*mp.conj(b) for a, b in zip(f, g)); e = []
    for k in [0]+sorted(K):
        f = C(k)
        for _ in range(2):
            for g in e:
                t = ip(f, g); f = [a-t*b for a, b in zip(f, g)]
        n = mp.sqrt(ip(f, f).real); e.append([a/n for a in f])
    al = [ip(phi, f) for f in e]; ev = [[mp.polyval(f[::-1], t) for t in z] for f in e]
    G = [[mp.fsum(b*mp.conj(p)*q for b, p, q in zip(w, ev[i], ev[m])) for m in range(len(e))] for i in range(len(e))]
    A = mp.matrix([[ip(C(l), C(k)) for l in [0]+sorted(K)] for k in [0]+sorted(K)]); rhs = mp.matrix(len(e), 1); rhs[0] = 1
    sol = mp.lu_solve(A, rhs)
    return al, G, sol[0].real, e
for _ in range(40):
    na = random.randint(1, 5); x = [mp.mpf(random.random()) for _ in range(na)]; w = [mp.mpf(random.random()) for _ in range(na)]; S = sum(w); w = [t/S for t in w]
    K = random.sample(range(1, 11), random.randint(1, 4)); M = mp.mpf(random.uniform(.1, 4)); h = mp.mpf(10)**-20
    al, G, c2, _e = setup(M, x, w, K); p = setup(M+h, x, w, K)[0]; m = setup(M-h, x, w, K)[0]
    worst[0] = max(worst[0], abs(mp.fsum(abs(t)**2 for t in al)-c2)/c2)
    for i in range(len(al)):
        worst[1] = max(worst[1], abs((p[i]-m[i])/(2*h)-(G[i][i]-1)*al[i]-2*mp.fsum(G[i][j]*al[j] for j in range(i))))
    e = setup(M, [mp.mpf(0)], [mp.mpf(1)], K)[3]; a = 2*M; q = []; ks = [0]+sorted(K)
    ipL = lambda f, g: mp.fsum(f[i]*g[j]*mp.gammainc(i+j+1, a)*mp.exp(a) for i in range(len(f)) for j in range(len(g)))
    for k in ks:
        f = [mp.mpf(t.numerator)/t.denominator for t in lag(k)]+[mp.mpf(0)]*(max(ks)-k)
        for _ in range(2):
            for g in q:
                t = ipL(f, g); f = [r-t*b for r, b in zip(f, g)]
        n = mp.sqrt(ipL(f, f)); q.append([r/n for r in f])
    for f, g in zip(e, q):
        worst[2] = max(worst[2], abs(abs(mp.polyval(f[::-1], 1))-abs(mp.polyval(g[::-1], a)))); worst[3] = max(worst[3], abs(mp.polyval(g[::-1], a)))
print("(3) cost^2 = sum|alpha|^2: error %s; flow: error %s;  (4) |e_i(1)|=|q_i(a)|: error %s, largest value %s" % tuple(mp.nstr(t, 3) for t in worst))
