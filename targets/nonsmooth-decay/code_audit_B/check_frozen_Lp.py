"""Hostile-audit check of Corollary F (uniform L^p bound of the frozen multiplier) on the forcing that breaks L^inf.
Evidence only, not proof (one family of forcings, not a supremum over all f).

Frozen problem on the line:  (A y)' + (I - P0) y = f,  i.e. y = T_m f,  m(w) = (i w A + I - P0)^{-1}.
A = diag(s_n 2^{-n}), n < N (s_n = +1 for all n, or alternating signs), ||P0|| = g, P0 non-normal and not commuting
with A.  Forcing f = sum_n 1_{I_n} e_n with disjoint I_n = (1 - 2^{1-n}, 1 - 2^{-n}), so ||f(t)|| <= 1 and ||f||_p <= 1.
For P0 = 0 and A > 0, mode n is kicked on a window of its own length and ||y(1)|| ~ c sqrt(N): T_m is unbounded on
L^inf, uniformly in nothing.  Corollary F predicts ||y||_p <= K_p ||f||_p uniformly in N for every p < inf, for every A
and every P0 with ||P0|| <= g < 1.

Solver: y = D^{-1} u, u' + S C u = S D^{-1} f (D = |A|^{1/2}, S = sign A, C = D^{-1}(I-P0)D^{-1}); in the ordered
Schur basis z = Z^T u the anti-causal block (Re < 0) is integrated backward and the causal block forward, with exact
exponential propagators and phi_1 weights (f is constant on every grid step).
Run: nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -u check_frozen_Lp.py [plus|alt]
(no argument: both sign patterns; the two halves can run as two one-thread processes).
"""
import numpy as np
from scipy.linalg import schur, expm, solve

rng = np.random.default_rng(99)


def opn(M):
    return np.linalg.norm(M, 2)


def couplings(N, g):
    G = rng.standard_normal((N, N))
    out = {"P0=0": np.zeros((N, N)),
           "down-shift": np.diag(np.ones(N - 1), -1),
           "up-shift": np.diag(np.ones(N - 1), 1),
           "gauss": G,
           "nilpotent": np.triu(rng.standard_normal((N, N)), 1)}
    return {k: (g * M / opn(M) if k != "P0=0" else M) for k, M in out.items()}


def grid(N):
    pts = [np.linspace(-10.0, 12.0, 400)]
    for n in range(N):
        w = 2.0 ** -n
        pts.append(np.linspace(1 - 14 * w, 1 + 14 * w, 500))
        pts.append(np.array([1 - 2 * w, 1 - w]))
    pts.append(1 + np.geomspace(2.0 ** (-N - 8), 11.0, 300))
    pts.append(1 - np.geomspace(2.0 ** (-N - 8), 11.0, 300))
    t = np.unique(np.concatenate(pts))
    return t[(t >= -10.0) & (t <= 12.0)]


def forcing_mid(t, N):
    """f on each step (t_i, t_{i+1}); constant there because the I_n endpoints are grid points."""
    mid = 0.5 * (t[:-1] + t[1:])
    F = np.zeros((mid.size, N))
    for n in range(1, N):
        F[:, n] = ((mid > 1 - 2.0 ** (1 - n)) & (mid < 1 - 2.0 ** -n)).astype(float)
    return F


def solve_frozen(a, P0, t, F):
    N = len(a)
    Dinv = np.diag(np.abs(a) ** -0.5)
    S = np.diag(np.sign(a))
    SC = S @ Dinv @ (np.eye(N) - P0) @ Dinv
    T, Z, k = schur(SC, output="real", sort="rhp")
    T11, T12, T22 = T[:k, :k], T[:k, k:], T[k:, k:]
    G = (Z.T @ S @ Dinv @ F.T).T          # forcing in Schur coordinates, per step
    nT = t.size
    z1 = np.zeros((nT, k))
    z2 = np.zeros((nT, N - k))
    dts = np.diff(t)
    if N - k > 0:
        I2 = np.eye(N - k)
        for i in range(nT - 2, -1, -1):
            E = expm(T22 * dts[i])
            z2[i] = E @ z2[i + 1] - solve(T22, (E - I2) @ G[i, k:])
    if k > 0:
        I1 = np.eye(k)
        for i in range(nT - 1):
            E = expm(-T11 * dts[i])
            h = G[i, :k] - (T12 @ (0.5 * (z2[i] + z2[i + 1])) if N - k > 0 else 0.0)
            z1[i + 1] = E @ z1[i] + solve(T11, (I1 - E) @ h)
    Y = (Dinv @ Z @ np.hstack([z1, z2]).T).T
    return Y


def main(sign_cases, gs=(0.5, 0.9), Ns=(8, 12, 16, 20)):
    print("y = T_m f for f = sum_n 1_{I_n} e_n (||f||_inf = 1, ||f||_p <= 1); columns ||y||_p for p = 2, 4, 8, 16, and ||y||_inf",
          flush=True)
    for signs in sign_cases:
        for g in gs:
            print(f"  A = diag(s_n 2^-n), signs {signs}, g = {g}:", flush=True)
            for N in Ns:
                a = 2.0 ** -np.arange(N)
                if signs == "alternating":
                    a = a * (-1.0) ** np.arange(N)
                t = grid(N)
                F = forcing_mid(t, N)
                rows = []
                for name, P0 in couplings(N, g).items():
                    Y = solve_frozen(a, P0, t, F)
                    nr = np.sqrt(np.sum(Y ** 2, 1))
                    lp = [np.trapezoid(nr ** p, t) ** (1 / p) for p in (2, 4, 8, 16)]
                    rows.append((name, lp, nr.max()))
                worst = np.max([r[1] for r in rows], axis=0)
                inf_all = max(r[2] for r in rows)
                inf0 = [r[2] for r in rows if r[0] == "P0=0"][0]
                print(f"    N={N:2d}: max over couplings  L2 {worst[0]:.3f}  L4 {worst[1]:.3f}  L8 {worst[2]:.3f}"
                      f"  L16 {worst[3]:.3f}  | Linf {inf_all:.3f} (P0=0: {inf0:.3f}, /sqrt(N) = {inf0/np.sqrt(N):.3f})",
                      flush=True)


if __name__ == "__main__":
    import sys
    cases = {"plus": ["all +"], "alt": ["alternating"]}
    sc = cases[sys.argv[1]] if len(sys.argv) > 1 else ["all +", "alternating"]
    if len(sys.argv) > 2 and sys.argv[2] == "large":
        main(sc, gs=(0.9,), Ns=(24, 28, 32, 40))
    else:
        main(sc)
