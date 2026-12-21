"""Evidence-only checks for the hostile audit of targets/rm-upper-tail/constructor_A.md.

(1) Lemma 3.1: in a k-cube, the number of chains of successive facets from the cube to an l-face is (k-l)!,
    and sum over facets tau containing rho of (k-1-l)! equals (k-l)!.
(2) Proposition 4.3 bookkeeping: with d = floor((kappa/4)^(1/k)) + 1,
    2(d-1)^k <= kappa/2, d > (kappa/4)^(1/k) >= kappa^(1/k)/2, and the Taylor tail
    sum_{n>d} (n+1)^(k-1) 2^(-n) <= C_k (d+2)^(k-1) 2^(-d).
(3) Corollary 4.5: ceil(kappa/B)^(1/j) >= (kappa/B)^(1/m) for 1 <= j <= m.
(4) Lemma 7.1 for Bargmann-Fock (K(x) = exp(-|x|^2/2)): smallest eigenvalue of the covariance of
    (F(0), grad F(0), F(w), grad F(w)) for |w| in a range, m = 2..4.
(5) Corollary 2S(a): m*alpha/(m+alpha) >= 1 iff alpha >= m/(m-1).
Run: nice -n 10 python3 audit_checks.py > audit_checks.out
"""
import itertools
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402


def faces_of_cube(k):
    # a face of [0,1]^k: for each coordinate a value in {0, 1, '*'} ('*' = free)
    return list(itertools.product((0, 1, "*"), repeat=k))


def dim(face):
    return sum(1 for c in face if c == "*")


def is_facet_of(tau, sigma):
    # tau is a facet of sigma: fixes exactly one free coordinate of sigma
    if dim(tau) != dim(sigma) - 1:
        return False
    diff = [i for i in range(len(sigma)) if sigma[i] != tau[i]]
    return len(diff) == 1 and sigma[diff[0]] == "*"


def check_chains(kmax=5):
    ok = True
    for k in range(1, kmax + 1):
        F = faces_of_cube(k)
        top = tuple("*" for _ in range(k))
        memo = {}

        def chains(sig, rho):
            key = (sig, rho)
            if key in memo:
                return memo[key]
            if sig == rho:
                return 1
            total = 0
            for tau in F:
                if is_facet_of(tau, sig):
                    total += chains(tau, rho)
            memo[key] = total
            return total

        for rho in F:
            l = dim(rho)
            if l < 1:
                continue
            c = chains(top, rho)
            if c != math.factorial(k - l):
                ok = False
                print(f"  chains FAIL k={k} rho={rho}: {c} vs {math.factorial(k - l)}")
            facets_through = sum(1 for tau in F if is_facet_of(tau, top) and all(
                (tau[i] == "*") or (tau[i] == rho[i]) for i in range(k)))
            if l <= k - 1 and facets_through * math.factorial(k - 1 - l) != math.factorial(k - l):
                ok = False
                print(f"  facet-sum FAIL k={k} rho={rho}")
    print(f"(1) chain counts (k-l)! for k<=5: {'OK' if ok else 'FAIL'}")


def check_prop43(kmax=6, kappa_max=200000):
    ok = True
    for k in range(2, kmax + 1):
        Ck = sum((1 + j) ** (k - 1) * 2.0 ** (-j) for j in range(400))
        for kappa in range(1, kappa_max + 1):
            d = int(math.floor((kappa / 4.0) ** (1.0 / k) + 1e-12)) + 1
            while (d - 1) ** k > kappa / 4.0:
                d -= 1
            while d ** k <= kappa / 4.0:
                d += 1
            if not (2 * (d - 1) ** k <= kappa / 2.0 and d > (kappa / 4.0) ** (1.0 / k)
                    and (kappa / 4.0) ** (1.0 / k) >= kappa ** (1.0 / k) / 2 - 1e-12):
                ok = False
                print(f"  degree FAIL k={k} kappa={kappa} d={d}")
                break
        for d in range(1, 300):
            tail = sum((n + 1) ** (k - 1) * 2.0 ** (-n) for n in range(d + 1, d + 2000))
            if tail > Ck * (d + 2) ** (k - 1) * 2.0 ** (-d) * (1 + 1e-12):
                ok = False
                print(f"  Taylor tail FAIL k={k} d={d}")
                break
    print(f"(2) Prop 4.3 degree and Taylor-tail inequalities (k<=6, kappa<=2e5, d<300): {'OK' if ok else 'FAIL'}")


