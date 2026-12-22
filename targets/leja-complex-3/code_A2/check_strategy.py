# Curated by Paata Ivanisvili
# Check of the bookkeeping in the proof of Theorem A (N162, constructor A2); evidence only.
# For random points on polygonal convex arcs of turning <= arctan(1/6) it runs the random switching rule of Section 4
# (tau = 1), computes E log Pi_N exactly (the state sequence is deterministic), and checks
#   log I_1 <= E log Pi_N,   E|N|+1 <= 2 + 15 L,   E log Pi_N <= C_3 (1 + L),   L = log(D/Delta'),
# and that every no-change step costs <= 0 (Lemma 2(i)).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KAP, T = 0.2, 1 / 6
C2 = (np.log(4) + KAP) / KAP + T * T / (2 * KAP); C3 = 3 * C2 + 2; CT = np.sqrt(1 + T * T)

def arc(k):
    ang = np.sort(rng.uniform(0, np.arctan(T), k + 1)); L = 10 ** rng.uniform(-3, 0, k + 1); L /= L.sum()
    V = np.concatenate([[0], np.cumsum(L * np.exp(1j * ang))]); cum = np.concatenate([[0], np.cumsum(L)])
    def z(s):
        i = np.clip(np.searchsorted(cum, s, side='right') - 1, 0, k); return V[i] + (s - cum[i]) * np.exp(1j * ang[i])
    def supp(s):                                   # angle of a supporting line at z(s) (right derivative)
        i = min(int(np.searchsorted(cum, s, side='right')) - 1, k); return ang[max(i, 0)]
    return z, supp

def log_I(x):
    q = len(x) - 1; cost = np.full(q + 1, np.inf); cost[q] = 0.0
    for j in range(q - 1, -1, -1):
        with np.errstate(divide='ignore'):
            c = cost[j + 1:] + np.log(np.abs(x[j + 1:] - x[j]))
        cost[j + 1:] = c; cost[j] = c.min()
    return cost[1:].min() - np.log(np.abs(x[0] - x[1:])).sum()

def scheme(w):
    """w: points with w[0] = 0 in normal form (supporting line = real axis), Re w[q] > 0. Returns E log Pi_N, E|N|, max no-change cost."""
    q = len(w) - 1; t = w.real; lg = lambda v: np.log(np.maximum(np.abs(v), 1e-300))
    neg = [j for j in range(1, q) if t[j] < 0]; q1 = neg[-1] if neg else 0
    X = w[q]; E = -lg(X); EN = 0.0; worst = -np.inf
    for j in range(q - 1, q1, -1):
        E += lg(X - w[j]) - lg(w[j])
        if t[j] < np.exp(-KAP) * X.real: X = w[j]; EN += 1
    if q1 == 0: return E + lg(X), EN, worst
    Ym, Yp = w[q1], X; a, b = -t[q1], X.real; al = b / (a + b)
    E += lg(X - w[q1]) - lg(w[q1]); EN += al
    for j in range(q1 - 1, 0, -1):
        c = al * lg(Ym - w[j]) + (1 - al) * lg(Yp - w[j]) - lg(w[j]); E += c
        if 0 < t[j] < np.exp(-KAP) * b:
            Yp, b = w[j], t[j]; new = b / (a + b); EN += 1 - new; al = new
        elif -np.exp(-KAP) * a < t[j] < 0:
            Ym, a = w[j], -t[j]; new = b / (a + b); EN += new; al = new
        else:
            worst = max(worst, c)
    return E + al * lg(Ym) + (1 - al) * lg(Yp), EN, worst

if __name__ == '__main__':
    rows = []
    for tr in range(600):
        z, supp = arc(rng.integers(0, 7)); q = int(10 ** rng.uniform(0.3, 2.7)); s0 = rng.uniform(0, 1)
        d = rng.uniform(1e-4, 1, q) ** rng.uniform(1, 4); sg = np.where(rng.random(q) < 0.5, 1, -1)
        if tr % 3 == 0: d = np.sort(d)[::-1]
        s = np.clip(s0 + sg * d * np.where(sg > 0, 1 - s0, s0), 0, 1)
        if tr % 5 == 0: s[-1] = s0 + 1e-6 * (1 if s0 < 0.5 else -1)          # evaluation point very close to x_0
        x = z(np.concatenate([[s0], s])); w = (x - x[0]) * np.exp(-1j * supp(s0))
        if w[-1].real < 0: w = -np.conj(w)
        if np.abs(w[1:]).min() == 0: continue
        D = np.abs(w[1:]).max(); Dl = np.abs(w[1:-1]).min() if q > 1 else D
        L = np.log(D / (Dl / CT)); E, EN, worst = scheme(w); I = log_I(w)
        assert I <= E + 1e-9 and EN + 1 <= 2 + 15 * L + 1e-9 and E <= C3 * (1 + L) + 1e-9 and worst <= 1e-9, (I, E, EN, L, worst)
        rows.append((E / (1 + L), I / (1 + L), EN / (1 + L), worst))
    r = np.array(rows)
    print('configurations %d; max E log Pi_N/(1+L) = %.3f, max log I_1/(1+L) = %.3f, max E|N|/(1+L) = %.3f, max no-change cost = %.1e; bound C_3 = %.1f'
          % (len(r), r[:, 0].max(), r[:, 1].max(), r[:, 2].max(), r[:, 3][np.isfinite(r[:, 3])].max(), C3))
