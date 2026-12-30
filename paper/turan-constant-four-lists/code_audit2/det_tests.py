# Curated by Paata Ivanisvili
# Tests of Theorem 2.1, Lemma 3.1, Propositions 2.3, 3.2 and 8.2 (evidence, not a proof). Own code, 40 digits.
import mpmath as mp, random, sys
mp.mp.dps = 40
R = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def pmul(a, b):
    c = [mp.mpc(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return c
padd = lambda a, b: [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(max(len(a), len(b)))]
pder = lambda a: [i*a[i] for i in range(1, len(a))] or [mp.mpc(0)]
pval = lambda a, z: mp.polyval(a[::-1], z)
def fromroots(rs):
    p = [mp.mpc(1)]
    for r in rs: p = pmul(p, [-r, mp.mpc(1)])
    return p
class Space:
    """span of P_j e^{i mu_j z}; row(l, z) = l-th derivatives; zeros t_s of the Wronskian, normalized basis"""
    def __init__(s, mu, P, trig=True):
        s.k, s.mu, s.trig = len(mu), mu, trig
        s.D = [[p] for p in P]
        for j in range(s.k):
            for l in range(1, 2*s.k): s.D[j].append(padd(pder(s.D[j][-1]), [1j*mu[j]*c for c in s.D[j][-1]]) if trig else pder(s.D[j][-1]))
        g = s.pdet([[s.D[j][l] for j in range(s.k)] for l in range(s.k)])
        while len(g) > 1 and abs(g[-1]) < mp.mpf(10)**-25*max(abs(c) for c in g): g.pop()
        s.C = g[-1]; z0 = 0
        while abs(g[z0]) < mp.mpf(10)**-25*max(abs(c) for c in g): z0 += 1  # zero at 0 with multiplicity z0
        h = g[z0:]; s.t = [mp.mpc(0)]*z0+(mp.polyroots([c/s.C for c in h[::-1]], maxsteps=300, extraprec=300) if len(h) > 1 else [])
    def pdet(s, M):
        if len(M) == 1: return M[0][0]
        r = [mp.mpc(0)]
        for j in range(len(M)):
            m = [row[:j]+row[j+1:] for row in M[1:]]
            r = padd(r, [(-1)**j*c for c in pmul(M[0][j], s.pdet(m))])
        return r
    def row(s, l, z): return [pval(s.D[j][l], z)*(mp.expj(s.mu[j]*z) if s.trig else 1) for j in range(s.k)]
def det(rows): return mp.det(mp.matrix(rows))
def sf(k): return mp.fprod(mp.factorial(i) for i in range(k))
def vdm(x): return mp.fprod(x[j]-x[i] for i in range(len(x)) for j in range(i+1, len(x)))
def rat21(V, x):  # Theorem 2.1 / Proposition 2.3
    return abs(det([V.row(0, a) for a in x])/V.C)*sf(V.k)/(abs(vdm(x))*mp.fprod(max(abs(a-t) for a in x) for t in V.t))
def cn(s=1): return mp.mpc(R.gauss(0, s), R.gauss(0, s))
def space(k, dmax, spread, real=False, repeat=False):
    mu = sorted(R.uniform(-spread, spread) for _ in range(k))
    P = []
    for j in range(k):
        d = R.randint(0, dmax); rs = [mp.mpf(R.uniform(-1.5, 1.5)) if real or R.random() < .5 else cn() for _ in range(d)]
        if repeat and rs: rs = [rs[0]]*d
        P.append(fromroots(rs))
    return Space([mp.mpf(m) for m in mu], P)
best = {}
def rec(name, v):
    if v > best.get(name, 0): best[name] = v
N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
def one():
    k = R.choice([2, 2, 3, 3, 4]); V = space(k, 3 if k < 4 else 2, 10**R.uniform(-2, 1.3), real=R.random() < .5, repeat=R.random() < .2)
    x = [mp.mpf(R.uniform(-1, 1)) for _ in range(k)]; cur = rat21(V, x); step = 0.3
    for _ in range(40):  # climb
        y = [a+R.gauss(0, step) for a in x]; v = rat21(V, y)
        if v > cur: x, cur = y, v
        else: step *= 0.93
    rec('Thm 2.1, k=%d' % k, cur)
    a, b = mp.mpf(R.uniform(-1, 1)), mp.mpf(R.uniform(-1, 1)); be = abs(b-a)
    W = [V.row(l, a) for l in range(k)]; fb = V.row(0, b); m = [max(abs(a-t), abs(b-t)) for t in V.t]
    L = max(abs(u) for u in V.mu)+mp.fsum(1/q for q in m)+(k-1)/be
    for l in range(k):
        D = det([fb if j == l else W[j] for j in range(k)])/V.C
        rec('Lemma 3.1', mp.factorial(l)*mp.factorial(k-1-l)*abs(D)/(be**(k-1)*L**(k-1-l)*mp.fprod(m)))
    rho = mp.mpf(10)**R.uniform(-1.5, 0); c = [cn() for _ in range(k)]; q = lambda z: mp.fsum(u*v for u, v in zip(c, V.row(0, z)))
    if be <= 1 and min([abs(a-t) for t in V.t] or [1]) > 1e-8:
        nu = k+sum(len(p[0])-1 for p in V.D); S = 2*max(abs(u) for u in V.mu)
        Mx = max(abs(q(a+rho*mp.expj(2*mp.pi*j/48))) for j in range(48))
        rec('Prop 3.2', abs(q(b))/(Mx*(mp.e*(S+4*nu)/((k-1)*rho))**(k-1)*mp.fprod(max(1, abs(b-t)/abs(a-t)) for t in V.t)))
    # polynomials and complex points (Proposition 2.3)
    ex = sorted(R.sample(range(0, 7), k)); F = []
    for e in ex: F.append([cn() for _ in range(e)]+[mp.mpc(1)])
    U = Space([mp.mpf(0)]*k, F, trig=False); z = [cn() for _ in range(k)]; cur = rat21(U, z); step = .4
    for _ in range(40):
        y = [a+cn(step) for a in z]; v = rat21(U, y)
        if v > cur: z, cur = y, v
        else: step *= .93
    rec('Prop 2.3, k=%d' % k, cur)
    # blocks (Proposition 8.2)
    st, F = 0, []
    for j in range(k):
        st += R.randint(0, 3) if j else 0; ln = R.randint(1, 4); F.append([mp.mpc(0)]*st+[cn() for _ in range(ln)]); st += ln+1
    U = Space([mp.mpf(0)]*k, F, trig=False); nz = [t for t in U.t if abs(t) > 1e-12]; N0 = len(U.t)-len(nz)
    th = R.uniform(0, 6.28); al = mp.expj(th); eps = 1/(8*(N0+mp.fsum(1/abs(al-t) for t in nz))); bt = mp.expj(R.uniform(0, 6.28))
    w = [mp.expj(th+eps*(2*mp.mpf(j)/(k-1)-1)*R.uniform(.5, .99)) for j in range(k)]; P = lambda y: mp.fsum(pval(f, y) for f in F)
    rhs = mp.mpf('1.81')*max(abs(P(y)) for y in w)*mp.fsum(mp.fprod(abs(bt-w[j])/abs(w[l]-w[j]) for j in range(k) if j != l) for l in range(k))
    rec('Prop 8.2', abs(P(bt))/(rhs*mp.fprod(max(1, abs(bt-t)/abs(al-t)) for t in nz)))
skipped = 0
for it in range(N):
    try: one()
    except mp.NoConvergence: skipped += 1
print('spaces:', N, ' skipped (roots did not converge):', skipped)
for n in sorted(best): print('%-18s largest quotient = %s, minus 1 = %s' % (n, mp.nstr(best[n], 12), mp.nstr(best[n]-1, 3)))