def check_cor45(mmax=6, Bs=(1, 3, 17, 1000), kappa_max=5000):
    ok = True
    for m in range(2, mmax + 1):
        for B in Bs:
            for j in range(1, m + 1):
                for kappa in range(1, kappa_max + 1):
                    lhs = math.ceil(kappa / B) ** (1.0 / j)
                    rhs = (kappa / B) ** (1.0 / m)
                    if lhs < rhs - 1e-12:
                        ok = False
                        print(f"  FAIL m={m} B={B} j={j} kappa={kappa}")
                        break
    print(f"(3) Cor 4.5 exponent inequality: {'OK' if ok else 'FAIL'}")


def bf_cov(m, w):
    # covariance of (F(0), dF(0), F(w), dF(w)) for K(x) = exp(-|x|^2/2):
    # Cov(d^a F(x), d^b F(y)) = (-1)^{|b|} (d^{a+b} K)(x - y)
    x = -np.asarray(w, dtype=float)  # x - y with x = 0, y = w
    Kx = math.exp(-x @ x / 2)
    g = -x * Kx  # grad K
    H = (np.outer(x, x) - np.eye(m)) * Kx  # Hessian K
    n = m + 1
    C = np.zeros((2 * n, 2 * n))
    C[:n, :n] = np.eye(n)
    C[n:, n:] = np.eye(n)
    B = np.zeros((n, n))
    B[0, 0] = Kx
    B[0, 1:] = -g  # Cov(F(0), d_j F(w)) = -d_j K(0 - w)
    B[1:, 0] = g  # Cov(d_i F(0), F(w)) = d_i K(0 - w)
    B[1:, 1:] = -H  # Cov(d_i F(0), d_j F(w)) = -d_i d_j K(0 - w)
    C[:n, n:] = B
    C[n:, :n] = B.T
    return C


def check_lemma71():
    rng = np.random.default_rng(1)
    lines = []
    for m in (2, 3, 4):
        worst = (np.inf, None)
        for r in np.concatenate([np.linspace(0.02, 1, 50), np.linspace(1, 8, 50)]):
            for _ in range(20):
                u = rng.normal(size=m)
                u /= np.linalg.norm(u)
                lam = np.linalg.eigvalsh(bf_cov(m, r * u)).min()
                if lam < worst[0]:
                    worst = (lam, r)
        # small-|w| scaling: lambda_min ~ c |w|^p
        small = [(r, min(np.linalg.eigvalsh(bf_cov(m, r * np.eye(m)[0])).min(), 1.0)) for r in (0.4, 0.2, 0.1, 0.05)]
        lines.append(f"    m={m}: min eigenvalue over |w| in [0.02,8] = {worst[0]:.3e} (at |w|={worst[1]:.3f}); "
                     + "along e_1: " + ", ".join(f"|w|={r}: {v:.2e}" for r, v in small))
    print("(4) Lemma 7.1, Bargmann-Fock, smallest eigenvalue of Cov(F(0),grad F(0),F(w),grad F(w)) (positive = nondegenerate):")
    for s in lines:
        print(s)


def check_threshold():
    ok = True
    for m in range(2, 12):
        a0 = m / (m - 1)
        for a in np.linspace(0.05, 10, 2000):
            if (m * a / (m + a) >= 1 - 1e-12) != (a >= a0 - 1e-12):
                ok = False
        if abs(m * a0 / (m + a0) - 1) > 1e-12:
            ok = False
    print(f"(5) m*alpha/(m+alpha) >= 1 iff alpha >= m/(m-1), m=2..11: {'OK' if ok else 'FAIL'}; "
          f"Bargmann-Fock lower-tail exponent 2m/(m+2): " + ", ".join(f"m={m}: {2*m/(m+2):.3f}" for m in (2, 3, 4, 5)))


if __name__ == "__main__":
    check_chains()
    check_prop43()
    check_cor45()
    check_lemma71()
    check_threshold()
