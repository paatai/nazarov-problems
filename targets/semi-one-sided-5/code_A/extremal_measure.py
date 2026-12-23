# Curated by Paata Ivanisvili
# For a fixed head K (n = |K|) and mass M: maximize |alpha_n|^2 = cost(K)^2 - cost(K minus max K)^2 over measures of mass M on a grid of m points
# (exponentiated gradient, functional derivative 2(psi - |alpha_n|^2), psi = |v_n|^2 - |v_{n-1}|^2). At a maximizer psi = lambda = max psi on supp mu.
# Prints |alpha_n|, E_n(M), lambda, the bound |alpha_n|^2 + 2|alpha_n| sum_{m<n} |alpha_m| (and the same with E_m), and the largest atoms.
# Usage: extremal_measure.py K(comma separated) M m iterations seed
import sys, math
import numpy as np
from termwise import flow
from ode_test import Ecoef

def psi_on_grid(al, Qmat, m):
    # v_n, v_{n-1} on the grid; Qmat columns = coefficients of e_i
    n = len(al) - 1; N = Qmat.shape[0] - 1
    vn = Qmat @ al; vn1 = Qmat[:, :n] @ al[:n]
    Z = np.exp(2j * np.pi * np.outer(np.arange(m), np.arange(N + 1)) / m)
    return np.abs(Z @ vn) ** 2 - np.abs(Z @ vn1) ** 2

def setup(p, K, M, m):
    # uses the flow() of termwise.py with atoms at the grid points
    import termwise
    idx = np.nonzero(p > 1e-14)[0]; w = p[idx] / p[idx].sum(); x = idx / m
    N = K[-1]; mh = M * (w[None, :] * np.exp(-2j * np.pi * np.outer(np.arange(N + 1), x))).sum(1)
    d = termwise.delta_np(mh, N); phi = termwise.delta_np(-mh, N)
    C = np.zeros((N + 1, len(K) + 1), complex); C[0, 0] = 1
    for j, k in enumerate(K): C[:k + 1, j + 1] = np.conj(d[k::-1])
    q, r = np.linalg.qr(C); s = np.diag(r); q = q * (s / np.abs(s)); al = q.conj().T @ phi
    return al, q

if __name__ == "__main__":
    K = [int(t) for t in sys.argv[1].split(",")]; M = float(sys.argv[2]); m = int(sys.argv[3]); it = int(sys.argv[4]); seed = int(sys.argv[5])
    rng = np.random.default_rng(seed); n = len(K); best = None
    for start in range(4):
        p = rng.dirichlet(np.ones(m) * 0.05) if start else np.eye(m)[0] + 1e-3 * rng.dirichlet(np.ones(m)); p /= p.sum(); eta = 0.5; cur = None
        for t in range(it):
            al, q = setup(p, K, M, m); val = abs(al[n]) ** 2; psi = psi_on_grid(al, q, m)
            if cur is None or val > cur[0]: cur = (val, p.copy(), al.copy(), psi.copy())
            p = p * np.exp(eta * (psi - psi.max()) / max(1.0, np.abs(psi).max())); p /= p.sum()
        if best is None or cur[0] > best[0]: best = cur
    val, p, al, psi = best; an = math.sqrt(val); s = np.abs(al[:n]).sum(); E = Ecoef(M, n); lam = psi.max(); on = float((p * psi).sum())
    print("K=%s M=%g: |alpha_n| = %.6f, E_n = %.6f; lambda = %.6f (on support avg %.6f); bound with |alpha_m|: %.6f, with E_m: %.6f" % (
        K, M, an, E[n], lam, on, val + 2 * an * s, val + 2 * an * E[:n].sum()))
    top = np.argsort(-p)[:8]; print("   |alpha| = %s, E = %s; atoms (position, mass share): %s" % (np.round(np.abs(al), 4).tolist(), np.round(E, 4).tolist(), [(round(int(i) / m, 4), round(float(p[i]), 4)) for i in top if p[i] > 1e-3]))
