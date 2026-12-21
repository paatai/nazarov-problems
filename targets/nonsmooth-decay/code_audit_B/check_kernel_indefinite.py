"""Hostile-audit check of the kernel bounds behind Lemma M' (constructor_B.md, section 4.2), for INDEFINITE A
and non-normal P0 not commuting with A.  Evidence only, not proof.

The constructor's own check (code_B) treats only A > 0, where the kernel is causal.  Here A = diag(s_n 2^{-n}) with
signs s_n = +-1 (alternating, or random), so the kernel of T_m, m(w) = (i w A + I - P0)^{-1}, is two-sided.

Construction.  D = |A|^{1/2}, S = sign(A), C = D^{-1}(I-P0)D^{-1} (accretive: Re<Cu,u> >= (1-g)||D^{-1}u||^2).
Then m(w) = D^{-1}(iw + SC)^{-1} S D^{-1}.  SC has no imaginary eigenvalues.  With the ordered real Schur form
SC = Z T Z^T (eigenvalues with Re > 0 first, block T11; the rest T22) and Y solving T11 Y - Y T22 = -T12, the bounded
Green function of d/dt + SC is
    k(t) =  Z1 exp(-t T11) (Z1^T - Y Z2^T)        (t > 0),
    k(t) = -(Z1 Y + Z2) exp(-t T22) Z2^T          (t < 0),
and K(t) = D^{-1} k(t) S D^{-1}.  Check 0 verifies algebraically that the Fourier transform of this K,
    D^{-1} [ Z1 (T11 + iw)^{-1} (Z1^T - Y Z2^T) + (Z1 Y + Z2)(T22 + iw)^{-1} Z2^T ] S D^{-1},
equals m(w) (this is hypothesis (a) of thm:BCP for this explicit kernel, up to round-off).

Measured, as the number N of modes grows (the claim is that these do not grow with N):
    sup_t |t| ||K(t)||,   sup_t t^2 ||K'(t)||,   sup_s  int_{|t|>2|s|} ||K(t-s) - K(t)|| dt   (Hormander integral).
Run: nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -u check_kernel_indefinite.py
"""
import numpy as np
from scipy.linalg import schur, solve_sylvester, expm

rng = np.random.default_rng(20261221)


def opn(M):
    return np.linalg.norm(M, 2)


def couplings(N, g):
    out = {}
    G = rng.standard_normal((N, N))
    out["gauss"] = G
    out["down-shift"] = np.diag(np.ones(N - 1), -1)
    out["up-shift"] = np.diag(np.ones(N - 1), 1)
    u = np.zeros(N); u[0] = 1.0
    v = np.ones(N) / np.sqrt(N)
    out["rank1 low->all"] = np.outer(v, u)
    out["nilpotent"] = np.triu(rng.standard_normal((N, N)), 1)
    out["rotation-ish"] = np.diag(np.ones(N - 1), -1) - np.diag(np.ones(N - 1), 1)  # skew: Im<Pv,v> large
    return {k: g * M / opn(M) for k, M in out.items()}


class Kernel:
    def __init__(self, a, P0):
        N = len(a)
        self.Dinv = np.diag(np.abs(a) ** -0.5)
        self.S = np.diag(np.sign(a))
        C = self.Dinv @ (np.eye(N) - P0) @ self.Dinv
        SC = self.S @ C
        T, Z, sdim = schur(SC, output="real", sort="rhp")
        k = sdim
        self.k = k
        self.T11, self.T12, self.T22 = T[:k, :k], T[:k, k:], T[k:, k:]
        self.Z1, self.Z2 = Z[:, :k], Z[:, k:]
        if 0 < k < N:
            self.Y = solve_sylvester(self.T11, -self.T22, -self.T12)
        else:
            self.Y = np.zeros((k, N - k))
        self.Lp = self.Z1.T - self.Y @ self.Z2.T          # k x N
        self.Rm = self.Z1 @ self.Y + self.Z2              # N x (N-k)
        self.SC = SC
        self.P0 = P0
        self.a = a

    def K(self, t, deriv=False):
        N = len(self.a)
        if t > 0:
            if self.k == 0:
                return np.zeros((N, N))
            E = expm(-t * self.T11)
            if deriv:
                E = -self.T11 @ E
            kk = self.Z1 @ E @ self.Lp
        else:
            if self.k == N:
                return np.zeros((N, N))
            F = expm(-t * self.T22)
            if deriv:
                F = -self.T22 @ F
            kk = -self.Rm @ F @ self.Z2.T
        return self.Dinv @ kk @ self.S @ self.Dinv

    def Khat(self, w):
        N = len(self.a)
        out = np.zeros((N, N), dtype=complex)
        if self.k > 0:
            out += self.Z1 @ np.linalg.solve(self.T11 + 1j * w * np.eye(self.k), self.Lp)
        if self.k < N:
            out += self.Rm @ np.linalg.solve(self.T22 + 1j * w * np.eye(N - self.k), self.Z2.T)
        return self.Dinv @ out @ self.S @ self.Dinv


