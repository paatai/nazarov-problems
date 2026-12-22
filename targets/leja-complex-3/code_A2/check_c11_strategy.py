# Curated by Paata Ivanisvili
# Addendum check (evidence only), N162 constructor A2: the switching rule of Section 4 of constructor_A2.md on short C^{1,1}
# arcs that are not convex (curvature <= k, k * length <= 1/4), with E log Pi_N computed exactly, against log I_1 (exact DP).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KAP = 0.2; EPS = 1 / 3
C2 = (np.log(4) + KAP) / KAP + EPS ** 2 / (2 * KAP); C3 = 3 * C2 + 2

def arc(G=20001):
    """arc-length parametrized curve of length 1 with curvature in [-k, k], k = 1/4, sign changes (S-shapes)."""
    k = 0.25; s = np.linspace(0, 1, G); nb = rng.integers(2, 9); br = np.sort(rng.uniform(0, 1, nb))
    kap = k * np.where(rng.random(nb + 1) < .7, np.sign(rng.uniform(-1, 1, nb + 1)), rng.uniform(-1, 1, nb + 1))[np.searchsorted(br, s)]
    th = np.concatenate([[0], np.cumsum((kap[:-1] + kap[1:]) / 2 * np.diff(s))])
    z = np.concatenate([[0], np.cumsum(np.exp(1j * (th[:-1] + th[1:]) / 2) * np.diff(s))])
    return s, z, th

def log_I(x):
    q = len(x) - 1; cost = np.full(q + 1, np.inf); cost[q] = 0.0
    with np.errstate(divide='ignore'):
        for j in range(q - 1, -1, -1):
            c = cost[j + 1:] + np.log(np.abs(x[j + 1:] - x[j])); cost[j + 1:] = c; cost[j] = c.min()
        return cost[1:].min() - np.log(np.abs(x[0] - x[1:])).sum()

def scheme(w):
    q = len(w) - 1; t = w.real; lg = lambda v: np.log(np.maximum(np.abs(v), 1e-300))
    neg = [j for j in range(1, q) if t[j] < 0]; q1 = neg[-1] if neg else 0
    X = w[q]; E = -lg(X); EN = 0.0; worst = -np.inf
    for j in range(q - 1, q1, -1):
        E += lg(X - w[j]) - lg(w[j])
        if t[j] < np.exp(-KAP) * X.real: X = w[j]; EN += 1
    if q1 == 0: return E + lg(X), EN, worst
    Ym, Yp = w[q1], X; a, b = -t[q1], X.real; al = b / (a + b); E += lg(X - w[q1]) - lg(w[q1]); EN += al
    for j in range(q1 - 1, 0, -1):
        c = al * lg(Ym - w[j]) + (1 - al) * lg(Yp - w[j]) - lg(w[j]); E += c
        if 0 < t[j] < np.exp(-KAP) * b: Yp, b = w[j], t[j]; new = b / (a + b); EN += 1 - new; al = new
        elif -np.exp(-KAP) * a < t[j] < 0: Ym, a = w[j], -t[j]; new = b / (a + b); EN += new; al = new
        else: worst = max(worst, c)
    return E + al * lg(Ym) + (1 - al) * lg(Yp), EN, worst

if __name__ == '__main__':
    rows = []
    for tr in range(400):
        s, z, th = arc(); q = int(10 ** rng.uniform(0.3, 2.6)); i0 = rng.integers(len(s))
        idx = rng.integers(len(s), size=q)
        if tr % 3 == 0: idx = idx[np.argsort(-np.abs(s[idx] - s[i0]))]
        if tr % 5 == 0: idx[-1] = min(i0 + 1, len(s) - 1) if i0 + 1 < len(s) else i0 - 1
        idx = idx[idx != i0]
        if len(idx) < 1: continue
        x = np.concatenate([[z[i0]], z[idx]]); w = (x - x[0]) * np.exp(-1j * th[i0])        # tangent at x_0 = real axis
        if w[-1].real < 0: w = -np.conj(w)
        D = np.abs(w[1:]).max(); Dl = np.abs(w[1:-1]).min() if len(w) > 2 else D
        L = np.log(D / (Dl / np.sqrt(1 + EPS ** 2 / 4))); E, EN, worst = scheme(w); I = log_I(w)
        assert I <= E + 1e-9 and EN + 1 <= 2 + 15 * L + 1e-9 and E <= C3 * (1 + L) + 1e-9 and worst <= 1e-9, (I, E, EN, L, worst)
        rows.append((E / (1 + L), I / (1 + L), EN / (1 + L), worst))
    r = np.array(rows); fin = r[:, 3][np.isfinite(r[:, 3])]
    print('S-shaped C^{1,1} arcs, k*length = 1/4: %d configurations; max E log Pi_N/(1+L) = %.3f, max log I_1/(1+L) = %.3f, max E|N|/(1+L) = %.3f, max no-change cost = %.1e'
          % (len(r), r[:, 0].max(), r[:, 1].max(), r[:, 2].max(), fin.max() if len(fin) else -np.inf))
