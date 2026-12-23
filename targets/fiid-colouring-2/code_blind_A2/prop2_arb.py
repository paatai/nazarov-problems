# Curated by Paata Ivanisvili
"""Rigorous check of Proposition 2 with ball arithmetic (Arb through python-flint, 80 bits; every operation returns a rigorous enclosure).

F(s) = (d/2) H(nu_s) - (d-1) H(mu_s),  E1 = log k + (d/2) log(1-1/k).
States of [k]^m are grouped by D; n_a = number of x with D(x) = a, M_ab = number of x' with D(x') = b and x'_i != x_i for all i, for a fixed x with D(x) = a
(checked by enumeration to depend on a only).  G_a = sum_b M_ab s^b, Z = sum_a n_a s^a G_a,
  H(nu) = sum_ab n_a M_ab eta(s^(a+b)/Z),   H(mu) = sum_a n_a eta(s^a G_a/Z),   eta(x) = -x log x.
Part 1: F(s) > E1/2 on [0,1] (F is extended to s = 0 by eta(0) = 0), by bisection of [0,1].
Part 2 (stronger than the statement): F(s) > E1 on (0,1].  On [s1,1] by bisection.  On (0,s1] by dF/dt > 0, t = log s, and F(0+) = E1:
  dF/dt = |t| Cov(D,psi) + (d-1) Cov(log G,psi),  psi = D + E[D'|x]   (covariances for mu_s; report, Lemma 2)."""
import itertools, sys, time
from flint import arb, ctx, fmpq
ctx.prec = 80

def counts(k, m):
    X = list(itertools.product(range(k), repeat=m)); D = {x: sum(x[i] != x[j] for i in range(m) for j in range(i + 1, m)) for x in X}
    lev = sorted(set(D.values())); n = {a: 0 for a in lev}; M = {}
    for x in X:
        a = D[x]; n[a] += 1; r = {b: 0 for b in lev}
        for y in X:
            if all(p != q for p, q in zip(x, y)): r[D[y]] += 1
        assert M.setdefault(a, r) == r
    return lev, n, M

def ball(lo, hi): return arb(lo).union(arb(hi))
INVE = (-arb(1)).exp()
def eta(x):                                                     # enclosure of {-u log u : u in x, u >= 0}, 0 allowed
    lo, hi = x.lower(), x.upper()
    e = lambda u: arb(0) if u <= 0 else -u * u.log()
    if lo < 0 or not lo > 0: lo = arb(0)
    if hi <= INVE.lower(): return e(lo).union(e(hi))            # increasing on [0,1/e]
    if lo >= INVE.upper(): return e(hi).union(e(lo))            # decreasing on [1/e, oo)
    return e(lo).union(e(hi)).union(INVE)
def pw(s, a): return s ** a if a else arb(1)

def F(d, lev, n, M, s):
    G = {a: sum((M[a][b] * pw(s, b) for b in lev), arb(0)) for a in lev}; Z = sum((n[a] * pw(s, a) * G[a] for a in lev), arb(0))
    Hn = sum((n[a] * M[a][b] * eta(pw(s, a + b) / Z) for a in lev for b in lev if M[a][b]), arb(0)); Hm = sum((n[a] * eta(pw(s, a) * G[a] / Z) for a in lev), arb(0))
    return arb(d) / 2 * Hn - (d - 1) * Hm

