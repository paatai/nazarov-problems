# Curated by Paata Ivanisvili
"""Independent tests of Theorems 3-6 and 11 on random functions.

All functions are polynomials (or polynomials times exponentials); the weight A is the smallest
nondecreasing sequence whose class contains the functions.
"""
import numpy as np
from math import e, log, factorial, comb, floor
from numpy.polynomial import polynomial as P
from scipy.optimize import linprog

rng = np.random.default_rng(11)
xs = np.linspace(0, 1, 1501)


def ders(c, J):
    out = []
    d = np.array(c, float)
    for j in range(J + 1):
        out.append(P.polyval(xs, d))
        d = P.polyder(d) if len(d) > 1 else np.zeros(1)
    return np.array(out)


def smallest_weight(norms, J):
    A, M, a = [], 1.0, 1e-6
    for j in range(1, J + 1):
        a = max(a, norms[j] / M)
        A.append(a)
        M *= a
    return np.array(A)


def quotient():
    K = 14
    worst_d, worst_a, worst_norm = 0, 0, 0
    for trial in range(400):
        deg = int(rng.integers(1, 7))
        f = rng.normal(size=deg + 1)
        h = rng.normal(size=deg + 1) * rng.choice([0.1, 1.0, 3.0])
        Dh = ders(h, 0)[0]
        h[0] += (abs(Dh.min()) + abs(Dh.max())) * rng.uniform(0.6, 2.0)
        f = f / np.abs(ders(f, 0)[0]).max()
        h = h / np.abs(ders(h, 0)[0]).max()
        F, H = ders(f, K), ders(h, K)
        b = np.abs(H[0]).min()
        if b < 0.02:
            continue
        nf, nh = np.abs(F).max(axis=1), np.abs(H).max(axis=1)
        A = smallest_weight(np.maximum(nf, nh), K)
        j = np.arange(1, K + 1)
        a = np.maximum.accumulate(A / j)
        Aup = a * j                       # A^uparrow, A^uparrow(j)/j nondecreasing
        Mup = np.concatenate([[1.0], np.cumprod(Aup)])
        # Taylor coefficients of f/h at every point
        ft = F / np.array([factorial(k) for k in range(K + 1)])[:, None]
        ht = H / np.array([factorial(k) for k in range(K + 1)])[:, None]
        q = np.zeros_like(ft)
        for k in range(K + 1):
            q[k] = (ft[k] - sum(q[i] * ht[k - i] for i in range(k))) / ht[0]
        qn = np.abs(q).max(axis=1) * np.array([factorial(k) for k in range(K + 1)])
        lam = 2 / b
        worst_d = max(worst_d, max(b / 2 * qn[k] / (lam ** k * Mup[k]) for k in range(K + 1)))
        worst_norm = max(worst_norm, nf[0] / qn[0])
        # (a): needs a_j -> infinity; use a_j sqrt(j), still a class containing f and h
        a2 = np.maximum.accumulate(a * np.sqrt(j))
        M2 = np.concatenate([[1.0], np.cumprod(a2 * j)])
        long = np.concatenate([a2, a2[-1] * np.sqrt(np.arange(K + 1, 4000) / K)])
        lt = np.cumsum(np.log(2 / b * long[0] / long))
        Q = 2 / b + (2 / b) * np.exp(np.minimum(lt, 600)).sum()
        worst_a = max(worst_a, max(qn[k] / (Q * 2.0 ** k * M2[k]) for k in range(K + 1)))
    print("Theorem 5(d), H = 1: max |(bf/(2h))^(k)| / (lambda^k M_k) = %.4f (<= 1)" % worst_d)
    print("Theorem 5(a): max |(f/h)^(k)| / (Q_b 2^k M_k) = %.2e (<= 1)" % worst_a)
    print("  ||f|| / ||f/h|| max = %.4f (<= 1)" % worst_norm, flush=True)


