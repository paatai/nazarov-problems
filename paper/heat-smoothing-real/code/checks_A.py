"""Hostile-audit checks for constructor_A.md (heat-smoothing-real). Evidence only.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 checks_A.py > checks_A.out
Sections:
  1 Clarkson's two inequalities (exact forms used in Lemma 3.8) on random weighted vectors
  2 Lemma 3.8 on random real/complex g, plus local maximisation (small n)
  3 Lemma 3.1 identities
  4 Stein sector |arg z| <= pi min(1/p,1/p'): local maximisation of ||e^{-z Delta} f||_p/||f||_p (n = 1, 2, 3)
  5 resolvent bound of Thm 0.3 (ii) on the rays, and ||t Delta e^{-t Delta}||_p <= 1/sin(theta_p)
  6 Thm 3.5: norm of P -> P(e^{-t}) on span{x^d..x^{d+m}} in C[-1,1] (LP) vs T_m(3) e^{-dt/2};
    exact L^infty norm of e^{-t Delta} on the band (symmetric LP, any n) vs the same bound
  7 Remark 3.4': L^infty Bernstein example g = T_k(mean y)
  8 Prop 2.3: beta_p <= K_p, theta_p^EI = pi (2 - alpha_p)
  9 Thms 3.2/3.3: local maximisation of e^{dt}||e^{-t Delta} f||_p/||f||_p on top tails vs K_p^{n-d}
 10 Cor 3.10: the displayed inequality chain, numerically
"""
import numpy as np
from math import comb
from scipy.optimize import minimize, linprog

rng = np.random.default_rng(20261209)


def walsh_matrix(n):
    N = 2 ** n
    x = np.array([[1 - 2 * ((s >> i) & 1) for i in range(n)] for s in range(N)])  # points
    S = x.copy()  # subsets encoded the same way (bit i set <-> i in S)
    W = np.ones((N, N))
    for i in range(n):
        Si = np.array([(s >> i) & 1 for s in range(N)])
        W *= np.where(Si[None, :] == 1, x[:, i][:, None], 1)
    sizes = np.array([bin(s).count("1") for s in range(N)])
    return x, W, sizes  # f = W @ a (a = Walsh coefficients)


def lpnorm(v, p):
    return np.mean(np.abs(v) ** p) ** (1 / p)


def section1():
    print("== 1 Clarkson inequalities (random weighted vectors, 20000 trials per p)")
    for p in [1.05, 1.25, 1.5, 1.9, 2.0, 2.5, 3, 4, 6, 10]:
        worst = 0.0
        for _ in range(20000):
            m = rng.integers(2, 6)
            w = rng.random(m); w /= w.sum()
            u = rng.standard_normal(m) + (1j * rng.standard_normal(m) if rng.random() < 0.5 else 0)
            v = rng.standard_normal(m) * rng.random() * 3 + (1j * rng.standard_normal(m) if rng.random() < 0.5 else 0)
            nu = lambda z: (w @ np.abs(z) ** p) ** (1 / p)
            if p >= 2:
                lhs = nu((u + v) / 2) ** p + nu((u - v) / 2) ** p
                rhs = 0.5 * (nu(u) ** p + nu(v) ** p)
            else:
                q = p / (p - 1)
                lhs = nu((u + v) / 2) ** q + nu((u - v) / 2) ** q
                rhs = (0.5 * nu(u) ** p + 0.5 * nu(v) ** p) ** (q - 1)
            worst = max(worst, lhs / rhs)
        print(f"  p={p:5}: max LHS/RHS = {worst:.6f}")


