"""Paper audit 3 (revision 2): kernel of the frozen multiplier T_{A,P0} (Lemma 12.2) -- evidence only.

A = diag(1, -1, 1/2, -1/2, ..., 2^-(N-1), -2^-(N-1)) (indefinite, N dyadic scales), P0 real with ||P0|| = g and
not commuting with A. With M := A^{-1}(I-P0), which has no eigenvalue on iR (Lemma 12.1), the kernel is
  K(t) = exp(-tM) Pi_+ A^{-1} (t>0),   K(t) = -exp(-tM) Pi_- A^{-1} (t<0),
Pi_+/- the spectral projections of M for Re > 0 / Re < 0, computed from an ordered complex Schur form and a
Sylvester equation. Checks: (i) the Fourier transform of K equals m(w) = (iwA+I-P0)^{-1} (exact block formula);
(ii) a quadrature check of (i) for N=4; (iii) sup_t |t| ||K(t)|| and sup_s int_{|t|>2|s|} ||K(t-s)-K(t)|| dt,
which the proof of Lemma 12.2 bounds by 4cN_g and 24cN_g, uniformly in A: they must stay bounded as N grows.
Run: nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1 python3 check_kernel_frozen.py
"""
import numpy as np
from scipy.linalg import schur, solve_sylvester, expm

rng = np.random.default_rng(7)
opn = lambda X: np.linalg.norm(X, 2)


def make(N, kind, g):
    ev = np.empty(2 * N)
    ev[0::2] = 2.0 ** -np.arange(N)
    ev[1::2] = -(2.0 ** -np.arange(N))
    A = np.diag(ev)
    n = 2 * N
    if kind == "shift":  # nilpotent, non-normal, couples neighbouring scales and signs
        P = np.diag(np.ones(n - 1), 1)
    elif kind == "rank1":  # non-normal rank one, couples all scales
        u = np.ones(n)
        v = (-1.0) ** np.arange(n)
        P = np.outer(u, v)
    else:  # "orth": random orthogonal (normal, but does not commute with A)
        P, _ = np.linalg.qr(rng.standard_normal((n, n)))
    return A, g * P / opn(P)


class Kernel:
    def __init__(self, A, P0):
        self.n = A.shape[0]
        self.Ainv = np.linalg.inv(A)
        self.A, self.P0 = A, P0
        M = self.Ainv @ (np.eye(self.n) - P0)
        T, Z, k = schur(M.astype(complex), output="complex", sort="rhp")
        self.k, self.Z = k, Z
        self.T11, self.T22, T12 = T[:k, :k], T[k:, k:], T[:k, k:]
        self.X = solve_sylvester(self.T11, -self.T22, -T12)  # T11 X - X T22 = -T12
        self.ZhAinv = Z.conj().T @ self.Ainv
        self.minre = np.min(np.abs(np.real(np.diag(T))))

    def __call__(self, t):
        k, n = self.k, self.n
        B = np.zeros((n, n), complex)
        if t > 0:
            E = expm(-t * self.T11)
            B[:k, :k] = E
            B[:k, k:] = -E @ self.X
            return self.Z @ B @ self.ZhAinv
        F = expm(-t * self.T22)
        B[:k, k:] = self.X @ F
        B[k:, k:] = F
        return -(self.Z @ B @ self.ZhAinv)

    def fourier_exact(self, w):
        k, n = self.k, self.n
        B = np.zeros((n, n), complex)
        R1 = np.linalg.inv(self.T11 + 1j * w * np.eye(k))
        R2 = np.linalg.inv(self.T22 + 1j * w * np.eye(n - k))
        B[:k, :k] = R1
        B[:k, k:] = -R1 @ self.X + self.X @ R2
        B[k:, k:] = R2
        return self.Z @ B @ self.ZhAinv


def hoermander(K, s, Tmax, ppo):
    # int_{|t|>2|s|} ||K(t-s)-K(t)|| dt on a logarithmic grid in |t| (trapezoid in log t)
    lo, hi = np.log2(2 * abs(s)), np.log2(Tmax)
    u = np.linspace(lo, hi, int((hi - lo) * ppo) + 2)
    t = 2.0 ** u
    tot = 0.0
    for sign in (1.0, -1.0):
        f = np.array([opn(K(sign * ti - s) - K(sign * ti)) * ti for ti in t])
        tot += np.trapezoid(f, u) * np.log(2)
    return tot


def main():
    m = lambda A, P0, w: np.linalg.inv(1j * w * A + np.eye(A.shape[0]) - P0)
    # (ii) quadrature check of the Fourier transform for N = 4
    A, P0 = make(4, "shift", 0.5)
    K = Kernel(A, P0)
    Tmax = 80 / K.minre
    tg = np.concatenate([np.linspace(1e-12, 1e-3, 4001), np.geomspace(1e-3, Tmax, 40000)[1:]])
    Kp = np.array([K(t) for t in tg])
    Km = np.array([K(-t) for t in tg])
    for w in [0.0, 0.7, 5.0]:
        Fp = np.trapezoid(Kp * np.exp(-1j * w * tg)[:, None, None], tg, axis=0)
        Fm = np.trapezoid(Km * np.exp(1j * w * tg)[:, None, None], tg, axis=0)
        err = opn(Fp + Fm - m(A, P0, w)) / opn(m(A, P0, w))
        print(f"quadrature check N=4 shift g=0.5, w={w}: rel. error of FT(K) vs m(w) = {err:.1e}")
    print()
    print("kind   gamma  N  | FT exact err | sup|t|·||K(t)|| | sup_s Hoermander int | (1-g)^3·sup|t|K, (1-g)^3·Hoe")
    for kind in ["shift", "rank1", "orth"]:
        for g in [0.5, 0.9]:
            for N in [2, 4, 8, 12, 16, 20]:
                A, P0 = make(N, kind, g)
                K = Kernel(A, P0)
                ferr = max(opn(K.fourier_exact(w) - m(A, P0, w)) / opn(m(A, P0, w))
                           for w in np.concatenate([[0.0], np.geomspace(1e-3, 2.0 ** (N + 3), 12), -np.geomspace(1e-3, 2.0 ** (N + 3), 12)]))
                Tmax = 60 / K.minre
                tt = np.geomspace(2.0 ** (-N - 6), Tmax, 40 * (N + 12))
                supK = max(max(ti * opn(K(ti)), ti * opn(K(-ti))) for ti in tt)
                ss = np.concatenate([2.0 ** -np.arange(-3, N + 4, 2.0), -(2.0 ** -np.arange(-3, N + 4, 2.0))])
                ss = ss[np.abs(ss) < Tmax / 4]
                supH = max(hoermander(K, s, Tmax, 16) for s in ss)
                print(f"{kind:6s} {g:4.1f} {N:3d}  |   {ferr:.1e}    |     {supK:8.3f}     |      {supH:8.3f}        | "
                      f"{(1 - g) ** 3 * supK:.4f}, {(1 - g) ** 3 * supH:.4f}")


if __name__ == "__main__":
    main()
