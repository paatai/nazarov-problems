"""Hostile-audit check of Lemma H (constructor_B.md, section 5).  Evidence only, not proof.

Lemma H (localised form, which is what its proof gives): for t0 - h > 0 and J := (t0-h, t0+3h/2) inside the interval,
    ||x'||_{L^2(I)} <= 4 sqrt2 (1+g) / ((1-g) sqrt h) * sup_J ||x||,      I := (t0-h/2, t0+h/2),
and the absorption step inside the proof:  ||v||_2 <= ||chi' A w||_2 / (1-g),  w = x(.+tau) - x,  v = chi w,
with chi smooth, 0<=chi<=1, chi = 1 on I, supp chi in (t0-h, t0+h), ||chi'||_inf <= 4/h, 0 < tau <= h/2.
Reported ratios are (left side)/(right side); Lemma H says they are <= 1.

(a) LINEAR, A INDEFINITE, G(x) = P x with P non-normal, ||P|| = g (so Lip G = g), A = diag(s_n 2^{-n}), on (0, T).
    Every solution is x = X(t) c with the fundamental matrix X built from the ordered Schur form of S C
    (S = sign A, C = |A|^{-1/2}(I-P)|A|^{-1/2}); columns normalised at the end of J where they are largest.
    - true ratio for random c and for the extremal c of the pencil below;
    - pencil bound:  sup_c ||x'||^2_{L^2(I)} / avg_J ||x||^2  = lambda_max(G1, G0)  (an UPPER bound for
      sup_c ||x'||^2_{L^2(I)} / sup_J ||x||^2, since avg <= sup); reported as sqrt(lambda_max) / (Lemma H constant).
      Values <= 1 certify Lemma H for ALL solutions of that system (up to quadrature error); values > 1 prove nothing.
    - absorption inequality for random c and several tau.
(b) NONLINEAR, NOT DIFFERENTIABLE, A = diag(2^{-n}) > 0:  G(x) = g Q phi(x), phi(s) = c tri(s/c) componentwise
    (slopes +-1, kinks at multiples of c), Q a random orthogonal matrix (so G does not commute with A).
    Stiff forward solve (Radau), then the same two ratios on many windows.
Run: nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -u check_lemmaH.py
"""
import numpy as np
from scipy.linalg import schur, solve_sylvester, expm, eigh
from scipy.integrate import solve_ivp

rng = np.random.default_rng(7)
SQ2 = np.sqrt(2.0)


def opn(M):
    return np.linalg.norm(M, 2)


def smooth_step(s):
    s = np.clip(s, 0.0, 1.0)
    out = np.zeros_like(s)
    inside = (s > 0) & (s < 1)
    a = np.exp(-1.0 / s[inside])
    b = np.exp(-1.0 / (1.0 - s[inside]))
    out[inside] = a / (a + b)
    out[s >= 1] = 1.0
    return out


def chi_and_dchi(t, t0, h):
    """chi = 1 on [t0-h/2, t0+h/2], 0 outside (t0-h, t0+h), monotone ramps of length h/2; max |chi'| = 4/h."""
    left = smooth_step((t - (t0 - h)) / (h / 2))
    right = smooth_step(((t0 + h) - t) / (h / 2))
    chi = np.minimum(left, right)
    eps = 1e-7 * h
    lp = smooth_step((t + eps - (t0 - h)) / (h / 2)); lm = smooth_step((t - eps - (t0 - h)) / (h / 2))
    rp = smooth_step(((t0 + h) - t - eps) / (h / 2)); rm = smooth_step(((t0 + h) - t + eps) / (h / 2))
    dchi = np.where(t < t0, (lp - lm) / (2 * eps), (rp - rm) / (2 * eps))
    return chi, dchi


def trap(y, t):
    return np.trapezoid(y, t, axis=0)


def lemmaH_const(g, h):
    return 4 * SQ2 * (1 + g) / ((1 - g) * np.sqrt(h))