def section2():
    print("== 2 Lemma 3.8: ||Dg||^r + ||(n-D)g||^r <= n^r ||g||^r")
    for n in [3, 5, 8, 10]:
        x, W, sizes = walsh_matrix(n)
        for p in [1.1, 1.5, 3, 6]:
            r = max(p, p / (p - 1))
            worst = 0
            for _ in range(300):
                a = rng.standard_normal(2 ** n) * np.exp(-rng.random() * 3 * rng.random(2 ** n))
                if rng.random() < 0.5:
                    a = a + 1j * rng.standard_normal(2 ** n)
                g = W @ a; Dg = W @ (sizes * a); Eg = W @ ((n - sizes) * a)
                worst = max(worst, (lpnorm(Dg, p) ** r + lpnorm(Eg, p) ** r) / (n ** r * lpnorm(g, p) ** r))
            print(f"  n={n:2} p={p}: max ratio over random g = {worst:.6f}")
    # local maximisation, real g
    for n in [3, 4, 5]:
        x, W, sizes = walsh_matrix(n)
        for p in [1.25, 4]:
            r = max(p, p / (p - 1))
            def negratio(a):
                g = W @ a; Dg = W @ (sizes * a); Eg = W @ ((n - sizes) * a)
                return -(lpnorm(Dg, p) ** r + lpnorm(Eg, p) ** r) / (n ** r * lpnorm(g, p) ** r)
            best = 0
            for _ in range(20):
                res = minimize(negratio, rng.standard_normal(2 ** n), method="Nelder-Mead",
                               options={"maxiter": 20000, "xatol": 1e-10, "fatol": 1e-13})
                best = max(best, -res.fun)
            print(f"  n={n} p={p}: local max of ratio = {best:.8f} (expect sup 1: g=1 or g=w_[n])")


def section3():
    print("== 3 Lemma 3.1 identities (n=7, k=3)")
    n, k = 7, 3
    x, W, sizes = walsh_matrix(n)
    wn = np.prod(x, axis=1)
    a = rng.standard_normal(2 ** n) * (sizes >= n - k)
    f = W @ a; g = wn * f
    ag = np.linalg.solve(W, g)
    print("  max |coef of g| above degree k:", np.abs(ag[sizes > k]).max())
    t = 0.37
    lhs = wn * (W @ (np.exp(-t * sizes) * a)); rhs = np.exp(-n * t) * (W @ (np.exp(t * sizes) * ag))
    print("  ||w e^{-tD} f - e^{-nt} e^{tD} g||_inf =", np.abs(lhs - rhs).max())
    lhs = wn * (W @ (sizes * a)); rhs = W @ ((n - sizes) * ag)
    print("  ||w D f - (n-D) g||_inf =", np.abs(lhs - rhs).max())


def section4():
    print("== 4 Stein sector: max ||e^{-z D} f||_p/||f||_p for z = t e^{i theta_p}, theta_p = pi min(1/p,1/p')")
    for n in [1, 2, 3]:
        x, W, sizes = walsh_matrix(n)
        for p in [1.25, 1.5, 3, 6]:
            th = np.pi * min(1 / p, 1 - 1 / p)
            out = []
            for fac in [1.0, 1.15]:
                worst = 0
                for t in [0.05, 0.3, 1.0]:
                    z = t * np.exp(1j * th * fac)
                    mult = np.exp(-z * sizes)
                    def neg(c):
                        a = c[: 2 ** n] + 1j * c[2 ** n:]
                        return -lpnorm(W @ (mult * a), p) / lpnorm(W @ a, p)
                    for _ in range(6):
                        res = minimize(neg, rng.standard_normal(2 ** (n + 1)), method="Nelder-Mead",
                                       options={"maxiter": 8000, "xatol": 1e-10, "fatol": 1e-13})
                        worst = max(worst, -res.fun)
                out.append(worst)
            print(f"  n={n} p={p}: angle theta_p: max ratio {out[0]:.8f};  angle 1.15 theta_p: {out[1]:.8f}")


def section5():
    print("== 5 resolvent on rays z = r e^{i(pi/2 - theta/2)} and ||t D e^{-tD}||, n=3")
    n = 3
    x, W, sizes = walsh_matrix(n)
    for p in [1.5, 4]:
        th = np.pi * min(1 / p, 1 - 1 / p); phi = np.pi / 2 - th / 2
        for r in [0.2, 1.0, 3.0]:
            z = r * np.exp(1j * phi); mult = 1 / (z - sizes)
            def neg(c):
                a = c[: 2 ** n] + 1j * c[2 ** n:]
                return -lpnorm(W @ (mult * a), p) / lpnorm(W @ a, p)
            worst = max(-minimize(neg, rng.standard_normal(2 ** (n + 1)), method="Nelder-Mead",
                                  options={"maxiter": 8000}).fun for _ in range(6))
            print(f"  p={p} r={r}: max ||(z-D)^-1 f||/||f|| = {worst:.5f}  bound 1/(r sin(theta/2)) = {1 / (r * np.sin(th / 2)):.5f}")
        for t in [0.1, 0.5, 2.0]:
            mult = t * sizes * np.exp(-t * sizes)
            def neg(c):
                return -lpnorm(W @ (mult * c), p) / lpnorm(W @ c, p)
            worst = max(-minimize(neg, rng.standard_normal(2 ** n), method="Nelder-Mead",
                                  options={"maxiter": 8000}).fun for _ in range(6))
            print(f"  p={p} t={t}: max ||t D e^(-tD) f||/||f|| (real f) = {worst:.5f}  bound 1/sin(theta_p) = {1 / np.sin(th):.5f}")


