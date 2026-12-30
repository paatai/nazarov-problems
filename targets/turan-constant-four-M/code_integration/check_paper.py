# Curated by Paata Ivanisvili
# Tests of the printed inequalities of paper/turan-constant-four-lists: (2.2) Theorem 2.1, Lemma 3.1, Proposition 3.2, Proposition 8.2.
# Random data, 60 digits; the largest quotient (left side)/(right side) must not exceed 1.  Evidence only, no proof uses it.
import random
from mpmath import mp, mpf, mpc, matrix, polyroots, factorial, exp, pi, fabs
det = mp.det
mp.dps = 60
rnd = random.Random(7)
def rc(s=1): return mpc(rnd.gauss(0, s), rnd.gauss(0, s))
def pmul(a, b):
    r = [mpc(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]
def pder(a): return [i*a[i] for i in range(1, len(a))] or [mpc(0)]
def pev(a, z):
    r = mpc(0)
    for c in reversed(a): r = r*z+c
    return r
def pdet(M):                                   # determinant of a matrix of polynomials (coefficient lists)
    if len(M) == 1: return M[0][0]
    r = [mpc(0)]
    for j in range(len(M)):
        m = pdet([row[:j]+row[j+1:] for row in M[1:]]); t = pmul(M[0][j], m); r = padd(r, t if j % 2 == 0 else [-x for x in t])
    return r
def space(k, degs, mus):                        # f_j = P_j e^{i mu_j z}; rows D^l; returns derivative polynomials and the Wronskian
    P = [[rc() for _ in range(d+1)] for d in degs]
    D = [P]
    for l in range(1, k): D.append([padd(pder(q), [1j*mu*c for c in q]) for q, mu in zip(D[-1], mus)])
    w = pdet([[D[l][j] for j in range(k)] for l in range(k)])
    w = w[:sum(degs)+1]; c = w[-1]
    ts = polyroots([x/c for x in reversed(w)], maxsteps=500, extraprec=400) if len(w) > 1 else []
    return D, c, ts
def fval(D, l, j, mu, x): return pev(D[l][j], x)*exp(1j*mu*x)
big = {'W': 0, 'J': 0, 'P': 0, 'N': 0}
for trial in range(1500):
    k = rnd.choice([2, 2, 3, 4]); degs = [rnd.randint(0, 3 if k < 4 else 2) for _ in range(k)]
    sc = 10**rnd.uniform(-1, 1.3); mus = sorted(mpf(rnd.uniform(-sc, sc)) for _ in range(k))
    D, c, ts = space(k, degs, mus)
    xs = [mpf(rnd.uniform(0, 1)) for _ in range(k)]
    A = matrix(k, k)
    for i in range(k):
        for j in range(k): A[i, j] = fval(D, 0, j, mus[j], xs[i])
    V = mpf(1); F = mpf(1)
    for i in range(k):
        F *= factorial(i)
        for j in range(i): V *= fabs(xs[i]-xs[j])
    R = V/F*fabs(c)
    for t in ts: R *= max(fabs(x-t) for x in xs)
    big['W'] = max(big['W'], fabs(det(A))/R)
    a, b = mpf(rnd.uniform(0, 1)), mpf(rnd.uniform(0, 1)); be = fabs(b-a)
    ms = [max(fabs(a-t), fabs(b-t)) for t in ts]; L = max(fabs(m) for m in mus)+sum(1/m for m in ms)+(k-1)/be
    pm = mpf(1)
    for m in ms: pm *= m
    for l in range(k):
        for i in range(k):
            for j in range(k): A[i, j] = fval(D, 0, j, mus[j], b) if i == l else fval(D, i, j, mus[j], a)
        big['J'] = max(big['J'], factorial(l)*factorial(k-1-l)*fabs(det(A)/c)/(be**(k-1)*L**(k-1-l)*pm))
    S = 2*max(fabs(m) for m in mus); nu = k+sum(degs); rho = mpf(rnd.choice([1, .5, .25, .05]))
    q = lambda z: sum(fval(D, 0, j, mus[j], z) for j in range(k))
    mx = max(fabs(q(a+rho*exp(2j*pi*s/64))) for s in range(64))
    pr = mpf(1)
    for t in ts: pr *= max(1, fabs(b-t)/fabs(a-t))
    big['P'] = max(big['P'], fabs(q(b))/(mx*(exp(1)*(S+4*nu)/((k-1)*rho))**(k-1)*pr))
# Proposition 8.2: polynomials with k blocks of coefficients, points on the unit circle
for trial in range(1500):
    k = rnd.choice([2, 2, 3]); e = 0; F = []
    for j in range(k):
        n = rnd.randint(1, 4); F.append([mpc(0)]*e+[rc() for _ in range(n)]); e += n+rnd.randint(1, 6)
    D = [F]
    for l in range(1, k): D.append([pder(q) for q in D[-1]])
    w = pdet([[D[l][j] for j in range(k)] for l in range(k)])
    while fabs(w[-1]) < mpf(10)**-45: w.pop()
    N0 = 0
    while fabs(w[N0]) < mpf(10)**-45: N0 += 1
    w = w[N0:]; ts = polyroots([x/w[-1] for x in reversed(w)], maxsteps=500, extraprec=400) if len(w) > 1 else []
    al = exp(2j*pi*rnd.random()); be = exp(2j*pi*rnd.random())
    eps = 1/(8*(N0+sum(1/fabs(al-t) for t in ts))) if (N0 or ts) else mpf('.1')
    ws = [al*exp(1j*eps*(mpf(2*l)/(k-1)-1)*mpf(rnd.uniform(.3, 1))) for l in range(k)]
    P = lambda z: sum(pev(f, z) for f in F)
    s = mpf(0)
    for l in range(k):
        t = mpf(1)
        for j in range(k):
            if j != l: t *= fabs(be-ws[j])/fabs(ws[l]-ws[j])
        s += t
    pr = mpf(1)
    for t in ts: pr *= max(1, fabs(be-t)/fabs(al-t))
    big['N'] = max(big['N'], fabs(P(be))/(max(fabs(P(z)) for z in ws)*s*pr))
for n, t in (('W', 'Theorem 2.1'), ('J', 'Lemma 3.1'), ('P', 'Proposition 3.2'), ('N', 'Proposition 8.2 (constant 1.81 not divided out)')): print(t, 'largest quotient', mp.nstr(big[n], 10))
