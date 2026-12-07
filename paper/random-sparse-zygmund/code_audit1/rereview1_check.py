"""Referee-1 re-review checks (evidence only; numpy and math only, <= 2 threads).

1. Proof of Theorem 1.10 (revised): <Yc,c> = W^-1 sum_u X_u, where X_u is the off-diagonal part of int phi|g|^2 for the
   partition of Z into the windows u + iW + [0, W-1]; |X_u| <= sum over Z_u of |c_nu|^2; |<Yc,c>| <= (2L/W)||c||^2.
   Random unions of arcs, phi = Fejer mean of order L of chi_F, including the extreme case 2L = W.
2. Proposition 1.5 (revised): log of the bound (1/m)((J-1)!/(pi n m)^(J-1))^2, J = floor(n^p), at n = ceil(y^(1/p)),
   y = e^-1 (e pi m)^(-p/(1-p)), divided by c_p m^(-p/(1-p)); maximum over n of the same logarithm, divided by
   c_p m^(-p/(1-p)) and by 2 (pi m)^(-p/(1-p)) log(28/m) (remark after the proof).
3. Counterexample to the deterministic half of audit 2's O2: E = [0, 1/2), A a set of even integers: T_E = I/2.
4. Section 9.3(1): E N_{A_n}(r) = (n-|r|) N(N-1)/(n(n-1)) >= N^2/(8n) for 0 < |r| <= n/2 and N >= 4; Monte Carlo of
   E||Q_E||_HS^2 for a fixed arc against the exact formula.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import math
import numpy as np

rng = np.random.default_rng(31415)


def arcs_fhat(arcs, r):
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    for a, b in arcs:
        with np.errstate(divide="ignore", invalid="ignore"):
            v = (np.exp(-2j * np.pi * r * a) - np.exp(-2j * np.pi * r * b)) / (2j * np.pi * r)
        out += np.where(r == 0, b - a, v)
    return out


def random_arcs(k, m):
    lens = rng.dirichlet(np.ones(k)) * m
    gaps = rng.dirichlet(np.ones(k)) * (1 - m)
    x, arcs = rng.random(), []
    for i in range(k):
        arcs.append((x, x + lens[i]))
        x += lens[i] + gaps[i]
    return arcs


def check1(trials=60):
    worst_id, worst_xu, worst_ratio = 0.0, 0.0, 0.0
    for t in range(trials):
        L = int(rng.integers(1, 30))
        W = 2 * L if t % 3 == 0 else int(rng.integers(2 * L, 5 * L + 2))
        n = int(rng.integers(W, 4 * W))
        Lam = np.arange(n) if t % 2 == 0 else np.sort(rng.choice(np.arange(n), max(2, n // 3), replace=False))
        F = random_arcs(int(rng.integers(1, 60)), float(rng.uniform(0.05, 0.95)))
        c = rng.standard_normal(len(Lam)) + 1j * rng.standard_normal(len(Lam))
        D = Lam[None, :] - Lam[:, None]                      # D[i, j] = nu_j - nu_i
        ph = np.where(np.abs(D) <= L, 1 - np.abs(D) / (L + 1), 0.0) * arcs_fhat(F, D)
        # int phi e_nu conj(e_nu') = phihat(nu' - nu); quadratic form sum_{nu, nu'} c_nu conj(c_nu') phihat(nu' - nu)
        Q = lambda M: complex(np.einsum("i,j,ij->", c, c.conj(), M))
        Yform = Q(ph * np.abs(D) / W)
        Xs, bound_ok = [], True
        for u in range(W):
            idx = np.floor_divide(Lam - u, W)
            off = idx[:, None] != idx[None, :]
            Xu = Q(np.where(off, ph, 0))
            pos = np.mod(Lam - u, W)
            Zu = (pos < L) | (pos >= W - L)
            worst_xu = max(worst_xu, abs(Xu) / max(np.sum(np.abs(c[Zu]) ** 2), 1e-300))
            Xs.append(Xu)
        worst_id = max(worst_id, abs(Yform - sum(Xs) / W) / abs(Yform))
        Y = ph * np.abs(D) / W
        worst_ratio = max(worst_ratio, float(np.abs(np.linalg.eigvalsh((Y + Y.conj().T) / 2)).max()) / (2 * L / W))
    return worst_id, worst_xu, worst_ratio


def check2():
    rows = []
    for p in (0.6, 0.75):
        cp = 2 * (1 - p) / (math.e * p) * (math.e * math.pi) ** (-p / (1 - p))
        for m in (1e-2, 1e-3, 1e-4, 1e-5):
            def logbound(n):
                J = math.floor(n ** p)
                if J < 2:
                    return math.log(1 / m)
                return math.log(1 / m) + 2 * math.lgamma(J) - 2 * (J - 1) * math.log(math.pi * n * m)
            y = math.exp(-1) * (math.e * math.pi * m) ** (-p / (1 - p))
            n0 = math.ceil(y ** (1 / p))
            target = cp * m ** (-p / (1 - p))
            grid = np.unique(np.round(np.geomspace(1, 10 * (math.pi * m) ** (-1 / (1 - p)), 4000)))
            vals = [logbound(float(x)) for x in grid]
            best = max(vals)
            nbest = float(grid[int(np.argmax(vals))])
            cap = 2 * (math.pi * m) ** (-p / (1 - p)) * math.log(28 / m)
            rows.append((p, m, cp, logbound(n0) / target, best / target, nbest / n0, best / cap))
    return rows


def check3():
    worst = 0.0
    for t in range(20):
        n = int(rng.integers(50, 2000))
        N = int(rng.integers(2, n // 2))
        A = 2 * np.sort(rng.choice(np.arange(1, n // 2 + 1), N, replace=False))
        D = A[None, :] - A[:, None]
        T = arcs_fhat([(0.0, 0.5)], D)
        worst = max(worst, float(np.abs(T - 0.5 * np.eye(N)).max()))
    return worst


def check4():
    worst = np.inf
    for n in (16, 100, 1000, 10 ** 4, 10 ** 6):
        for N in sorted({4, 5, max(4, int(n ** 0.6)), max(4, n // 2)}):
            if N > n:
                continue
            pi2 = N * (N - 1) / (n * (n - 1))
            r = np.arange(1, n // 2 + 1)
            worst = min(worst, float(np.min((n - r) * pi2 / (N * N / (8 * n)))))
    n, N = 400, 36
    E = [(0.1, 0.4)]
    r = np.arange(1, n)
    exact = 2 * np.sum((n - r) * N * (N - 1) / (n * (n - 1)) * np.abs(arcs_fhat(E, r)) ** 2)
    samples = []
    for _ in range(400):
        A = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        D = A[None, :] - A[:, None]
        T = arcs_fhat(E, D)
        samples.append(float(np.sum(np.abs(T) ** 2) - np.sum(np.abs(np.diag(T)) ** 2)))
    lower = N * N / (8 * n) * 2 * np.sum(np.abs(arcs_fhat(E, np.arange(1, n // 2 + 1))) ** 2)
    return worst, exact, float(np.mean(samples)), float(np.std(samples) / math.sqrt(len(samples))), lower


if __name__ == "__main__":
    a, b, c = check1()
    print(f"1. 60 trials (20 with 2L = W): max rel. error of <Yc,c> = W^-1 sum_u X_u: {a:.2e}; "
          f"max |X_u| / sum_(Z_u)|c|^2 = {b:.4f}; max ||Y||/(2L/W) = {c:.4f}")
    print("2. (p, m, c_p, bound at the paper's n / (c_p m^-p/(1-p)), max over n / (c_p m^-p/(1-p)), "
          "argmax n / paper's n, max over n / (2 (pi m)^-p/(1-p) log(28/m))):")
    for row in check2():
        print("   " + " ".join(f"{v:.4g}" for v in row))
    print(f"3. E = [0,1/2), A even, 20 trials: max |T_E - I/2| = {check3():.2e}")
    w, ex, mc, se, lo = check4()
    print(f"4. min over (n, N >= 4, 0 < r <= n/2) of E N(r) / (N^2/(8n)) = {w:.4f}; arc [0.1, 0.4], n = 400, N = 36: "
          f"exact E||Q_E||^2 = {ex:.4f}, Monte Carlo {mc:.4f} +- {se:.4f}, paper's lower bound {lo:.4f}")