def cheb(m, x):
    return np.cosh(m * np.arccosh(x)) if x >= 1 else np.cos(m * np.arccos(x))


def krawtchouk(n, M):
    K = np.zeros((M + 1, n + 1))
    j = np.arange(n + 1)
    K[0] = 1
    if M >= 1:
        K[1] = n - 2 * j
    for m in range(1, M):
        K[m + 1] = ((n - 2 * j) * K[m] - (n - m + 1) * K[m - 1]) / (m + 1)
    return K


def section6():
    print("== 6 Thm 3.5: band functional norm (LP on grid of [-1,1]) and exact symmetric L^inf norm vs T_m(3) e^{-dt/2}")
    xs = np.linspace(-1, 1, 8001)
    for d in [1, 3, 8, 20]:
        for m in [0, 1, 2, 3]:
            row = []
            for t in [0.05, 0.3, 1.0, 3.0]:
                js = np.arange(d, d + m + 1)
                A = xs[None, :] ** js[:, None]
                b = np.exp(-t * js)
                Aeq = np.hstack([A, -A]); c = np.ones(2 * len(xs))
                res = linprog(c, A_eq=Aeq, b_eq=b, bounds=(0, None), method="highs")
                val = res.fun if res.status == 0 else np.nan
                bound = cheb(m, 3.0) * np.exp(-d * t / 2)
                row.append(f"t={t}: {val:.4g}/{bound:.4g}")
            print(f"  d={d:2} m={m}: (LP norm)/(bound) " + "; ".join(row))
    # exact L^inf operator norm on the band for symmetric reduction (sup attained at x = 1 by translation + symmetrisation)
    for n, d, m in [(12, 3, 1), (12, 3, 2), (30, 8, 2), (60, 20, 3)]:
        K = krawtchouk(n, d + m)
        B = K[d: d + m + 1].T  # (n+1) x (m+1), F = B c
        B = B / np.abs(B).max(axis=0)  # column scaling (LP conditioning); value unchanged
        row = []
        for t in [0.05, 0.3, 1.0]:
            obj = -(np.exp(-t * np.arange(d, d + m + 1)) * B[0])  # (e^{-tD}F)(j=0)
            A_ub = np.vstack([B, -B]); b_ub = np.ones(2 * (n + 1))
            res = linprog(obj, A_ub=A_ub, b_ub=b_ub, bounds=(None, None), method="highs")
            row.append(f"t={t}: {-res.fun:.4g}/{cheb(m, 3.0) * np.exp(-d * t / 2):.4g}")
        print(f"  L^inf, n={n} band [{d},{d + m}]: (exact norm)/(bound) " + "; ".join(row))


def section7():
    print("== 7 Remark 3.4': g = T_k(mean y), k = round(pi/arccos(1-2/n))")
    for n in [10, 30, 100, 1000, 10 ** 4, 10 ** 6]:
        beta = np.arccos(1 - 2 / n); k = int(round(np.pi / beta))
        val = n / 2 * (1 - np.cos(k * beta))
        print(f"  n={n}: k={k} (pi/2 sqrt n = {np.pi / 2 * np.sqrt(n):.2f}), Delta g(1) = {val:.6f}, n - 1/4 = {n - 0.25}")
    # direct cube check, n = 10
    n = 10
    x, W, sizes = walsh_matrix(n)
    beta = np.arccos(1 - 2 / n); k = int(round(np.pi / beta))
    s = x.mean(axis=1)
    g = np.array([cheb(k, v) for v in s])
    a = np.linalg.solve(W, g)
    Dg = W @ (sizes * a)
    print(f"  n=10 cube: k={k}, max|coef| above degree k = {np.abs(a[sizes > k]).max():.2e}, ||g||_inf = {np.abs(g).max():.6f},"
          f" ||Dg||_inf = {np.abs(Dg).max():.6f}, n-1/4 = {n - 0.25}")
    # small k: lower bound n sin^2(k beta/2) >= 4k^2/pi^2
    n = 400; beta = np.arccos(1 - 2 / n)
    print("  n=400, small k: n sin^2(k beta/2) vs 4k^2/pi^2:",
          [(k, round(n * np.sin(k * beta / 2) ** 2, 3), round(4 * k * k / np.pi ** 2, 3)) for k in [1, 3, 10, 20, 31]])


