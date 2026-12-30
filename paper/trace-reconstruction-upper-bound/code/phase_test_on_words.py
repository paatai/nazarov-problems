# Curated by Paata Ivanisvili
# Paper "An improved upper bound for worst-case trace reconstruction": Lemmas 3.2 and 4.1 together, on REAL pairs of words (n <= 10).
# Evidence only; the proofs in the paper do not use it. For finite E the proof of Lemma 4.1 gives the following explicit form. Let
# E = (int log(U/|F_2-F_1|) dmu + log 2)/1.002, so that int (g+h) dmu <= 1.002. Then (i) pairs and (ii) a witness exist as in Lemma 3.2,
# and the largest difference eps of the balanced products used in the chain satisfies  eps >= e^{-5.79 E} min(1/64, 1/(32 L)).
# F_1, F_2 are the windowed Fourier sums of a feature of order 1 or 2 for the two words. In half of the cases the second word is the
# reversal of the first one and the window is wide; then |F_1| = |F_2| everywhere for order 1, and |A(t)|^2 does not see the difference.
import itertools, math
import numpy as np
rng = np.random.default_rng(29)
Tp, rho, cp = 5.79, 2.12, 0.71
M = 2**13; tt = (np.arange(M) + .5) / M * 2 * np.pi - np.pi

def coeffs(word, k, z, d, sg):
    n = len(word); f = np.zeros(n + 1, complex)
    for q in itertools.combinations(range(1, n + 1), k):
        if all(word[i - 1] for i in q): f[q[-1]] += np.prod([z[h]**(q[h + 1] - q[h]) for h in range(k - 1)])
    return f[1:] * np.exp(-(np.arange(1, n + 1) - d)**2 / (2 * sg**2)), np.arange(1, n + 1) - d
def ev(c, l, t): return np.exp(1j * np.multiply.outer(t, l)) @ c

stat = dict(cases=0, nopair=0, nowit=0, fail=0); hi = -9; hi_info = None; hist = []
def test(x, y, k, z, sg, s1, om, beta):
    global hi, hi_info
    n = len(x); d = next(i for i in range(n) if x[i] != y[i]) + 1
    cx, l = coeffs(x, k, z, d, sg); cy, _ = coeffs(y, k, z, d, sg)
    U = max(1.0, np.abs(cx).sum(), np.abs(cy).sum())
    gq = lambda t: (lambda X, Y: (X, Y, np.maximum(abs(X), abs(Y)), abs(Y - X)))(ev(cx, l, t), ev(cy, l, t))
    X, Y, m, D = gq(tt)
    if D.max() < 1e-9 or m.max() < 1e-9: return
    r = math.exp(-s1); pk = (1 - r * r) / (1 + r * r - 2 * r * np.cos(tt - om)) / M
    E = ((np.log(U / np.maximum(D, 1e-300)) * pk).sum() + math.log(2)) / 1.002
    g = lambda m: np.minimum(50, np.log(U / np.maximum(m, 1e-300)) / E); q = lambda m, D: np.minimum(50, np.log(2 * m / np.maximum(D, 1e-300)) / E)
    G = (g(m) * pk).sum(); R = 2 * G / cp * (1 + 1e-6); stat['cases'] += 1
    lam = np.linspace(-rho * s1, rho * s1, 801); X, Y, m, D = gq(lam); gl, ql = g(m), q(m, D)
    marg = np.where(2 * gl <= Tp, Tp - R - np.maximum(gl, R) - ql, -9); i = int(marg.argmax())
    if marg[i] < 0: stat['nowit'] += 1; return
    la = lam[i]; b = beta * s1; J = max(1, math.ceil(abs(la) / b - 1e-12))
    A = lambda t: (complex(ev(cx, l, np.array([t]))[0]), complex(ev(cy, l, np.array([t]))[0]))
    ax, ay = A(la)
    if J == 1: prods = [abs(ay - ax)]
    else:
        prods = [abs(abs(ay)**2 - abs(ax)**2)]; prev = None
        L = min(math.pi, 250 * s1)
        for j in range(1, J):
            yj = la * j / J; t = tt[np.abs(tt) <= L]; tp = t - yj
            s = g(gq(t)[2]) + g(gq(tp)[2]); e = int(s.argmin())
            if s[e] > R: stat['nopair'] += 1; return
            (a1, a2), (b1, b2) = A(t[e]), A(tp[e]); cur = (a1 * np.conj(b1), a2 * np.conj(b2))
            prods += [abs(abs(a2)**2 - abs(a1)**2), abs(abs(b2)**2 - abs(b1)**2)]
            prods.append(abs(cur[1] - cur[0]) if prev is None else abs(cur[1] * np.conj(prev[1]) - cur[0] * np.conj(prev[0]))); prev = cur
        prods.append(abs(ay * np.conj(prev[1]) - ax * np.conj(prev[0])))
    eps = max(prods); bound = -Tp * E + math.log(min(1 / 64, 1 / (32 * J)))
    if math.log(max(eps, 1e-300)) < bound: stat['fail'] += 1
    cost = -math.log(max(eps, 1e-300)) / E; hist.append(cost)
    if E > 3 and cost > hi: hi = cost; hi_info = ("".join(map(str, x)), "".join(map(str, y)), k, round(s1, 4), round(om / s1, 2), round(float(E), 2), J)

for trial in range(1000):
    n = int(rng.integers(3, 11)); k = 1 if trial % 3 else 2; x = list(map(int, rng.integers(0, 2, n)))
    if trial % 2: y = x[::-1]; sg = 1e6
    else: y = list(map(int, rng.integers(0, 2, n))); sg = 10**rng.uniform(0.3, 2)
    if x == y or sum(x) < 1 or sum(y) < 1: continue
    z = [np.exp(-10**rng.uniform(-1.5, .3) + 1j * rng.uniform(-1, 1))] * (k - 1); s1 = 10**rng.uniform(-2.8, 0.3)
    test(x, y, k, z, sg, s1, rng.uniform(-2.0023, 2.0023) * s1, 10**rng.uniform(-1.5, -.3))
h = np.array(hist)
print("cases %d ; no pair found: %d ; no witness found: %d ; violations of the explicit form of Lemma 4.1: %d" % (stat['cases'], stat['nopair'], stat['nowit'], stat['fail']))
print("observed cost log(1/eps)/E: median %.2f, 99%% quantile %.2f, maximum for E > 3: %.2f at (x, y, k, s_1, omega/s_1, E, L) = %s" % (np.median(h), np.quantile(h, .99), hi, hi_info))
