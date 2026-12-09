"""R6, R7: Chebyshev/Lagrange facts and vector-valued sanity checks.

(1) Lagrange interpolation at the Chebyshev extremal nodes s_j = cos(j pi/k): sum_j |l_j(rho)| = T_k(rho) for rho >= 1,
    and sum_j |l_j'(1)| = T_k'(1) = k^2  (exact rational arithmetic is not needed; mpmath at 50 digits).
(2) T_k(x) <= 2^{k-1} x^k for x >= 1 and T_k(e^t) <= e^{k^2 t}.
(3) R7 affine map: [sqrt(rho), 1] -> [-1, 1] sends rho to -(1 + 2 sqrt(rho)).
(4) Vector-valued checks on small cubes, X = l^infty_N and l^1_N, p in {1, 2, infinity}:
    R6: ||e^{-tD} f|| <= min(2^{n-d} e^{-dt}, e^{-(n-k^2)t}) ||f||  for spectrum in [d, n], k = n - d;
    R7: ||e^{-tD} f|| <= T_m(3) e^{-dt/2} ||f||                 for spectrum in [d, d+m].
Run: OMP_NUM_THREADS=1 nice -n 10 python3 r6_r7_chebyshev_checks.py > r6_r7_chebyshev_checks.txt
"""
import itertools
import mpmath as mp
import numpy as np

mp.mp.dps = 50
rng = np.random.default_rng(11)


def lagrange_checks():
    print("(1) Lagrange at Chebyshev extremal nodes")
    for k in [1, 2, 3, 5, 8, 13]:
        s = [mp.cos(j * mp.pi / k) for j in range(k + 1)]
        worst_val = mp.mpf(0)
        for rho in [mp.mpf(1), mp.mpf("1.01"), mp.mpf("1.5"), mp.mpf(3), mp.e]:
            tot = mp.mpf(0)
            for j in range(k + 1):
                lj = mp.mpf(1)
                for i in range(k + 1):
                    if i != j:
                        lj *= (rho - s[i]) / (s[j] - s[i])
                tot += abs(lj)
            worst_val = max(worst_val, abs(tot - mp.chebyt(k, rho)))
        dtot = mp.mpf(0)
        for j in range(k + 1):
            lj = lambda x, j=j: mp.fprod([(x - s[i]) / (s[j] - s[i]) for i in range(k + 1) if i != j])
            dtot += abs(mp.diff(lj, 1))
        print(f"  k={k:2d}: max|sum|l_j(rho)| - T_k(rho)| = {mp.nstr(worst_val, 5)};  sum|l_j'(1)| = {mp.nstr(dtot, 12)} (k^2={k*k})")


def chebyshev_bounds():
    print("(2) T_k(x) <= 2^{k-1} x^k (x>=1) and T_k(e^t) <= e^{k^2 t}")
    worst1, worst2 = 0.0, 0.0
    for k in range(1, 40):
        for x in np.linspace(1, 20, 400):
            worst1 = max(worst1, float(mp.chebyt(k, x) / (mp.mpf(2) ** (k - 1) * mp.mpf(x) ** k)))
        for t in np.concatenate([np.logspace(-8, 1, 300)]):
            worst2 = max(worst2, float(mp.log(mp.chebyt(k, mp.e ** t)) / (k * k * t)))
    print(f"  max T_k(x)/(2^(k-1) x^k) = {worst1:.6f};  max log T_k(e^t)/(k^2 t) = {worst2:.6f}")


def affine_map():
    print("(3) R7 map: u0 = (rho - (1+sqrt(rho))/2)/((1-sqrt(rho))/2) + (1+2 sqrt(rho)) (should be 0)")
    for rho in [0.01, 0.3, 0.9]:
        sr = np.sqrt(rho)
        u0 = (rho - (1 + sr) / 2) / ((1 - sr) / 2)
        print(f"  rho={rho}: u0={u0:.12f}, -(1+2 sqrt rho)={-(1+2*sr):.12f}")


def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)


def vec_checks():
    print("(4) vector-valued random checks, worst ratio (observed / bound) over samples")
    n = 6
    X = cube(n)
    subsets = list(itertools.product([0, 1], repeat=n))
    W = np.array([[np.prod(x[np.array(sb, dtype=bool)]) for sb in subsets] for x in X])
    sizes = np.array([sum(sb) for sb in subsets])
    N = 5
    def lpnorm(F, p, xnorm):
        vals = np.max(np.abs(F), axis=1) if xnorm == "inf" else np.sum(np.abs(F), axis=1)
        return vals.max() if p == np.inf else np.mean(vals ** p) ** (1 / p)
    for xnorm in ["inf", "one"]:
        for p in [1.0, 2.0, np.inf]:
            w6, w7 = 0.0, 0.0
            for _ in range(300):
                d = rng.integers(1, n)  # k = n - d >= 1 and m >= 1: the homogeneous cases are equalities
                k = n - d
                A = rng.normal(size=(len(subsets), N)) * (sizes >= d)[:, None]
                F = W @ A
                m = rng.integers(1, n - d + 1)
                B = rng.normal(size=(len(subsets), N)) * ((sizes >= d) & (sizes <= d + m))[:, None]
                G = W @ B
                for t in [0.01, 0.1, 0.5, 2.0]:
                    E = np.exp(-t * sizes)[:, None]
                    r6 = lpnorm(W @ (E * A), p, xnorm) / lpnorm(F, p, xnorm)
                    b6 = min(2.0 ** k * np.exp(-d * t), np.exp(-(n - k * k) * t))
                    w6 = max(w6, r6 / b6)
                    r7 = lpnorm(W @ (E * B), p, xnorm) / lpnorm(G, p, xnorm)
                    b7 = float(mp.chebyt(m, 3)) * np.exp(-d * t / 2)
                    w7 = max(w7, r7 / b7)
            print(f"  X=l^{xnorm}_{N}, p={p}: R6 worst observed/bound = {w6:.4f}; R7 worst observed/bound = {w7:.4f}")


if __name__ == "__main__":
    lagrange_checks()
    chebyshev_bounds()
    affine_map()
    vec_checks()
