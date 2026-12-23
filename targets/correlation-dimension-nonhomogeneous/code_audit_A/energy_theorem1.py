# Curated by Paata Ivanisvili
# Falsification test for Theorem 1 (evidence only): upper and lower values of
# C_nu(2*3^-n), nu = mu * S_lambda mu', compared with the lower bound (1083/3200)^n that follows from
# relation (5) of the text.  Independent discretization: atoms = left end points of stopped cylinders,
# convolution by direct summation over the atoms of mu' (no FFT), windows widened / narrowed by the
# total discretization error so that lo <= C_nu <= hi (up to floating point rounding).
import numpy as np, math, sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
delta = 3.0 ** -N
eps = 1 / 20


def atoms(maps, d):
    X, P = [], []
    stack = [(np.array([0.0]), np.array([1.0]), np.array([1.0]))]
    while stack:
        x, l, p = stack.pop()
        for (r, t, q) in maps:
            nx, nl, np_ = x + l * t, l * r, p * q
            m = nl <= d * (1 + 1e-9)
            if m.any(): X.append(nx[m]); P.append(np_[m])
            if (~m).any(): stack.append((nx[~m], nl[~m], np_[~m]))
    return np.concatenate(X), np.concatenate(P)


X, P = atoms([(1/3, 0, (1-eps)/2), (1/3, 2/3, (1-eps)/2), (1/4, 3/8, eps)], delta)
Y, Q = atoms([(1/3, 0, .5), (1/3, 2/3, .5)], delta)
print("atoms", X.size, Y.size, "mass", P.sum(), Q.sum())
g = delta / 4
for lam in (1.0, 1/3, math.sqrt(2)/2, 0.8137):
    size = int((1 + lam) / g) + 8
    a = np.bincount((X / g).astype(np.int64), weights=P, minlength=size).astype(float)
    m = np.zeros(size + 8)
    for y, q in zip(Y, Q):
        k = int(lam * y / g); m[k:k + size] += q * a[:size + 8 - k][:size]
    cum = np.concatenate([[0.0], np.cumsum(m)])
    err = 2 * g + delta * (1 + lam) + 2 * g          # position error of a pair difference (one sided, doubled)
    idx = np.arange(m.size); out = []
    for n in range(1, N - 1):
        r = 2 * 3.0 ** -n
        def C(rr):
            k = int(math.floor(rr / g))
            if k < 0: return 0.0
            hi = np.minimum(idx + k + 1, m.size); lo = np.maximum(idx - k, 0)
            return float(np.dot(m, cum[hi] - cum[lo]))
        out.append((n, C(r - err), C(r + err), (1083 / 3200) ** n))
    sl = [math.log((out[i][1] + out[i][2]) / (out[i + 1][1] + out[i + 1][2])) / math.log(3) for i in range(len(out) - 1)]
    print(f"lambda={lam:.4f}: slopes " + " ".join(f"{s:.3f}" for s in sl))
    if lam == 1.0:
        for n, lo, hi, b in out: print(f"   n={n}: {lo:.3e} <= C <= {hi:.3e};  proved lower bound {b:.3e};  consistent: {hi >= b}")
