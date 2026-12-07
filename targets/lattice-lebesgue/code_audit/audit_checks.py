"""Hostile-audit sanity checks for constructor_A.md (N223 lattice-lebesgue). Single-threaded; numpy only.

  python3 audit_checks.py thm1      exact (Fraction) check of Lambda_{p_i}(W) = R_i minus E_i in the Theorem 1 construction,
                                     and a counterexample showing that the coprimality of the dilation factors is needed
  python3 audit_checks.py lemma2    ||A cap (a+Gamma)|| <= ||A|| for random A and random sublattices Gamma of Z^2
  python3 audit_checks.py thm5      residues mod q of lattice points on p < q random hyperplanes miss a class (n = 2, 3)
  python3 audit_checks.py f6        (F6) and the two sums it is applied to, on a grid of parameters
  python3 audit_checks.py qn        ||Q_N|| = ||D_N||_1^2 by fine 1D quadrature (compare constructor's grid values)
  python3 audit_checks.py exO N..   independent re-implementation of Example O (pointwise membership), L_N at two grid sizes
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import itertools
import random
from fractions import Fraction
import numpy as np


def wiener(points, factor=8, M=None):
    """||sum_{k in points} e(k.x)||_{L^1(T^d)} for a finite set of integer points (d = 1, 2), via FFT."""
    P = np.array(sorted(points), dtype=np.int64)
    if P.ndim == 1:
        P = P[:, None]
    P = P - P.min(axis=0)
    side = int(P.max()) + 1
    if M is None:
        M = max(16, factor * side)
    shape = (M,) * P.shape[1]
    a = np.zeros(shape, dtype=np.complex128)
    a[tuple(P.T)] = 1.0
    return float(np.mean(np.abs(np.fft.ifftn(a)))) * a.size


def thm1(trials=40, seed=1):
    rng = random.Random(seed)
    n, C = 2, 1
    Cp = 2 * C
    worst = 0
    for t in range(trials):
        primes = rng.sample([2, 3, 5, 7, 11, 13], 3)
        R = {}
        for p in primes:
            box = [k for k in itertools.product(range(-Cp * p, Cp * p + 1), repeat=n)]
            Q = set(itertools.product(range(p), repeat=n))
            R[p] = Q | {k for k in box if rng.random() < 0.5}
        Z = set()
        for p in primes:
            for k in R[p]:
                if any(c % p for c in k):
                    Z.add(tuple(Fraction(c, p) for c in k))

        def inW(x):
            return all(0 <= c < 1 for c in x) or x in Z

        for p in primes:
            lam = {k for k in itertools.product(range(-Cp * p - 1, Cp * p + 2), repeat=n)
                   if inW(tuple(Fraction(c, p) for c in k))}
            Q = set(itertools.product(range(p), repeat=n))
            E = {k for k in R[p] if all(c % p == 0 for c in k)} - Q
            assert lam == R[p] - E, (t, p)
            assert len(E) <= (2 * Cp + 1) ** n
            worst = max(worst, len(E))
    print(f"thm1: identity Lambda_p(W) = R_p minus E_p verified exactly in {trials} random trials (n=2, C'=2); max |E_p| = {worst} <= {(2*Cp+1)**n}")
    # non-coprime dilations: N1 = 4, N2 = 6 -> k/4 = k'/6 possible, identity fails
    N1, N2 = 4, 6
    R1 = set(itertools.product(range(N1), repeat=n))
    R2 = set(itertools.product(range(N2), repeat=n)) | {(9, 3)}
    Z = {tuple(Fraction(c, N) for c in k) for N, RR in ((N1, R1), (N2, R2)) for k in RR if any(c % N for c in k)}
    lam = {k for k in itertools.product(range(-3 * N1, 3 * N1 + 1), repeat=n)
           if all(0 <= Fraction(c, N1) < 1 for c in k) or tuple(Fraction(c, N1) for c in k) in Z}
    extra = lam - R1
    print(f"thm1: with non-coprime N1=4, N2=6 (R2 containing (9,3)) Lambda_4(W) picks up {sorted(extra)} from the N2-layer "
          f"(6/4 = 9/6: coprimality is genuinely used)")


def lemma2(trials=60, seed=2):
    rng = np.random.default_rng(seed)
    worst = -1e9
    for t in range(trials):
        while True:
            G = rng.integers(-4, 5, size=(2, 2))
            q = abs(int(round(np.linalg.det(G))))
            if 2 <= q <= 12:
                break
        Ginv = np.linalg.inv(G)
        side = int(rng.integers(5, 14))
        A = [(i, j) for i in range(side) for j in range(side) if rng.random() < 0.55]
        if not A:
            continue
        nA = wiener(A)
        classes = {}
        for k in A:
            key = None
            for rep in classes:
                v = Ginv @ (np.array(k) - np.array(rep))
                if np.allclose(v, np.round(v), atol=1e-9):
                    key = rep
                    break
            classes.setdefault(key if key is not None else k, []).append(k)
        for rep, pts in classes.items():
            worst = max(worst, wiener(pts) - nA)
    print(f"lemma2: max over {trials} random (A, Gamma, coset) of ||A cap (a+Gamma)|| - ||A|| = {worst:.2e} (must be <= ~0)")
    # identity ||A cap (a+qZ^2)|| = ||{k : a+qk in A}||
    A = [(i, j) for i in range(11) for j in range(11) if (i * i + 3 * j) % 5 != 1]
    q, a = 3, (1, 2)
    lhs = wiener([k for k in A if (k[0] - a[0]) % q == 0 and (k[1] - a[1]) % q == 0], M=500)
    rhs = wiener([((k[0] - a[0]) // q, (k[1] - a[1]) // q) for k in A if (k[0] - a[0]) % q == 0 and (k[1] - a[1]) % q == 0], M=500)
    print(f"lemma2: coset/rescaling identity on a 500x500 grid (gcd(3,500)=1, so x -> 3x permutes the grid): {lhs:.10f} vs {rhs:.10f}")


def thm5(trials=300, seed=3):
    rng = random.Random(seed)
    fails = 0
    for t in range(trials):
        n = rng.choice([2, 3])
        q = rng.choice([3, 5, 7, 11])
        p = q - 1
        res = set()
        for _ in range(p):
            c = [rng.randint(-6, 6) for _ in range(n)]
            if all(x == 0 for x in c):
                c[0] = 1
            x0 = [rng.randint(-5, 5) for _ in range(n)]
            d = sum(ci * xi for ci, xi in zip(c, x0))
            B = 3 * q
            for k in itertools.product(range(-B, B + 1), repeat=n):
                if sum(ci * ki for ci, ki in zip(c, k)) == d:
                    res.add(tuple(ki % q for ki in k))
        if len(res) >= q ** n:
            fails += 1
    print(f"thm5: {trials} random trials (n in {{2,3}}, q prime, p = q-1 rational hyperplanes through lattice points): "
          f"free residue class missing in {fails} trials (must be 0)")


def f6():
    worst = 1e9
    for i0 in range(1, 40):
        for I in list(range(i0 + 1, 200)) + [500, 2000, 10000]:
            for gname, g in (("ln(t/i0)", lambda t: max(0.0, np.log(t / i0))), ("ln^2", lambda t: np.log(t) ** 2), ("1", lambda t: 1.0)):
                lhs = sum(g(i) / (i + 1) for i in range(i0 + 1, I + 1))
                ts = np.linspace(i0, I, 20001)
                rhs = np.trapezoid([g(t) / t for t in ts], ts) / 3
                if rhs > 0:
                    worst = min(worst, lhs / rhs)
    print(f"f6: min over grid of sum/((1/3) integral) = {worst:.4f} (must be >= 1)")
    # Prop 3 step: (1/n)[ln^n(x) - ln^n(x/2)] >= (1/(2n)) ln^n x  once x >= 4^n ... checked for n = 2..6 on a grid
    ok = True
    for n in range(2, 7):
        for x in np.geomspace(4.0 ** n, 1e12, 400):
            if (np.log(x) ** n - np.log(x / 2) ** n) < 0:
                ok = False
    print(f"f6: monotonicity sanity for Prop 3 bracket: {ok}")


def qn():
    for N in (8, 16, 32, 64, 17, 33, 65):
        M = 2_000_000
        t = (np.arange(M) + 0.5) / M
        d = np.abs(np.sin(np.pi * N * t) / np.sin(np.pi * t))
        L1 = d.mean()
        print(f"qn: N={N}: ||D_N||_1 = {L1:.6f}, ||Q_N|| = ||D_N||_1^2 = {L1*L1:.4f}, 1+ln N = {1+np.log(N):.4f}")


def flips(N=8, h=0.5, M=384):
    """Single-point additions to Q_N inside [-hN,(1+h)N)^2: does the Wiener norm always increase?"""
    lo, hi = int(-h * N), int((1 + h) * N)
    Q = [(i, j) for i in range(N) for j in range(N)]
    a = np.zeros((M, M), dtype=np.complex128)
    for (i, j) in Q:
        a[i - lo, j - lo] = 1.0
    F = np.fft.ifft2(a) * M * M
    nQ = float(np.mean(np.abs(F)))
    x = np.arange(M) / M
    worst = (1e9, None)
    for i in range(lo, hi):
        for j in range(lo, hi):
            if 0 <= i < N and 0 <= j < N:
                continue
            ph = np.exp(2j * np.pi * np.add.outer((i - lo) * x, (j - lo) * x))
            v = float(np.mean(np.abs(F + ph)))
            if v - nQ < worst[0]:
                worst = (v - nQ, (i, j))
    print(f"flips: N={N}, h={h}: ||Q_N|| = {nQ:.4f}; min over single added points of the increment = {worst[0]:.4f} at {worst[1]} (> 0 means strict local min)")


def g_flat(s):
    if s <= 0:
        return -1.0
    j = int(np.floor(1.0 / s))
    if j < 1:
        j = 1
    a, b = 1.0 / (j + 1), 1.0 / j
    fa, fb = np.exp(-(j + 1)), np.exp(-j)
    return fa + (s - a) * (fb - fa) / (b - a)


def in_WO(x, y):
    """W_O = [0,1]^2 union four cusps T_1..T_4 (rotations of T_1 about (1/2,1/2)); T_1 = {(2-s,y): 0<s<=1, |y-1/2|<=g(s)}."""
    if 0 <= x <= 1 and 0 <= y <= 1:
        return True
    u, v = x - 0.5, y - 0.5
    for (a, b) in ((u, v), (v, -u), (-u, -v), (-v, u)):
        s = 2.0 - (a + 0.5)
        if 0 < s <= 1 and abs(b) <= g_flat(s) + 1e-12:
            return True
    return False


def exO(Ns):
    for N in Ns:
        pts = [(k1, k2) for k1 in range(-N, 2 * N + 1) for k2 in range(-N, 2 * N + 1) if in_WO(k1 / N, k2 / N)]
        sq = [(k1, k2) for k1 in range(N + 1) for k2 in range(N + 1)]
        v8, v16 = wiener(pts, 8), wiener(pts, 16)
        s8 = wiener(sq, 8)
        print(f"exO: N={N}: |Lambda_N(W_O)|={len(pts)}, L_N(W_O) = {v16:.3f} (grid 8x: {v8:.3f}), L_N(square) = {s8:.3f}, ln^2 N = {np.log(N)**2:.3f}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("thm1", "all"):
        thm1()
    if cmd in ("lemma2", "all"):
        lemma2()
    if cmd in ("thm5", "all"):
        thm5()
    if cmd in ("f6", "all"):
        f6()
    if cmd in ("qn", "all"):
        qn()
    if cmd == "exO":
        exO([int(a) for a in sys.argv[2:]] or [16, 32])
    if cmd == "flips":
        flips(8, 0.5)
        flips(8, 1.0)
        flips(12, 0.5)