def dF(d, lev, n, M, s, tlo):
    """enclosure of (dF/dt)/s^2 (m = 3) or /s (m = 2) for s in the ball s = [s_lo, s_hi], using |t| >= tlo;  returns a lower bound"""
    c = lev[1]                                                  # smallest positive value of D
    G = {a: sum((M[a][b] * pw(s, b) for b in lev), arb(0)) for a in lev}
    # smallest power of s in G_a (it is positive only for D = 3, k = 3); G_a = s^v g_a
    v = {a: min(b for b in lev if M[a][b]) for a in lev}
    g = {a: sum((M[a][b] * pw(s, b - v[a]) for b in lev if M[a][b]), arb(0)) for a in lev}
    Z = sum((n[a] * pw(s, a) * G[a] for a in lev), arb(0))
    e = {a: sum((b * M[a][b] * pw(s, b - v[a]) for b in lev if M[a][b]), arb(0)) / g[a] for a in lev}
    psi = {a: a + e[a] for a in lev}; q = {a: n[a] * pw(s, a + v[a] - c) * g[a] / Z for a in lev if a}     # P(D = a)/s^c for a > 0
    p = {a: q[a] * pw(s, c) for a in q}
    # Cov(f,psi) with f_0 subtracted: sum_a p_a f_a psi~_a - (sum p f)(sum p psi~),  f_a, psi~_a relative to a = 0
    P = {a: psi[a] - psi[0] for a in q}; mP = sum((p[a] * P[a] for a in q), arb(0))
    cov = lambda f: sum((q[a] * f[a] * (P[a] - mP) for a in q), arb(0))
    C1 = cov({a: arb(a) for a in q})
    # log G_a - log G_0 = -v_a |t| + log g_a - log g_0
    C2 = cov({a: (g[a] / g[0]).log() for a in q}); C3 = cov({a: arb(-v[a]) for a in q})
    K = C1 + (d - 1) * C3                                       # coefficient of |t|
    if not K > 0: return arb(-1)
    return tlo * K.lower() + (d - 1) * C2

def run(d, k, m):
    lev, n, M = counts(k, m); E1 = arb(k).log() + arb(d) / 2 * (1 - arb(1) / k).log(); assert E1 > 0
    out = []
    for name, target, lo in (('F > E1/2 on [0,1]', E1 / 2, 0), ('F > E1 on [s1,1]', E1, None)):
        s1 = fmpq(1, 64) if lo is None else fmpq(0)
        st = [(s1, fmpq(1))]; N = 0; worst = None
        while st:
            a, b = st.pop(); s = ball(arb(a), arb(b)); f = F(d, lev, n, M, s) - target; N += 1
            if f > 0:
                w = f.lower(); worst = w if worst is None or w < worst else worst; continue
            if N > 400000 or b - a < fmpq(1, 2 ** 40): return out + [(name, False, N, float(a.p) / float(a.q))]
            c = (a + b) / 2; st += [(a, c), (c, b)]
        out.append((name, True, N, float(worst)))
    # derivative on (0, s1]: dyadic intervals [2^-j-1, 2^-j], split further if needed; the last one is (0, 2^-J]
    s1 = fmpq(1, 64); ok = True; N = 0; st = [(s1 / 2 ** (j + 1), s1 / 2 ** j) for j in range(12)] + [(fmpq(0), s1 / 2 ** 12)]
    while st and ok:
        a, b = st.pop(); N += 1; tlo = (-(arb(b).log())).lower(); r = dF(d, lev, n, M, ball(arb(a), arb(b)), tlo)
        if r > 0: continue
        if N > 100000 or b - a < fmpq(1, 2 ** 60): ok = False
        c = (a + b) / 2; st += [(a, c), (c, b)]
    out.append(('dF/dt > 0 on (0,s1]', ok, N, None)); return out + [('E1', float(E1.mid()), float(E1.rad()))]

if __name__ == '__main__':
    good = True
    for d, k in ((5, 3), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5)):
        for m in (2, 3):
            t0 = time.time(); r = run(d, k, m); good &= all(x[1] for x in r[:3]) and len(r) == 4
            print('(d,k) = (%d,%d), m = %d: E1 = %.9f;  ' % (d, k, m, r[-1][1]) + ';  '.join('%s: %s (%d intervals%s)' % (x[0], x[1], x[2], '' if x[3] is None else ', smallest certified margin %.2e' % x[3]) for x in r[:-1]) + '   %.1fs' % (time.time() - t0), flush=True)
    print('all rigorous checks passed:', good)
