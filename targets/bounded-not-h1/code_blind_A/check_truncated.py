"""Curated by Paata Ivanisvili

Sanity check for the blind reconstruction A. It is NOT part of any proof.

Truncated model of (Ax)' = -x + B(x,x): modes a_i = 2^-i and a_j = -2^-j (i,j = 0..N-1),
B(x,y) = U[(Vx)*(Wy)] with random orthogonal U, V, W, so |B(x,y)| <= |x||y| for every N.
The fixed point x = T(kappa) + S(B(x,x)) of Section 3 is iterated, with
    S f = e^{-t/a} f(0) + (1/a) int_0^t e^{-(t-u)/a} f(u) du      (a > 0),
    S f = (1/|a|) int_t^oo e^{-(u-t)/|a|} f(u) du                   (a < 0),
on a logarithmic grid, exactly for piecewise linear f.

Expected: with kappa_i = eps 2^{-i/2} the sup norm and int t^{2 alpha}|x'|^2 stay bounded in N,
while int_0^1 |x'|^2 grows like eps^2 N / 2; with kappa_i = eps 2^{-i/2}/(1+i) all three stay bounded.
"""
import numpy as np


def solve(N, eps, alpha, seed, strength, damp=False, linear=0.0, ppo=24, tol=1e-12):
    rng = np.random.default_rng(seed)
    orth = lambda n: np.linalg.qr(rng.standard_normal((n, n)))[0]
    d = 2 * N
    a = np.concatenate([2.0 ** -np.arange(N), -(2.0 ** -np.arange(N))])
    U, V, W, L = orth(d), orth(d), orth(d), orth(d)
    G = lambda X: strength * ((X @ V.T) * (X @ W.T)) @ U.T + linear * X @ L.T   # rows = times
    octs = N + 6 + 5
    t = np.concatenate([[0.0], 2.0 ** (np.linspace(-(N + 6), 5, octs * ppo + 1))])
    h = np.diff(t)
    kappa = np.zeros(d)
    kappa[:N] = eps * 2.0 ** (-0.5 * np.arange(N))
    if damp:
        kappa[:N] /= 1.0 + np.arange(N)
    pos = a > 0
    b = np.abs(a)
    z = h[:, None] / b[None, :]
    E = np.exp(-z)
    phi = -np.expm1(-z) / z
    T = np.where(pos, np.exp(-t[:, None] / b), 0.0)

    def S(F):
        out = np.zeros_like(F)
        for n in range(len(h)):
            f0, f1 = F[n, pos], F[n + 1, pos]
            e, p = E[n, pos], phi[n, pos]
            out[n + 1, pos] = e * out[n, pos] + f0 * (1 - e) + (f1 - f0) * (1 - p)
        neg = ~pos
        out[-1, neg] = F[-1, neg]
        for n in range(len(h) - 1, -1, -1):
            f0, f1 = F[n, neg], F[n + 1, neg]
            e, p = E[n, neg], phi[n, neg]
            out[n, neg] = e * out[n + 1, neg] + f0 * (1 - e) + (f1 - f0) * (p - e)
        out[:, pos] += T[:, pos] * F[0, pos]
        return out

    X = T * kappa
    for it in range(400):
        Y = T * kappa + S(G(X))
        err = np.abs(Y - X).max()
        X = Y
        if err < tol:
            break
    Xp = (G(X) - X) / a
    v2 = (Xp ** 2).sum(1)
    trap = lambda y, m: np.sum(0.5 * (y[1:] + y[:-1])[m] * h[m])
    upto1 = t[1:] <= 1.0
    everything = np.ones_like(h, bool)
    sup = np.sqrt((X ** 2).sum(1)).max()
    kap = (X[0] - G(X)[0])[pos]
    return dict(N=N, it=it, err=err, sup=sup, H1=trap(v2, upto1), Xa=trap(t ** (2 * alpha) * v2, everything),
                trace_err=np.abs(kap - kappa[:N]).max(), nonlin=np.sqrt((G(X) ** 2).sum(1)).max())


if __name__ == "__main__":
    alpha = 0.25
    for title, kw in [("B random, kappa_i = eps 2^{-i/2}  (kappa not in Ran A_+^{1/2} as N -> oo)", {}),
                      ("B random, kappa_i = eps 2^{-i/2}/(1+i)  (kappa in Ran A_+^{1/2})", dict(damp=True)),
                      ("B random + linear part of norm 0.25, kappa_i = eps 2^{-i/2}", dict(linear=0.25))]:
        print(title)
        print("  N  iter    sup|x|   int_0^1|x'|^2   (eps^2 N/2)   int t^{2a}|x'|^2   max|G(x)|   trace error")
        for N in (5, 10, 20, 30, 40):      # x' = A^{-1}(G(x) - x) loses all digits in double precision for N > 45
            eps = 0.25
            r = solve(N, eps, alpha, seed=N, strength=1.0, **kw)
            print(f"{N:4d} {r['it']:4d} {r['sup']:10.5f} {r['H1']:13.5f} {eps**2*N/2:13.5f} {r['Xa']:14.5f}"
                  f" {r['nonlin']:14.5f}   {r['trace_err']:.1e}")
