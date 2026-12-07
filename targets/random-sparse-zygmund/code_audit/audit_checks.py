"""Hostile-audit numerical checks for constructor_A.md (random-sparse-zygmund).  Evidence only.

Checks (all exact up to floating point; numpy only, <= 2 threads):
  1. 1 - sinc x >= min(x^2,1)/12                                (used in A5.3)
  2. Fejer tail of k arcs: ||chi_F - sigma_L chi_F||^2 <= 3k/(pi(L+1))   (Lemma A5.3), random and adversarial F
  3. A2.2: lambda_min of the periodized arc on an l-AP <= pi^(2l-2) m^(2l-1)/((2l-1) binom(2l-2,l-1))
  4. A0.1(b): C({Dx in F}, Lambda) = max_rho C(F, Lambda'_rho)
  5. A4.4 step (2): window identity  int phi|g|^2 = (1/W) sum_theta sum_j int phi|g_j^theta|^2 + <Yc,c>
  6. A4.0: lambda_min(T) >= c_J(m) - ||X|| and ||X|| <= max row sum (Schur), random Lambda, F in A_k
  7. A3 / A4.3 sanity: max points of A_n in AP segments of length 2M+1 (all D,y) vs s, and the exponents s_j
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import math
import numpy as np

rng = np.random.default_rng(20261207)


def arcs_fhat(arcs, r):
    """Fourier coefficients chi_F^(r) = int_F e^{-2 pi i r x} dx for F = union of disjoint arcs [a,b] (b may exceed 1)."""
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    for a, b in arcs:
        with np.errstate(divide="ignore", invalid="ignore"):
            v = (np.exp(-2j * np.pi * r * a) - np.exp(-2j * np.pi * r * b)) / (2j * np.pi * r)
        v = np.where(r == 0, b - a, v)
        out += v
    return out


def random_arcs(k, m):
    """k disjoint arcs with total length m, random positions and random lengths."""
    cuts = np.sort(rng.random(2 * k))
    lens = rng.dirichlet(np.ones(k)) * m
    gaps = rng.dirichlet(np.ones(k)) * (1 - m)
    start = rng.random()
    arcs, x = [], start
    for i in range(k):
        arcs.append((x, x + lens[i]))
        x += lens[i] + gaps[i]
    return arcs


def turan_c(J, m):
    return m / 2 * (m / 28) ** (2 * J - 2)


def gram(Lam, fh_func):
    D = Lam[None, :] - Lam[:, None]           # entry (lambda, lambda') = chi^(lambda' - lambda)
    return fh_func(D)


def check1():
    x = np.concatenate([np.linspace(1e-6, 10, 2_000_001), np.linspace(10, 1e4, 200_001)])
    lhs = 1 - np.sin(x) / x
    rhs = np.minimum(x ** 2, 1) / 12
    ratio = lhs / rhs
    return float(ratio.min()), float(x[np.argmin(ratio)])


def tail_sq(arcs, L, m):
    nu = np.arange(1, L + 1)
    c = np.abs(arcs_fhat(arcs, nu)) ** 2
    low = 2 * np.sum(c)                      # sum over 0<|nu|<=L of |chi^|^2
    w = 2 * np.sum((nu / (L + 1)) ** 2 * c)  # Fejer-damped part
    high = (m - m * m) - low                 # Parseval: sum_{nu != 0} |chi^|^2 = m - m^2
    return w + high


def check2():
    worst = 0.0
    rec = None
    for trial in range(400):
        k = int(rng.integers(1, 200))
        m = float(rng.uniform(0.02, 0.98))
        L = int(rng.integers(1, 3000))
        arcs = random_arcs(k, m)
        t = tail_sq(arcs, L, m)
        r = t / (3 * k / (np.pi * (L + 1)))
        if r > worst:
            worst, rec = r, (k, m, L)
    # adversarial: k equal tiny arcs equally spaced with spacing incommensurate; arc length h ~ 1/(L+1)
    adv = 0.0
    arec = None
    for k in (1, 2, 5, 20, 100):
        for L in (5, 50, 500):
            for h in np.geomspace(0.05 / (L + 1), 5.0 / (L + 1), 25):
                if k * h >= 0.99:
                    continue
                arcs = [(i / k + 0.1234 / k, i / k + 0.1234 / k + h) for i in range(k)]
                arcs2 = [(math.sqrt(2) * i % 1.0, (math.sqrt(2) * i % 1.0) + h) for i in range(k)]
                for A in (arcs, arcs2):
                    # merge overlaps for arcs2 (rare); skip if overlapping
                    s = sorted(a for a, _ in A)
                    if any((s[i + 1] - s[i]) < h for i in range(len(s) - 1)) or (s[0] + 1 - s[-1]) < h:
                        continue
                    t = tail_sq(A, L, k * h)
                    r = t / (3 * k / (np.pi * (L + 1)))
                    if r > adv:
                        adv, arec = r, (k, L, h * (L + 1))
    return worst, rec, adv, arec


def check3():
    out = []
    for l in range(2, 8):
        for m in (0.1, 0.25, 0.5):
            Lam = np.arange(l)
            arc = [(-m / 2, m / 2)]
            T = gram(Lam, lambda D: arcs_fhat(arc, D))
            lam = np.linalg.eigvalsh(T)[0]
            bound = np.pi ** (2 * l - 2) * m ** (2 * l - 1) / ((2 * l - 1) * math.comb(2 * l - 2, l - 1))
            out.append((l, m, lam, bound, lam <= bound * (1 + 1e-9)))
    return out


def check4():
    bad = 0
    for trial in range(30):
        n = int(rng.integers(30, 120))
        N = int(rng.integers(5, 25))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        D = int(rng.integers(2, 9))
        k = int(rng.integers(1, 4))
        m = float(rng.uniform(0.1, 0.8))
        F = random_arcs(k, m)
        # E = {Dx in F}: chi_E^(r) = chi_F^(r/D) if D | r else 0
        def fE(Dm):
            out = np.zeros(Dm.shape, dtype=complex)
            mask = (Dm % D == 0)
            out[mask] = arcs_fhat(F, Dm[mask] // D)
            return out
        lamE = np.linalg.eigvalsh(gram(Lam, fE))[0]
        vals = []
        for rho in range(D):
            cls = Lam[Lam % D == rho]
            if len(cls) == 0:
                continue
            cl = (cls - rho) // D
            vals.append(np.linalg.eigvalsh(gram(cl, lambda Dm: arcs_fhat(F, Dm)))[0])
        if abs(lamE - min(vals)) > 1e-10:
            bad += 1
    return bad


def check5():
    errs = []
    for trial in range(10):
        n = 300
        Lam = np.sort(rng.choice(np.arange(1, n + 1), 60, replace=False))
        W = int(rng.integers(20, 80))
        Lp = int(rng.integers(1, W))
        F = random_arcs(int(rng.integers(1, 6)), float(rng.uniform(0.1, 0.9)))
        def fphi(Dm):
            return np.where(np.abs(Dm) <= Lp, (1 - np.abs(Dm) / (Lp + 1)), 0.0) * arcs_fhat(F, Dm)
        c = rng.standard_normal(len(Lam)) + 1j * rng.standard_normal(len(Lam))
        P = gram(Lam, fphi)                  # P[a,b] = phi^(Lam_b - Lam_a)
        full = np.real(np.conj(c) @ P @ c)
        win = 0.0
        for th in range(W):
            j = (Lam - th) // W
            for jj in np.unique(j):
                sel = j == jj
                cs = c[sel]
                win += np.real(np.conj(cs) @ P[np.ix_(sel, sel)] @ cs)
        win /= W
        Dm = Lam[None, :] - Lam[:, None]
        Y = P * np.abs(Dm) / W
        yv = np.real(np.conj(c) @ Y @ c)
        errs.append(abs(full - win - yv) / max(1.0, abs(full)))
    return max(errs)


def check6():
    worst = -1.0
    for trial in range(60):
        n = 400
        N = int(rng.integers(10, 60))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        L = int(rng.integers(1, 15))
        gaps = np.diff(Lam)
        cl = np.concatenate([[0], np.cumsum(gaps > L)])
        J = np.bincount(cl).max()
        k = int(rng.integers(1, 8))
        m = float(rng.uniform(0.1, 0.9))
        F = random_arcs(k, m)
        T = gram(Lam, lambda Dm: arcs_fhat(F, Dm))
        same = cl[:, None] == cl[None, :]
        X = np.where(same, 0, T)
        normX = np.linalg.norm(X, 2)
        schur = np.abs(X).sum(axis=1).max()
        lam = np.linalg.eigvalsh(T)[0]
        Bmin = np.linalg.eigvalsh(np.where(same, T, 0))[0]
        # Lemma A4.0 chain: lam >= Bmin - ||X|| >= c_J(m) - schur
        ok = (normX <= schur + 1e-12) and (lam >= Bmin - normX - 1e-12) and (Bmin >= turan_c(J, m) - 1e-12)
        if not ok:
            worst = max(worst, 1.0)
    return worst < 0


def check7(n=1 << 13, p=0.6, seed=1):
    r = np.random.default_rng(seed)
    N = int(math.floor(n ** p))
    A = np.zeros(n + 1, bool)
    A[r.choice(np.arange(1, n + 1), N, replace=False)] = True
    eps = (1 - p) / 2
    M = int(math.floor(n ** (1 - p - eps)))
    s = math.ceil(4 / eps)
    w = 2 * M + 1
    worst, worst_by_s = 0, {}
    for D in range(1, n):
        rows = -(-(n + 1) // D)
        B = np.zeros(rows * D, np.int32)
        B[: n + 1] = A
        B = B.reshape(rows, D)                       # column rho = residue class rho, consecutive class elements down the rows
        c = np.vstack([np.zeros((1, D), np.int32), np.cumsum(B, axis=0)])
        if rows <= w:
            mx = int(c[-1].max())
        else:
            mx = int((c[w:] - c[:-w]).max())
        worst = max(worst, mx)
    # exponents of A4.3: largest number of points in an AP segment of J terms, J = 2..6, D = 1 and all D
    seg = {}
    for J in (2, 3, 5, 9):
        best1, bestall = 0, 0
        for D in range(1, n):
            rows = -(-(n + 1) // D)
            B = np.zeros(rows * D, np.int32)
            B[: n + 1] = A
            B = B.reshape(rows, D)
            c = np.vstack([np.zeros((1, D), np.int32), np.cumsum(B, axis=0)])
            mx = int(c[-1].max()) if rows <= J else int((c[J:] - c[:-J]).max())
            bestall = max(bestall, mx)
            if D == 1:
                best1 = mx
        seg[J] = (best1, bestall)
    return N, M, s, worst, seg


if __name__ == "__main__":
    print("1. min (1-sinc x)/(min(x^2,1)/12) on grid:", check1())
    w, rec, adv, arec = check2()
    print(f"2. Fejer tail / (3k/(pi(L+1))): random max {w:.4f} at (k,m,L)={rec}; adversarial max {adv:.4f} at (k,L,h(L+1))={arec}")
    print("3. A2.2 lambda_min vs bound (l, m, lam, bound, ok):")
    for t in check3():
        print("   ", t[0], t[1], f"{t[2]:.3e}", f"{t[3]:.3e}", t[4])
    print("4. A0.1(b) residue-class identity: number of mismatches =", check4())
    print("5. A4.4 window identity: max relative error =", f"{check5():.2e}")
    print("6. A4.0 chain lam >= B_min - ||X||, ||X|| <= Schur, B_min >= c_J: all ok =", check6())
    N, M, s, worst, seg = check7()
    print(f"7. n=8192, p=0.6: N={N}, M={M}, s={s}; max #A in AP segments of 2M+1 terms (all D,rho) = {worst}")
    print("   max #A in AP segments of J terms, (D=1, all D):", seg)
