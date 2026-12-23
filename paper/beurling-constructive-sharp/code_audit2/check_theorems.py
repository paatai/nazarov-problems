# Curated by Paata Ivanisvili
# Independent numerical tests of Lemma 2.1, Theorem 3, Theorem 1(b),(c) and Theorem 5 (evidence only, not proof).
import numpy as np
from math import log, exp, pi, sqrt, asin, sin, cos, acosh, cosh, floor, ceil
rng = np.random.default_rng(20261221)

# --- Lemma 2.1 on the extremal polynomial T_{2n}(sin(x/2)/sin(a/2)) for the arc |x|<=a ------------------
worst = -9e9
for n in (1, 2, 3, 5, 10, 40):
    for a in np.geomspace(1e-6, 3.1, 60):
        lhs = 2*n*acosh(1/sin(a/2)) - log(2) if 2*n*acosh(1/sin(a/2)) > 30 else log(cosh(2*n*acosh(1/sin(a/2))))
        worst = max(worst, lhs/(2*n) - log(45/(2*a)))
print('Lemma 2.1: max over tests of (log ratio)/(2n) - log(45/|E|) =', round(worst, 4), '(must be <= 0)')

# --- level sets of |P|, P = c * prod sin((x-z_j)/2), computed in the log domain ---------------------------
def grid(z):
    g = [np.linspace(-pi, pi, 40001)]
    for w in z:
        r = np.geomspace(1e-14, 1, 400)
        g += [w.real + r, w.real - r]
    x = np.concatenate(g); x = (x + pi) % (2*pi) - pi
    return np.unique(x)
def logP(x, z):
    s = np.zeros_like(x)
    for w in z:
        v = np.abs(np.sin((x - w)/2)); s += np.log(np.maximum(v, 1e-300))
    return s
def measure(x, L, lev):                       # measure of {L <= lev}, linear interpolation of L
    a, b = L[:-1], L[1:]; dx = np.diff(x)
    frac = np.where((a <= lev) & (b <= lev), 1.0, 0.0)
    m = (a <= lev) ^ (b <= lev)
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.where(m, np.abs((lev - np.where(a <= lev, a, b))/(b - a)), 0)
    return float(np.sum((frac + t)*dx))
def zeros_family(kind, n):
    if kind == 0: return [complex(pi, 0)]*(2*n)
    if kind == 1:                              # Chebyshev type on an arc |x|<=a
        a = rng.uniform(0.05, 3.0)
        return [complex(2*asin(sin(a/2)*cos((2*j+1)*pi/(4*n))), 0) for j in range(2*n)]
    if kind == 2:                              # random real zeros
        return [complex(u, 0) for u in rng.uniform(-pi, pi, 2*n)]
    if kind == 3:                              # clustered, partly complex zeros
        c = rng.uniform(-pi, pi, 3); k = rng.integers(0, 3, 2*n)
        return [complex(c[i] + rng.normal()*10.0**rng.uniform(-6, 0), abs(rng.normal())*10.0**rng.uniform(-6, 0)*rng.integers(0, 2)) for i in k]
bad_a = bad_b = na = nb = 0; tight = 9e9; tightb = 9e9
for trial in range(700):
    n = int(rng.choice([1, 2, 3, 5, 8, 13])); z = zeros_family(int(rng.integers(0, 4)), n)
    x = grid(z); L = logP(x, z); L = L - L.max()
    for _ in range(12):
        s = 5*10**rng.uniform(0, 1.6); Lam = s*10**rng.uniform(0, 1.3)
        ms, mL = measure(x, L, -s), measure(x, L, -Lam)
        for eps in (1.0, 0.5, 0.1):
            h = min(1, eps*s/(4*n)); p = (Lam-1)/((1+eps)*(s+2))
            if ms <= h/4 and mL > 1e-11:
                na += 1; gap = log(2*h) + p*log(2*ms/h) - log(mL)
                tight = min(tight, gap/max(1, p)); bad_a += gap < -1e-3
        h = min(1, s/(4*n)); p = (Lam-1)/(2*(s+2))
        if p >= 2 and mL > 1e-11:
            nb += 1; g = ms - mL - min(mL, h/32); tightb = min(tightb, g/max(ms, 1e-300)) ; bad_b += g < -1e-6*max(ms, 1e-9)
print('Theorem 3(a): tests', na, 'violations', bad_a, ' min (log rhs - log lhs)/max(1,p) =', round(tight, 4))
print('Theorem 3(b): tests', nb, 'violations', bad_b, ' min relative slack =', round(tightb, 4))

# --- Theorem 1(c) -----------------------------------------------------------------------------------------
for d in (1/13, 0.05, 1e-2, 1e-4, 1e-10, 1e-100):
    lam = 2*log(1/d); S = sum(min(lam, n)/n**2 for n in range(1, 200000)) + lam/200000
    print('Theorem 1(c): delta=%.3g  S(inf)=%.4f >= loglog(1/delta)=%.4f' % (d, S, log(log(1/d))), S >= log(log(1/d)), ' lambda>=5:', lam >= 5)

# --- Theorem 6 on f = (sin x + e^{-l} cos(n'x))/norm: two degrees n << n'; {|f|<=e^{-l'}} is computed at the zeros -----
def level_small(fun, dfun, t, x):             # sum of 2t/|f'| over simple zeros (t far below all other scales)
    v = fun(x); s = np.where(v[:-1]*v[1:] < 0)[0]; tot = 0.0
    for i in s:
        a, b = x[i], x[i+1]
        for _ in range(80):
            c = (a+b)/2
            if fun(np.array([a]))[0]*fun(np.array([c]))[0] <= 0: b = c
            else: a = c
        tot += 2*t/abs(dfun(np.array([(a+b)/2]))[0])
    return tot
rmin = 9e9
for n in (3, 5, 10):
    for ratio in (10, 30, 100):
        for l in (5.0, 1.5*n+1, 2.0*n):
            if l < 5 or l > 2*n: continue
            n1 = n*ratio
            F = lambda x: np.sin(x) + exp(-l)*np.cos(n1*x)
            D = lambda x: np.cos(x) - n1*exp(-l)*np.sin(n1*x)
            x = np.linspace(-pi, pi, 400*n1+1); nf = np.abs(F(x)).max()
            m = float(np.mean(np.abs(F(x)) <= nf*exp(-l)))*2*pi
            l1 = n1                            # beta = 1/1: beta n' <= l' <= 2n', and l' >= 8 l
            if l1 < 8*l: continue
            m1log = -log(level_small(F, D, 1.0, x)) + l1 - log(nf)
            if m < 0.9: rmin = min(rmin, m1log/(min(ratio, m**-0.5)*log(1/m)))
print("Theorem 6 on a two-frequency example: min of log(1/m')/(beta min(n'/n, m^{-1/2}) log(1/m)) =", round(rmin, 3), '(theorem: >= 1/4096)')