def example_5c():
    from math import lgamma, exp
    for t in (0.3, 0.1, 0.05):
        # smallest class containing q_t: A'(1) >= 0.6495/t, M'_{2k} >= (2k)! t^{-2k}; compare 1/A'(j) <= 5t/j
        J = 4000
        logM = [0.0]
        a = 0.6495 / t
        logs = [log(a)]
        L = log(a)
        A = [a]
        for j in range(2, J + 1):
            if j % 2 == 0:
                a = max(a, exp(lgamma(j + 1) - j * log(t) - L))
            A.append(a)
            L += log(a)
        s = max(5 * t / j * 0 + j / (A[j - 1] * 5 * t) for j in range(1, J + 1))
        S, N = 0.0, 0
        for j in range(1, J + 1):
            S += 1 / A[j - 1]
            if S >= e:
                break
            N = j
        print("  5(c) t=%.2f: max j/(5 t A'(j)) = %.3f (<= 1 claimed); Bang degree of q_t in the greedy class >= %d; bound exp(e/(5t)-1)-1 = %.1f" % (t, s, N, exp(e / (5 * t) - 1) - 1))


def derivatives():
    w1, w2 = 9e9, 0
    J = 4000
    for trial in range(400):
        deg = int(rng.integers(1, 8))
        f = rng.normal(size=deg + 1)
        if rng.random() < 0.5:
            f[1:] *= 10.0 ** rng.uniform(-4, 0)
        f = f / np.abs(ders(f, 0)[0]).max() * rng.choice([1.0, 0.1, 1e-3])
        F = ders(f, deg + 2)
        nf = np.abs(F).max(axis=1)
        A = smallest_weight(np.maximum(nf, 1e-12), deg + 2)
        A = np.concatenate([A, np.full(J, A[-1])])

        def N(A, l, thr=e):
            s, n = 0.0, floor(l)
            for j in range(floor(l) + 1, len(A) + 1):
                s += 1 / A[j - 1]
                if s >= thr:
                    return n
                n = j
            return None
        l1 = log(A[0] / nf[1])
        n = N(A[1:], max(l1, 0) + 1e-13)
        if n is None:
            continue
        # (a): ||f|| >= exp(-l)
        l = max(0, 2 * (n + 1) + log(4 * A[1] / A[0]), n + 1 + log(8 / A[0]))
        w1 = min(w1, nf[0] * np.exp(l))
        om = F[0].max() - F[0].min()
        l2 = 1 + max(0, log(A[0])) + max(0, log(1 / om))
        nb = N(A, l2)
        if nb is not None:
            w2 = max(w2, n - (nb - 1))
    print("Theorem 6(a): min ||f|| e^l = %.3f (>= 1);  6(b): max (degree - bound) = %d (<= 0)" % (w1, w2), flush=True)


def comb_min(vals):
    """min over sum|c_i| = 1 of the sup norm of sum c_i f_i (LP over the sign patterns)"""
    m = vals.shape[0]
    best = 9e9
    V = vals[:, ::15]
    for s in range(2 ** (m - 1)):
        sg = np.array([1.0] + [1.0 if (s >> i) & 1 else -1.0 for i in range(m - 1)])
        # c_i = sg_i u_i, u >= 0, sum u = 1, |sum c_i f_i| <= t
        W = (sg[:, None] * V).T
        Aub = np.vstack([np.hstack([W, -np.ones((W.shape[0], 1))]), np.hstack([-W, -np.ones((W.shape[0], 1))])])
        r = linprog(np.array([0.0] * m + [1.0]), A_ub=Aub, b_ub=np.zeros(Aub.shape[0]),
                    A_eq=np.array([[1.0] * m + [0.0]]), b_eq=[1.0], bounds=[(0, None)] * m + [(0, None)], method="highs")
        if r.status == 0:
            best = min(best, r.fun)
    return best