# ----------------------------------------------------------------------------------------------- (a) linear
class LinearSystem:
    def __init__(self, a, P):
        N = len(a)
        self.a, self.P = a, P
        self.A = np.diag(a)
        self.Dinv = np.diag(np.abs(a) ** -0.5)
        S = np.diag(np.sign(a))
        C = self.Dinv @ (np.eye(N) - P) @ self.Dinv
        T, Z, k = schur(S @ C, output="real", sort="rhp")
        self.k = k
        self.T11, self.T12, self.T22 = T[:k, :k], T[:k, k:], T[k:, k:]
        Z1, Z2 = Z[:, :k], Z[:, k:]
        Y = solve_sylvester(self.T11, -self.T22, -self.T12) if 0 < k < N else np.zeros((k, N - k))
        self.B1 = self.Dinv @ Z1                 # x-columns of the decaying-forward family
        self.B2 = self.Dinv @ (Z1 @ Y + Z2)      # x-columns of the decaying-backward family

    def X(self, t, tl, tr, deriv=False):
        """x = X(t) c ; forward family normalised at tl, backward family at tr."""
        cols = []
        if self.k > 0:
            E = expm(-(t - tl) * self.T11)
            cols.append(self.B1 @ (-self.T11 @ E if deriv else E))
        if self.k < len(self.a):
            F = expm(-(t - tr) * self.T22)
            cols.append(self.B2 @ (-self.T22 @ F if deriv else F))
        return np.hstack(cols)


def end_refined_grid(lo, hi, n=1500):
    L = hi - lo
    r = np.geomspace(1e-9 * L, L / 2, n)
    return np.unique(np.concatenate([[lo], lo + r, hi - r, [hi]]))


def part_a():
    print("(a) linear, A = diag(s_n 2^-n) indefinite (N = 12), G = P non-normal, ||P|| = g; t0 = 1, interval (0, 2)",
          flush=True)
    N, t0 = 12, 1.0
    worst_true = worst_abs = 0.0
    for g in (0.25, 0.9, 0.99):
        for kind in ("gauss", "nilpotent", "skew"):
            M = {"gauss": rng.standard_normal((N, N)),
                 "nilpotent": np.triu(rng.standard_normal((N, N)), 1),
                 "skew": (lambda G: G - G.T)(rng.standard_normal((N, N)))}[kind]
            P = g * M / opn(M)
            s = rng.choice([-1.0, 1.0], N)
            a = s * 2.0 ** -np.arange(N)
            sysm = LinearSystem(a, P)
            line = []
            for h in (0.4, 0.1, 0.01, 0.001):
                tl, tr = t0 - h, t0 + 1.5 * h
                tI = np.linspace(t0 - h / 2, t0 + h / 2, 801)
                tJ = end_refined_grid(tl, tr, 900)
                XI = np.array([sysm.X(t, tl, tr, deriv=True) for t in tI])     # (nI, N, N)
                XJ = np.array([sysm.X(t, tl, tr) for t in tJ])
                G1 = trap(np.einsum("tij,tik->tjk", XI, XI), tI)
                G0 = trap(np.einsum("tij,tik->tjk", XJ, XJ), tJ) / (tr - tl)
                G0 = (G0 + G0.T) / 2; G1 = (G1 + G1.T) / 2
                reg = 0.0
                try:
                    w, V = eigh(G1, G0)
                except np.linalg.LinAlgError:
                    reg = 1e-13 * np.trace(G0)
                    w, V = eigh(G1, G0 + reg * np.eye(N))
                K = lemmaH_const(g, h)
                pencil = np.sqrt(max(w[-1], 0.0)) / K
                cands = [V[:, -1]] + [rng.standard_normal(N) for _ in range(60)]
                tr_best = 0.0
                for c in cands:
                    xp = np.einsum("tij,j->ti", XI, c)
                    xJ = np.einsum("tij,j->ti", XJ, c)
                    lhs = np.sqrt(trap(np.sum(xp ** 2, 1), tI))
                    tr_best = max(tr_best, lhs / (K * np.sqrt(np.max(np.sum(xJ ** 2, 1)))))
                # absorption inequality ||v||_2 (1-g) <= ||chi' A w||_2 for random c and several tau
                ab_best = 0.0
                for tau in (h / 2, h / 8, h / 64):
                    tg = np.linspace(t0 - h, t0 + h, 1601)
                    chi, dchi = chi_and_dchi(tg, t0, h)
                    Xa = np.array([sysm.X(t, tl, tr) for t in tg])
                    Xb = np.array([sysm.X(t + tau, tl, tr) for t in tg])
                    for c in cands[:12]:
                        wv = np.einsum("tij,j->ti", Xb - Xa, c)
                        v2 = np.sqrt(trap(chi ** 2 * np.sum(wv ** 2, 1), tg))
                        r2 = np.sqrt(trap(dchi ** 2 * np.sum((wv @ sysm.A.T) ** 2, 1), tg))
                        if r2 > 0:
                            ab_best = max(ab_best, v2 * (1 - g) / r2)
                worst_true = max(worst_true, tr_best); worst_abs = max(worst_abs, ab_best)
                line.append(f"h={h:g}: true {tr_best:.3f} pencil {pencil:.3f}{'*' if reg else ''} absorb {ab_best:.3f}")
            print(f"  g={g:4.2f} {kind:9s} " + " | ".join(line), flush=True)
    print(f"  max true ratio {worst_true:.3f} (<= 1 required);  max absorption ratio {worst_abs:.3f} (<= 1 required)")
    print("  (* = G0 regularised by 1e-13 tr(G0) before the pencil solve)", flush=True)


