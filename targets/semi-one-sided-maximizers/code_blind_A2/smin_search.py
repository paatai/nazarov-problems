# Curated by Paata Ivanisvili
# Search for measures that violate (S-min): min_{supp mu} |v_{mu,K}|^2 <= Psi_n(||v||^2), n = |K|. (double precision)
import numpy as np
from scipy.optimize import minimize, brentq
rng = np.random.default_rng(5)

def minimizer(t, m, K):
    ks = [0] + list(K); N = ks[-1]; q = np.arange(N + 1)
    mom = np.exp(-1j * np.outer(q, t)) @ m
    d = np.zeros(N + 1, complex); d[0] = 1
    for k in range(1, N + 1):
        d[k] = -2 * sum(l * mom[l] * d[k - l] for l in range(1, k + 1)) / k
    C = np.zeros((len(ks), N + 1), complex)
    for r, k in enumerate(ks): C[r, :k + 1] = np.conj(d[k::-1])
    e = np.zeros(len(ks)); e[0] = 1
    a = np.linalg.solve((C @ C.conj().T).T, e); v = a @ C
    return v, float(np.sum(abs(v) ** 2))

def Es(t, n):
    E = [1.0]
    for k in range(1, n + 1): E.append(2 * t * sum(l * E[k - l] for l in range(1, k + 1)) / k)
    return np.array(E)
def Psi(s, n):
    if s <= 1: return 1.0
    f = lambda t: np.sum(Es(t, n) ** 2) - s
    hi = 1.0
    while f(hi) < 0: hi *= 2
    t = brentq(f, 0, hi, xtol=1e-15, rtol=1e-14)
    return np.sum(Es(t, n)) ** 2

def ratio(t, m, K):
    """min over the atoms of |v|^2 / Psi_n(||v||^2)"""
    v, c = minimizer(t, m, K)
    val = abs(np.exp(1j * np.outer(t, np.arange(len(v)))) @ v) ** 2
    return val.min() / Psi(c, len(K)), val, c

if __name__ == "__main__":
    import sys
    K = [int(a) for a in sys.argv[1].split(",")]
    # one atom
    best = max((ratio(np.array([0.0]), np.array([M]), K)[0], M) for M in np.geomspace(0.01, 60, 400))
    print("K", K, "one atom: largest ratio %.6f at M=%.4f" % best, flush=True)
    for na in (2, 3, 4):
        def unpack(x): return np.concatenate([[0.0], x[:na - 1]]), np.exp(np.clip(x[na - 1:], -12, 4.5))
        f = lambda x: -ratio(*unpack(x), K)[0]
        cand = []
        for _ in range(3000 if na < 4 else 4000):
            x = np.concatenate([rng.uniform(0, 2 * np.pi, na - 1), rng.uniform(-3, 3, na)]); cand.append((f(x), tuple(x)))
        cand.sort(); out = None
        for val, x in cand[:25]:
            r = minimize(f, x, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-7, fatol=1e-11))
            r = minimize(f, r.x, method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-8, fatol=1e-12))
            if out is None or r.fun < out.fun: out = r
        t, m = unpack(out.x); R, val, c = ratio(t, m, K)
        print(f"{na} atoms: largest ratio found {R:.6f}; angles/2pi {np.round(np.mod(t/2/np.pi,1),5)}, masses {np.round(m,5)}, |v|^2 {np.round(val,4)}, ||v||^2={c:.5f}", flush=True)
