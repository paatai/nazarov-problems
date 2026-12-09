"""Numerical checks of elementary steps of the paper (evidence only; numpy only, <= 2 threads).

  1. 1 - sin(x)/x >= min(x^2, 1)/12                         (proof of Lemma 8.1)
  2. Fejer tail ||chi_F - sigma_L chi_F||^2 <= 3k/(pi(L+1)) for F a union of k arcs   (Lemma 8.1)
  3. lambda(E, {0,...,l-1}) <= gamma_l m^(2l-1) for the arc E = [-m/2, m/2]   (Theorem 1.4(c))
  4. C({Dx in F}, Lambda) = max over residues rho of C(F, Lambda'_rho)        (Lemma 2.1)
  5. window identity int phi|f|^2 = (1/W) sum_b int phi|f_b|^2 + <Yc, c>      (proof of Theorem 1.10)
  6. lambda(F, Lambda) >= B_min - ||X||, ||X|| <= Schur row sum, B_min >= c_J(m)  (Lemmas 2.3, 2.4)
  7. local sparsity of one sample A_n (n = 8192, p = 0.6): maximal number of points of A_n in AP
     segments of W = floor(n^((1-p)/2)) terms (all differences D), against s = floor(2(1+p)/(1-p)) + 1
     (Theorem 1.6 with eps = (1-p)/2), and in AP segments of J terms, D = 1 and all D (Theorem 1.8)
  8. Lemma 2.4(b) in the form lambda(F, Lambda) >= min over clusters of lambda(F, cluster) - k sigma/pi,
     and |chi_F^(r)| <= k/(pi |r|) (Lemma 2.2), for synthetic clustered sets Lambda
  9. the bound |<Yc, c>| <= (2L/W)||c||^2 for the matrix Y of the window identity, 2L <= W
     (proof of Theorem 1.10): largest ratio ||Y|| / (2L/W)

Usage: python3 checks.py > checks.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import math
import numpy as np

rng = np.random.default_rng(20261207)


def arcs_fhat(arcs, r):
    """chi_F^(r) = int_F e^{-2 pi i r x} dx for F a union of disjoint arcs [a, b] (b may exceed 1)."""
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    for a, b in arcs:
        with np.errstate(divide="ignore", invalid="ignore"):
            v = (np.exp(-2j * np.pi * r * a) - np.exp(-2j * np.pi * r * b)) / (2j * np.pi * r)
        v = np.where(r == 0, b - a, v)
        out += v
    return out


def random_arcs(k, m):
    """k disjoint arcs of total length m, random positions and random lengths."""
    lens = rng.dirichlet(np.ones(k)) * m
    gaps = rng.dirichlet(np.ones(k)) * (1 - m)
    x = rng.random()
    arcs = []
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
    ratio = (1 - np.sin(x) / x) / (np.minimum(x ** 2, 1) / 12)
    return float(ratio.min()), float(x[np.argmin(ratio)])


def tail_sq(arcs, L, m):
    nu = np.arange(1, L + 1)
    c = np.abs(arcs_fhat(arcs, nu)) ** 2
    low = 2 * np.sum(c)                      # sum over 0 < |nu| <= L of |chi^(nu)|^2
    w = 2 * np.sum((nu / (L + 1)) ** 2 * c)  # damped part
    high = (m - m * m) - low                 # Parseval: sum over nu != 0 of |chi^(nu)|^2 = m - m^2
    return w + high


def check2():
    worst, rec = 0.0, None
    for trial in range(400):
        k = int(rng.integers(1, 200))
        m = float(rng.uniform(0.02, 0.98))
        L = int(rng.integers(1, 3000))
        r = tail_sq(random_arcs(k, m), L, m) / (3 * k / (np.pi * (L + 1)))
        if r > worst:
            worst, rec = r, (k, round(m, 4), L)
    adv, arec = 0.0, None
    for k in (1, 2, 5, 20, 100):
        for L in (5, 50, 500):
            for h in np.geomspace(0.05 / (L + 1), 5.0 / (L + 1), 25):
                if k * h >= 0.99:
                    continue
                arcs = [(i / k + 0.1234 / k, i / k + 0.1234 / k + h) for i in range(k)]
                arcs2 = [(math.sqrt(2) * i % 1.0, (math.sqrt(2) * i % 1.0) + h) for i in range(k)]
                for A in (arcs, arcs2):
                    s = sorted(a for a, _ in A)
                    if any((s[i + 1] - s[i]) < h for i in range(len(s) - 1)) or (s[0] + 1 - s[-1]) < h:
                        continue
                    r = tail_sq(A, L, k * h) / (3 * k / (np.pi * (L + 1)))
                    if r > adv:
                        adv, arec = r, (k, L, round(float(h * (L + 1)), 4))
    return worst, rec, adv, arec


def check3():
    out = []
    for l in range(2, 8):
        for m in (0.1, 0.25, 0.5):
            T = gram(np.arange(l), lambda D: arcs_fhat([(-m / 2, m / 2)], D))
            lam = np.linalg.eigvalsh(T)[0]
            bound = np.pi ** (2 * l - 2) * m ** (2 * l - 1) / ((2 * l - 1) * math.comb(2 * l - 2, l - 1))
            out.append((l, m, lam, bound, bool(lam <= bound * (1 + 1e-9))))
    return out


def check4():
    bad = 0
    for trial in range(30):
        n = int(rng.integers(30, 120))
        N = int(rng.integers(5, 25))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        D = int(rng.integers(2, 9))
        F = random_arcs(int(rng.integers(1, 4)), float(rng.uniform(0.1, 0.8)))

        def fE(Dm):
            out = np.zeros(Dm.shape, dtype=complex)
            mask = (Dm % D == 0)
            out[mask] = arcs_fhat(F, Dm[mask] // D)
            return out
        lamE = np.linalg.eigvalsh(gram(Lam, fE))[0]
        vals = []
        for rho in range(D):
            cls = Lam[Lam % D == rho]
            if len(cls):
                vals.append(np.linalg.eigvalsh(gram((cls - rho) // D, lambda Dm: arcs_fhat(F, Dm)))[0])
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
        P = gram(Lam, fphi)
        full = np.real(np.conj(c) @ P @ c)
        win = 0.0
        for b in range(int(Lam.min()) - W + 1, int(Lam.max()) + 1):
            sel = (Lam >= b) & (Lam <= b + W - 1)
            if sel.any():
                cs = c[sel]
                win += np.real(np.conj(cs) @ P[np.ix_(sel, sel)] @ cs)
        win /= W
        Dm = Lam[None, :] - Lam[:, None]
        yv = np.real(np.conj(c) @ (P * np.abs(Dm) / W) @ c)
        errs.append(abs(full - win - yv) / max(1.0, abs(full)))
    return max(errs)


def check6():
    ok_all = True
    for trial in range(60):
        n = 400
        N = int(rng.integers(10, 60))
        Lam = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False))
        G = int(rng.integers(2, 16))
        cl = np.concatenate([[0], np.cumsum(np.diff(Lam) >= G)])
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
        ok = (normX <= schur + 1e-12) and (lam >= Bmin - normX - 1e-12) and (Bmin >= turan_c(J, m) - 1e-12)
        ok_all = ok_all and ok
    return ok_all


def seg_max(A, n, J):
    """max over D >= 1 and y of #(A cap {y + iD : 0 <= i < J}); also the value for D = 1."""
    best1, bestall = 0, 0
    for D in range(1, n):
        rows = -(-(n + 1) // D)
        B = np.zeros(rows * D, np.int32)
        B[: n + 1] = A
        B = B.reshape(rows, D)                    # column rho: the residue class rho, in increasing order
        c = np.vstack([np.zeros((1, D), np.int32), np.cumsum(B, axis=0)])
        mx = int(c[-1].max()) if rows <= J else int((c[J:] - c[:-J]).max())
        bestall = max(bestall, mx)
        if D == 1:
            best1 = mx
    return best1, bestall


def check7(n=1 << 13, p=0.6, seed=1):
    r = np.random.default_rng(seed)
    N = int(math.floor(n ** p))
    A = np.zeros(n + 1, bool)
    A[r.choice(np.arange(1, n + 1), N, replace=False)] = True
    eps = (1 - p) / 2
    W = int(math.floor(n ** (1 - p - eps)))
    s = int(math.floor((1 + p) / eps)) + 1
    worst = seg_max(A, n, W)[1]
    seg = {J: seg_max(A, n, J) for J in (2, 3, 5, 9)}
    s1, s2 = int(math.floor(1 / (1 - p))), int(math.floor(2 / (1 - p)))
    return N, W, s, worst, seg, s1, s2


def check8():
    viol, worst = 0, np.inf
    for trial in range(300):
        s = int(rng.integers(1, 5))
        G = int(rng.integers(5, 200))
        k = int(rng.integers(1, 6))
        m = float(rng.uniform(0.1, 0.9))
        cl, x = [], 0
        for c in range(int(rng.integers(2, 25))):
            size = int(rng.integers(1, s + 1))
            if size > 1:
                span = int(rng.integers(size - 1, size - 1 + 3 * size))
                offs = np.sort(rng.choice(np.arange(span + 1), size=size, replace=False))
            else:
                offs = np.array([0])
            cl.append(x + offs)
            x = x + offs[-1] + G + int(rng.integers(0, 3 * G))
        L = np.concatenate(cl)
        F = random_arcs(k, m)
        T = gram(L, lambda Dm: arcs_fhat(F, Dm))
        T = (T + T.conj().T) / 2
        lam = np.linalg.eigvalsh(T)[0]
        blk = min(np.linalg.eigvalsh(T[np.ix_(np.isin(L, c), np.isin(L, c))])[0] for c in cl)
        sig = max(float(np.sum(1.0 / np.abs(L[np.abs(L - y) >= G] - y))) for y in L)
        bound = blk - k * sig / np.pi
        rr = np.arange(1, 2000)
        ok_decay = np.all(np.abs(arcs_fhat(F, rr)) <= k / (np.pi * rr) + 1e-12)
        if lam < bound - 1e-10 or not ok_decay:
            viol += 1
        worst = min(worst, lam - bound)
    return viol, worst


def check9():
    worst, rec = 0.0, None
    for trial in range(90):
        L = int(rng.integers(1, 40))
        W = int(rng.integers(2 * L, 6 * L + 2))
        n = int(rng.integers(W, 4 * W))
        dens = (1.0, 0.5, 0.1)[trial % 3]
        if dens == 1.0:
            Lam = np.arange(1, n + 1)
        else:
            Lam = np.sort(rng.choice(np.arange(1, n + 1), max(2, int(dens * n)), replace=False))
        k = int(rng.integers(1, 80))
        F = random_arcs(k, float(rng.uniform(0.05, 0.95)))

        def fphi(Dm):
            return np.where(np.abs(Dm) <= L, 1 - np.abs(Dm) / (L + 1), 0.0) * arcs_fhat(F, Dm)
        Dm = Lam[None, :] - Lam[:, None]
        Y = gram(Lam, fphi) * np.abs(Dm) / W
        nrm = float(np.abs(np.linalg.eigvalsh((Y + Y.conj().T) / 2)).max())
        r = nrm / (2 * L / W)
        if r > worst:
            worst, rec = r, (dens, n, W, L, k)
    return worst, rec


if __name__ == "__main__":
    v, x = check1()
    print(f"1. min over the grid of (1 - sin x/x)/(min(x^2,1)/12) = {v:.4f} (at x = {x:.4f})")
    w, rec, adv, arec = check2()
    print(f"2. Fejer tail / (3k/(pi(L+1))): random F max {w:.4f} at (k, m, L) = {rec}; "
          f"equal arcs max {adv:.4f} at (k, L, h(L+1)) = {arec}")
    print("3. (l, m, lambda(E, {0..l-1}), gamma_l m^(2l-1), ok):")
    for t in check3():
        print(f"   {t[0]} {t[1]} {t[2]:.3e} {t[3]:.3e} {t[4]}")
    print("4. residue-class identity: number of mismatches in 30 trials =", check4())
    print(f"5. window identity: max relative error in 10 trials = {check5():.2e}")
    print("6. lambda >= B_min - ||X||, ||X|| <= Schur row sum, B_min >= c_J(m), 60 trials: all ok =", check6())
    N, W, s, worst, seg, s1, s2 = check7()
    print(f"7. n = 8192, p = 0.6, N = {N}: W = {W}, s = {s}; max #(A cap AP segment of W terms) over all D = {worst}")
    print(f"   max #(A cap AP segment of J terms), (D = 1, all D): {seg}; s_1 = {s1}, s_2 = {s2}")
    viol, worst8 = check8()
    print(f"8. cluster bound, 300 trials: violations = {viol}, min(lambda - bound) = {worst8:.3e}")
    w9, rec9 = check9()
    print(f"9. window matrix Y, 90 trials: max ||Y||/(2L/W) = {w9:.4f} at (density, n, W, L, k) = {rec9}")