def section8():
    print("== 8 Prop 2.3: beta_p <= K_p and theta_p^EI = pi(2-alpha_p)")
    worst = -1
    for p in np.concatenate([np.linspace(1.001, 2, 400), np.linspace(2, 200, 2000)]):
        thEI = 2 * np.arcsin(2 * np.sqrt(p - 1) / p)
        alpha = 1 + 2 / np.pi * np.arctan(abs(p - 2) / (2 * np.sqrt(p - 1)))
        beta = np.pi / thEI; K = max(np.sqrt(p - 1), 1 / np.sqrt(p - 1))
        worst = max(worst, beta - K)
        assert abs(thEI - np.pi * (2 - alpha)) < 1e-9
    print(f"  max(beta_p - K_p) over grid = {worst:.3e} (should be <= 0); identity theta = pi(2-alpha) holds on grid")


def section9():
    print("== 9 Thm 3.2/3.3: local max of e^{dt} ||e^{-tD} f||_p/||f||_p over f in T_d^n vs K_p^{n-d}; Thm 3.3 at d=n-1")
    n = 8
    x, W, sizes = walsh_matrix(n)
    for d in [6, 7]:
        idx = np.where(sizes >= d)[0]
        for p in [1.5, 4]:
            K = max(np.sqrt(p - 1), 1 / np.sqrt(p - 1))
            worst = 0
            for t in [0.05, 0.3, 1.0]:
                mult = np.exp(-t * (sizes[idx] - d))
                def neg(c):
                    return -lpnorm(W[:, idx] @ (mult * c), p) / lpnorm(W[:, idx] @ c, p)
                for _ in range(4):
                    res = minimize(neg, rng.standard_normal(len(idx)), method="L-BFGS-B")
                    worst = max(worst, -res.fun)
            line = f"  n={n} d={d} p={p}: max e^(dt)||e^(-tD)f||/||f|| = {worst:.5f}, K_p^(n-d) = {K ** (n - d):.5f}"
            if d == n - 1:
                def ratio(c):
                    return lpnorm(W[:, idx] @ (sizes[idx] * c), p) / lpnorm(W[:, idx] @ c, p)
                wmin = min(minimize(ratio, rng.standard_normal(len(idx)), method="L-BFGS-B").fun for _ in range(6))
                line += f"; min ||Df||/||f|| = {wmin:.6f} (Thm 3.3: >= n - B_p(1) = {n - 1})"
            print(line)


def section10():
    print("== 10 Cor 3.10 chain: is (c' theta n)^r/(r n^(r-1)) >= c'^r theta^(r-1) d / r ?  (n=100, c'=0.4)")
    n, cp = 100, 0.4
    for p in [1.5, 6]:
        r = max(p, p / (p - 1))
        for theta, d in [(0.25, 25), (0.25, 50), (0.25, 90)]:
            mid = (cp * theta * n) ** r / (r * n ** (r - 1))
            claimed = cp ** r * theta ** (r - 1) * d / r
            direct = (cp * d) ** r / (r * n ** (r - 1))
            lam = n - (n ** r - (cp * d) ** r) ** (1 / r)
            print(f"  p={p} theta={theta} d={d}: middle={mid:.4e} claimed={claimed:.4e} -> chain holds: {mid >= claimed};"
                  f" direct (c'd)^r/(r n^(r-1))={direct:.4e} >= claimed: {direct >= claimed - 1e-15}; lambda={lam:.4e}")


if __name__ == "__main__":
    import sys
    secs = [section1, section2, section3, section4, section5, section6, section7, section8, section9, section10]
    which = [int(a) for a in sys.argv[1:]] or list(range(1, 11))
    for i in which:
        secs[i - 1]()