def wronskian():
    for m in (2, 3):
        rows = []
        mn = np.inf
        for trial in range(60):
            eps = 10.0 ** rng.uniform(-3, 0)
            base = [np.append(rng.normal(size=3), 0) * 0.2 for _ in range(m)]
            base[-1] = sum(b * c for b, c in zip(base[:-1], rng.uniform(-1, 1, m - 1))) + eps * np.array([0, 0.1, 0.1, 0.1]) * rng.normal(size=4)
            D = [ders(b, m) for b in base]
            s = max(1.0, max(np.abs(d[0]).max() for d in D))
            D = [d / s for d in D]
            M = [max(np.abs(d[j]).max() for d in D) for j in range(m + 1)]
            M[0] = 1.0
            W = np.zeros((len(xs), m, m))
            for i in range(m):
                for j in range(m):
                    W[:, i, j] = D[i][j]
            w = np.abs(np.linalg.det(W)).max()
            mu = comb_min(np.array([d[0] for d in D]))
            # explicit constant of the proof
            Pi = np.prod(M[:m])
            c0 = log(8) + max(max(0, log(M[i])) for i in range(2, m + 1))
            lj = max(max(0.0, log(m * factorial(m) * Pi / (w * M[j]))) for j in range(m))
            bound = np.exp(-(2 ** (m - 1) * lj + (2 ** (m - 1) - 1) * c0))
            mn = min(mn, mu / bound)
            rows.append((w, mu))
        r = np.array(rows)
        s = np.polyfit(np.log(r[:, 0]), np.log(r[:, 1]), 1)[0]
        print("Theorem 11, m=%d: min of (min ||g||)/(bound of the proof) = %.3g (>= 1); slope of log min||g|| against log||W|| = %.2f" % (m, mn, s))
    # sharpness of the exponent 2 for m = 2: f_1 = 1, f_2 = d^2 sin(x/d)
    for d in (0.1, 0.03, 0.01):
        print("  f1 = 1, f2 = d^2 sin(x/d): ||W|| = %.3g, min||g|| about %.3g" % (d, d * d / (1 + d * d)))


def remez_products():
    """Remez-extremal polynomials T_N(2x/q-1)/T_N(2/q-1), E = [0,q], smallest weight; and products of two of them"""
    w, wp = 0, 9e9
    J = 6000
    for N in range(1, 9):
        for q in (0.02, 0.1, 0.5, 0.9):
            for l in (0, 2, 5):
                T = np.polynomial.chebyshev.cheb2poly([0] * N + [1])
                c = np.array([0.0])
                for k, a in enumerate(T):
                    c = P.polyadd(c, a * P.polypow([-1, 2 / q], k))
                c = c / np.abs(ders(c, 0)[0]).max() * e ** (-l)
                F = ders(c, N)
                nf = np.abs(F).max(axis=1)
                A = np.concatenate([smallest_weight(np.maximum(nf, 1e-12), N), np.zeros(J)])
                A[N:] = A[N - 1]
                S, n = 0.0, l
                for j in range(l + 1, len(A)):
                    S += 1 / A[j - 1]
                    if S >= e:
                        break
                    n = j
                r = np.log(nf[0] / np.abs(F[0][xs <= q]).max())
                w = max(w, r / (2 * (n + 1) * np.log(4 * e / q)))
                # product with the reflected polynomial
                g = np.abs(F[0] * F[0][::-1]).max()
                wp = min(wp, -np.log(g) / (2 * n + 1) if n > 0 else 9e9)
                wp2 = -np.log(g) / (2 * n + 1)
                remez_products.mx = max(getattr(remez_products, "mx", 0), wp2)
    print("Theorem 3 (Remez extremal polynomials): max log(||f||/||f||_E) / (2(n_f+1) log(4e|I|/|E|)) = %.3f" % w)
    print("Theorem 4 (products of these with their reflections): max log(1/||fh||)/(n_f+n_h+1) = %.3f" % remez_products.mx)


if __name__ == "__main__":
    quotient()
    example_5c()
    derivatives()
    wronskian()
    remez_products()
