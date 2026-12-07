"""Winding certificates, well-scaled version.

p in V = span{e^{i lambda_k z}} is parametrised by its first n scaled Taylor coefficients
y_j = b_j = a_j r^j (j < n); higher ones b_m (m >= n) are linear in y via x^m mod Q(x), Q = prod (x - lambda_k):
   mom_m = sum_j G[m,j] mom_j,  G[m,j] = coeff of x^j in (x^m mod Q),   b_m = i^m mom_m r^m / m!.
Certificate of N zeros in |z| < r:  Re( p(r e^{ith}) e^{-iN th} ) > 0 for all th.
LP: max t s.t. Re(sum_m b_m e^{i(m-N)th_s}) >= t, sum_m |b_m| <= 1.  Fine-grid a posteriori check.
"""
import numpy as np
import cvxpy as cp
import mpmath as mp

mp.mp.dps = 60


def tail_matrix(L, r, Mmax):
    """T (Mmax+1) x n complex (double) with b = T @ y, y = (b_0..b_{n-1})."""
    n = len(L)
    Lm = [mp.mpc(complex(l)) for l in L]
    # Q coefficients q[0..n], monic
    q = [mp.mpc(1)]
    for l in Lm:
        new = [mp.mpc(0)] * (len(q) + 1)
        for i, c in enumerate(q):
            new[i] += -l * c
            new[i + 1] += c
        q = new
    # remainder vectors R_m (length n) of x^m mod Q
    R = []
    for m in range(Mmax + 1):
        if m < n:
            v = [mp.mpc(0)] * n
            v[m] = mp.mpc(1)
        else:
            prev = R[-1]
            lead = prev[n - 1]
            v = [mp.mpc(0)] + prev[:n - 1]
            for i in range(n):
                v[i] -= lead * q[i]
        R.append(v)
    rr = mp.mpf(r)
    T = np.zeros((Mmax + 1, n), dtype=complex)
    for m in range(Mmax + 1):
        fm = (mp.mpc(0, 1) ** m) * rr ** m / mp.factorial(m)
        for j in range(n):
            # b_m = f_m * mom_m = f_m * sum_j R[m][j] mom_j,  mom_j = b_j / f_j
            fj = (mp.mpc(0, 1) ** j) * rr ** j / mp.factorial(j)
            T[m, j] = complex(fm * R[m][j] / fj)
    return T


def winding_lp(L, r, N, S=2048, Mmax=None, T=None):
    n = len(L)
    if Mmax is None:
        Mmax = int(max(N + 40, 3 * np.e * r + 40))
    if T is None:
        T = tail_matrix(L, r, Mmax)
    th = 2 * np.pi * np.arange(S) / S
    E = np.exp(1j * np.outer(th, np.arange(Mmax + 1) - N))
    G = E @ T
    yr, yi = cp.Variable(n), cp.Variable(n)
    t = cp.Variable()
    re = G.real @ yr - G.imag @ yi
    br = T.real @ yr - T.imag @ yi
    bi = T.real @ yi + T.imag @ yr
    cons = [re >= t, cp.sum(cp.norm(cp.vstack([br, bi]), axis=0)) <= 1]
    prob = cp.Problem(cp.Maximize(t), cons)
    try:
        prob.solve(solver="CLARABEL")
    except Exception:
        return None, None, None
    if prob.value is None:
        return None, None, None
    y = yr.value + 1j * yi.value
    b = T @ y
    S2 = 32 * S
    th2 = 2 * np.pi * np.arange(S2) / S2
    vals = np.real(np.exp(1j * np.outer(th2, np.arange(Mmax + 1) - N)) @ b)
    deriv = np.sum(np.abs(np.arange(Mmax + 1) - N) * np.abs(b))
    margin = vals.min() - deriv * np.pi / S2
    return prob.value, margin, b


def max_N(L, r, extra=30, S=2048):
    n = len(L)
    Mmax = int(max(n - 1 + extra + 40, 3 * np.e * r + 40))
    T = tail_matrix(L, r, Mmax)
    best = None
    for N in range(n - 1, n + extra):
        t, margin, b = winding_lp(L, r, N, S=S, Mmax=Mmax, T=T)
        if t is None or margin is None or margin <= 0:
            break
        best = (N, t, margin)
    return best


def disc_grid(n_target):
    h = np.sqrt(np.pi / n_target)
    k = int(np.ceil(1 / h))
    pts = [h * (a + 1j * b) for a in range(-k, k + 1) for b in range(-k, k + 1)]
    return np.array([p for p in pts if abs(p) <= 1])


if __name__ == "__main__":
    import sys
    specs = []
    for nt in [9, 16, 25, 36, 49, 64]:
        specs.append(("disc-grid", disc_grid(nt)))
    for n in [9, 16, 25, 36, 49]:
        specs.append(("real", np.linspace(-1, 1, n) + 0j))
    for n in [9, 16, 25, 36, 49]:
        specs.append(("circle", np.exp(2j * np.pi * np.arange(n) / n)))
    rng = np.random.default_rng(2)
    for n in [16, 36]:
        z = rng.uniform(-1, 1, 4 * n) + 1j * rng.uniform(-1, 1, 4 * n)
        z = z[np.abs(z) <= 1][:n]
        specs.append(("random", z))
    for name, L in specs:
        n = len(L)
        out = []
        for r in [0.5, 1.0, 2.0, 3.0, 5.0]:
            res = max_N(L, r)
            out.append((r, None if res is None else res[0] - (n - 1)))
        print(name, n, "certified excess K at r:", out)
        sys.stdout.flush()