# -------------------------------------------------------------------------------------------- (b) nonlinear
def tri(u):
    return np.abs(u - 2.0 * np.round(u / 2.0))


def part_b():
    print("(b) nonlinear, G(x) = g Q phi(x), phi = c*tri(./c) (Lipschitz 1, kinks), A = diag(2^-n) > 0, Radau solve",
          flush=True)
    worst_true = worst_abs = 0.0
    for N in (8, 12):
        for g in (0.5, 0.9, 0.99):
            for trial in range(2):
                Q, _ = np.linalg.qr(rng.standard_normal((N, N)))
                cc = 0.07
                a = 2.0 ** -np.arange(N)

                def G(x):
                    return g * Q @ (cc * tri(x / cc))

                def f(t, x):
                    return (-x + G(x)) / a

                x0 = rng.standard_normal(N)
                x0 *= 1.5 / np.linalg.norm(x0)
                T = 3.0
                sol = solve_ivp(f, (0, T), x0, method="Radau", rtol=1e-9, atol=1e-11, dense_output=True)
                if not sol.success:
                    print("   solver failed:", sol.message); continue
                line_true = line_abs = 0.0
                for t0 in (0.02, 0.1, 0.5, 1.5):
                    for h in (t0 / 2, t0 / 4, t0 / 16):
                        if t0 + 1.5 * h > T:
                            continue
                        tI = np.linspace(t0 - h / 2, t0 + h / 2, 1201)
                        xI = sol.sol(tI).T
                        xp = np.array([f(0, z) for z in xI])
                        lhs = np.sqrt(trap(np.sum(xp ** 2, 1), tI))
                        tJ = np.linspace(t0 - h, t0 + 1.5 * h, 2001)
                        supJ = np.sqrt(np.max(np.sum(sol.sol(tJ).T ** 2, 1)))
                        line_true = max(line_true, lhs / (lemmaH_const(g, h) * supJ))
                        for tau in (h / 2, h / 8, h / 64):
                            tg = np.linspace(t0 - h, t0 + h, 2001)
                            chi, dchi = chi_and_dchi(tg, t0, h)
                            wv = (sol.sol(tg + tau) - sol.sol(tg)).T
                            v2 = np.sqrt(trap(chi ** 2 * np.sum(wv ** 2, 1), tg))
                            r2 = np.sqrt(trap(dchi ** 2 * np.sum((wv * a) ** 2, 1), tg))
                            if r2 > 0:
                                line_abs = max(line_abs, v2 * (1 - g) / r2)
                worst_true = max(worst_true, line_true); worst_abs = max(worst_abs, line_abs)
                print(f"  N={N:2d} g={g:4.2f} trial {trial}: max true ratio {line_true:.4f}   max absorption ratio "
                      f"{line_abs:.4f}   (steps {sol.t.size})", flush=True)
    print(f"  overall: true {worst_true:.4f}, absorption {worst_abs:.4f}  (both <= 1 required)", flush=True)


if __name__ == "__main__":
    part_a()
    part_b()
