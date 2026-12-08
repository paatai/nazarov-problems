"""Exact extremal constant for the H^2 "head" problem when F is an arc (or an R-periodic union of arcs).

K_P(rho) = sup |W^(0)| over W in L^2(T), ||W||_2 <= 1, int_F |W|^2 <= rho^2, spec W in {-m : m in P} u [0, inf).
Equivalently h = z^M W: n = |P| head terms at distances m in P below the target position M (constructor_A.md, Sec. 6.2).

Duality (upper bound for every t >= 0; exact by the S-lemma for two quadratic constraints):
    K_P(rho)^2 = min_t (1 + t rho^2) / I(t),   I(t) = inf { int (1 + t 1_F) |W|^2 : W^(0) = 1 }.
With O_t outer, |O_t|^2 = 1 + t 1_F, the infimum reduces to an (n+1)x(n+1) Gram matrix:
    Gamma_{d,d'} = sum_{s=0}^{min(d,d')} c_{d-s} c_{d'-s},  d, d' in {0} u P,  c_k = Taylor coeff. of O_t,
    I(t) = 1 / (Gamma^{-1})_{00}.
F = {|s| < 1/4} (half circle): O_t(z) = (1+t)^{1/4} exp(beta * arctan z), beta = log(1+t)/pi.
F_R = {s : R s mod 1 in (-1/4, 1/4)}: O_t(z) = O_t^{(half)}(z^R).
Single-threaded, mpmath only. Evidence only.
"""
import sys
import mpmath as mp


def outer_coeffs(t, K, R=1):
    beta = mp.log(1 + t) / mp.pi
    Kr = K // R
    e = [mp.mpf(1), beta]
    for k in range(1, Kr):
        e.append((beta * e[k] - (k - 1) * e[k - 1]) / (k + 1))
    pref = (1 + t) ** mp.mpf(0.25)
    c = [mp.mpf(0)] * (K + 1)
    for k in range(0, Kr + 1):
        if k * R <= K:
            c[k * R] = pref * e[k]
    return c


def I_of_t(t, P, R=1):
    depths = [0] + sorted(P)
    K = max(depths)
    c = outer_coeffs(t, K, R)
    n1 = len(depths)
    G = mp.matrix(n1, n1)
    for a in range(n1):
        for b in range(a, n1):
            da, db = depths[a], depths[b]
            s = mp.fsum(c[da - j] * c[db - j] for j in range(min(da, db) + 1))
            G[a, b] = s
            G[b, a] = s
    e0 = mp.matrix(n1, 1)
    e0[0] = 1
    x = mp.lu_solve(G, e0)
    return 1 / x[0]


def K_of_rho(rho, P, R=1):
    lam = -mp.log(rho)
    f = lambda u: mp.log(1 + mp.e ** u * rho ** 2) - mp.log(I_of_t(mp.e ** u, P, R))
    us = [mp.mpf(j) * (2 * lam + 10) / 40 for j in range(41)]
    vals = [f(u) for u in us]
    j = min(range(len(us)), key=lambda i: vals[i])
    lo, hi = us[max(j - 1, 0)], us[min(j + 1, len(us) - 1)]
    gr = (mp.sqrt(5) - 1) / 2
    a, b = lo, hi
    x1, x2 = b - gr * (b - a), a + gr * (b - a)
    f1, f2 = f(x1), f(x2)
    for _ in range(30):
        if f1 < f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - gr * (b - a)
            f1 = f(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + gr * (b - a)
            f2 = f(x2)
    return mp.sqrt(mp.e ** min(f1, f2, vals[j]))


PATTERNS = {
    "dense": lambda n: list(range(1, n + 1)),
    "lacunary": lambda n: [2 ** j for j in range(1, n + 1)],
    "onescale": lambda n: [2 ** (n + 1) - j for j in range(n)],
}

if __name__ == "__main__":
    mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    R = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    As = [2, 4, 8]
    print(f"# F = half circle, period R = {R}; dps = {mp.mp.dps}")
    print("# columns: pattern n  A  -log K(e^{-An})/n   [Lemma 2.5 bound: -(log K)/n >= A/4 - log(4en)]")
    for name, pat in PATTERNS.items():
        for n in range(1, nmax + 1):
            P = pat(n)
            row = []
            for A in As:
                rho = mp.e ** (-A * n)
                Kv = K_of_rho(rho, P, R)
                row.append(float(-mp.log(Kv) / n))
            print(name, n, " ".join(f"A={A}:{v:8.4f}" for A, v in zip(As, row)), flush=True)