def check0(ker, g):
    N = len(ker.a)
    A = np.diag(ker.a)
    worst = 0.0
    for w in np.concatenate([-np.geomspace(1e-3, 2.0 ** (N + 3), 40), np.geomspace(1e-3, 2.0 ** (N + 3), 40)]):
        m = np.linalg.inv(1j * w * A + np.eye(N) - ker.P0)
        worst = max(worst, opn(ker.Khat(w) - m) / opn(m))
    return worst


def sups(ker, N, g):
    ts = np.geomspace(2.0 ** (-N - 5), 40.0 / (1 - g), 260)
    s0 = s1 = 0.0
    for sgn in (1, -1):
        for t in ts:
            s0 = max(s0, t * opn(ker.K(sgn * t)))
            s1 = max(s1, t * t * opn(ker.K(sgn * t, deriv=True)))
    return s0, s1


def hormander(ker, N, g, s):
    """int_{|t|>2|s|} ||K(t-s)-K(t)|| dt, log grid in |t| on each side (trapezoid in log t)."""
    T = 60.0 / (1 - g)
    total = 0.0
    for sgn in (1, -1):
        r = np.geomspace(2 * abs(s), T, 300)
        vals = np.array([opn(ker.K(sgn * x - s) - ker.K(sgn * x)) * x for x in r])
        total += np.trapezoid(vals, np.log(r))
    return total


def main():
    print("Kernel of (i w A + I - P0)^{-1}, A = diag(s_n 2^{-n}) indefinite, P0 non-normal with ||P0|| = g")
    print("(P0 = 0, A > 0: sup|t||K| = 1/e = 0.368, sup t^2|K'| = 4/e^2 = 0.541; Hormander integral <= 16/e^2 = 2.17)")
    for signs in ("alternating", "random"):
        for g in (0.25, 0.9):
            for N in (8, 16, 24, 32):
                if signs == "alternating":
                    s = (-1.0) ** np.arange(N)
                else:
                    s = rng.choice([-1.0, 1.0], N)
                a = s * 2.0 ** -np.arange(N)
                rows = []
                for name, P0 in couplings(N, g).items():
                    ker = Kernel(a, P0)
                    c0 = check0(ker, g)
                    s0, s1 = sups(ker, N, g)
                    hs = max(hormander(ker, N, g, sv) for sv in
                             [sg * 2.0 ** (-j) for j in range(0, N + 3, 3) for sg in (1, -1)])
                    rows.append((name, c0, s0, s1, hs))
                c0 = max(r[1] for r in rows)
                s0 = max(r[2] for r in rows); n0 = max(rows, key=lambda r: r[2])[0]
                s1 = max(r[3] for r in rows)
                hs = max(r[4] for r in rows); nh = max(rows, key=lambda r: r[4])[0]
                print(f"  {signs:11s} g={g:4.2f} N={N:2d}: FT check rel.err {c0:.1e} | sup|t||K| {s0:6.3f} ({n0})"
                      f" | sup t^2|K'| {s1:6.3f} | sup_s Hormander {hs:6.3f} ({nh})", flush=True)


if __name__ == "__main__":
    main()
