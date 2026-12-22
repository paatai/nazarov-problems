"""Curated by Paata Ivanisvili

Audit A2, Sections 6 and 7 (evidence only). Own program, 40 digits.
 1. Identities for arbitrary functions g, several S: (6.3), (6.4), (6.5) for d = 3; (7.2) for d = 4, 5, 6; the two forms of the bound for v (d = 5).
 2. The solution g_* = A log z + sum a_k z^(2k) from the recursion of Lemma 6, d = 3, 4, 5, 6: Var g_*(St) = 1/(1-S^2) by quadrature; G_* > 0, W_* > 0 (d = 3);
    W_*^2 >= q_2 >= 1 (d = 4, 5, 6); v^2 <= 4 (q + theta q/2) (d = 5); signs of a_k.
"""
from mpmath import mp, mpf, quad, log, sqrt, psi, gamma, pi, cos, sin, exp, diff, asin
mp.dps = 40


def E(d, h):
    """mean of h(t), density c_d (1-t^2)^((d-4)/2) on [0,1]; t = sin(a)"""
    c = 2 * gamma(mpf(d - 1) / 2) / (sqrt(pi) * gamma(mpf(d - 2) / 2))
    return c * quad(lambda a: h(sin(a)) * cos(a) ** (d - 3), [0, mpf(1) / 50, mpf(1) / 4, pi / 4, pi / 2])


k1 = lambda t: t * (1 - t * t) ** mpf(-1.5)
FUN = {"log z + z^2 - z^5/3": (lambda z: log(z) + z ** 2 - z ** 5 / 3, lambda z: 1 + 2 * z ** 2 - 5 * z ** 5 / 3),
       "cos 3z + 2 log z": (lambda z: cos(3 * z) + 2 * log(z), lambda z: -3 * z * sin(3 * z) + 2)}


def part1():
    for name, (g, G) in FUN.items():
        for S in (mpf("0.3"), mpf("0.77")):
            # d = 3
            gb = lambda r: E(3, lambda t: g(r * t)); v = lambda r: E(3, lambda t: G(r * t))
            W = g(S) - gb(S); D = lambda t: gb(S) - gb(S * t)
            top = mpf(1) / 1000                                       # the integrands have a finite limit at a = pi/2; the last piece by the rectangle rule (error O(top^2))
            Q = lambda f: quad(f, [mpf(1) / 10 ** 6, mpf(1) / 2, 1, mpf(3) / 2 - mpf(1) / 20, pi / 2 - top]) + top * f(pi / 2 - top)
            sub = lambda F: Q(lambda a: F(sin(a)) * sin(a) / cos(a) ** 2)       # k'(t) dt = sin a / cos^2 a da
            mp.dps = 18
            e1 = abs(W - sub(D)); R = sub(lambda t: D(t) * v(S * t))
            # B V(g) with the first form of (6.2): B h = h + int theta h (S t) k(t) dt / t
            V = lambda r: E(3, lambda t: g(r * t) ** 2) - gb(r) ** 2; thV = lambda r: 2 * (E(3, lambda t: g(r * t) * G(r * t)) - gb(r) * v(r))
            BV = V(S) + quad(lambda a: thV(S * sin(a)) * (1 - cos(a)) / sin(a), [mpf(1) / 10 ** 6, mpf(1) / 2, 1, pi / 2])
            rhs = W ** 2 + sub(lambda t: D(t) ** 2)
            e2 = abs(BV - rhs)
            supv = max(v(S * mpf(i) / 12) for i in range(1, 13))
            print(f"1. {name:22s} S={float(S):.2f} d=3: |W - int D k'| = {float(e1):.1e}, |BV - W^2 - int D^2 k'| = {float(e2):.1e}, R = {float(R):.4f} <= W sup v = {float(W * supv):.4f}")
            for d in (4, 6):
                gd = lambda r: E(d, lambda t: g(r * t)); vd = lambda r: E(d, lambda t: G(r * t)); Wd = g(S) - gd(S)
                U = lambda s: E(d, lambda t: g(S * exp(s) * t) ** 2) - gd(S * exp(s)) ** 2
                mp.dps = 30
                if d == 4: lhs = U(0) + diff(U, 0); r = Wd ** 2
                else: lhs = U(0) + mpf(4) / 3 * diff(U, 0) + diff(U, 0, 2) / 3; r = Wd ** 2 - mpf(2) / 3 * vd(S) ** 2
                print(f"   d={d}: |B_d V_d - formula (7.2)| = {float(abs(lhs - r)):.1e}")
            mp.dps = 18
            g5 = lambda r: E(5, lambda t: g(r * t)); v5 = lambda r: E(5, lambda t: G(r * t)); W5 = g(S) - g5(S); D5 = lambda t: g5(S) - g5(S * t)
            Y = lambda r: E(3, lambda t: g(r * t) ** 2) - 2 * g5(r) * E(3, lambda t: g(r * t)) + g5(r) ** 2                                # (1 + theta/2) V_5
            Vd = lambda r: E(5, lambda t: g(r * t) ** 2) - g5(r) ** 2; thVd = lambda r: 2 * (E(5, lambda t: g(r * t) * G(r * t)) - g5(r) * v5(r))
            e3 = abs(Vd(S) + thVd(S) / 2 - Y(S))
            e4 = Y(S) - v5(S) ** 2 / 4
            BY = Q(lambda a: (Y(S) - Y(S * sin(a))) * sin(a) / cos(a) ** 2) + Y(S)
            r = W5 ** 2 - mpf(3) / 2 * Q(lambda a: sin(a) ** 3 * D5(sin(a)) ** 2 / cos(a) ** 4)
            print(f"   d=5: |(1+theta/2)V_5 - A_3[(g-c)^2]| = {float(e3):.1e}; A_3[(g-c)^2] - v^2/4 = {float(e4):.4f} >= 0; |B_5 V_5 - formula (7.2)| = {float(abs(BY - r)):.1e}")
            mp.dps = 40


def series(d, K):
    mp.dps = 60
    lm = lambda s: (psi(0, (s + 1) / mpf(2)) - psi(0, (s + d - 1) / mpf(2))) / 2
    mu = [mpf(1)]
    for n in range(1, K + 1): mu.append(mu[-1] * mpf(2 * n - 1) / (2 * n + d - 3))
    A = 1 / sqrt((psi(1, mpf(1) / 2) - psi(1, mpf(d - 1) / 2)) / 4); L0 = lm(0); a = [mpf(0)]
    for n in range(1, K + 1):
        s = sum(a[j] * a[n - j] * (mu[n] - mu[j] * mu[n - j]) for j in range(1, n))
        a.append((1 - s) / (2 * A * mu[n] * (lm(2 * n) - L0)))
    return A, a, mu, L0


def part2():
    for d in (3, 4, 5, 6):
        K = 420; A, a, mu, L0 = series(d, K)
        print(f"2. d={d}: A = {float(A):.6f}, all a_k > 0 for k <= {K}: {all(x > 0 for x in a[1:])}, a_1..a_4 = {[round(float(x), 5) for x in a[1:5]]}, a_{K}/a_{K - 1} = {float(a[K] / a[K - 1]):.5f}")
        mp.dps = 25
        radius = min(1.0, float(abs(a[K - 1] / a[K])))               # radius of convergence in S^2 (d = 5, 6: a zero of W at a negative S^2, see global_solution.py)
        for S in (mpf("0.2"), mpf("0.5"), mpf("0.75"), mpf("0.8"), mpf("0.93")):
            if radius < 0.99 and float(S * S) > 0.95 * radius: continue
            g = lambda z: A * log(z) + sum(a[k] * z ** (2 * k) for k in range(K, 0, -1))
            G = A + sum(2 * k * a[k] * S ** (2 * k) for k in range(1, K + 1)); v = A + sum(2 * k * mu[k] * a[k] * S ** (2 * k) for k in range(1, K + 1))
            W = -A * L0 + sum((1 - mu[k]) * a[k] * S ** (2 * k) for k in range(1, K + 1))
            q2 = sum(S ** (2 * k) / mu[k] for k in range(0, K + 1)); thq2 = sum(2 * k * S ** (2 * k) / mu[k] for k in range(1, K + 1)); q = 1 / (1 - S * S)
            if S < 0.9:
                mp.dps = 15; m1 = E(d, lambda t: g(S * t)); V = E(d, lambda t: (g(S * t) - m1) ** 2); mp.dps = 25; res = "%.1e" % float(abs(V * (1 - S * S) - 1))
            else: res = "-"
            extra = f"G = {float(G):.3f}, W G - theta q_2/2 = R = {float(W * G - thq2 / 2):.3f} <= W v = {float(W * v):.3f}" if d == 3 else f"W^2 - q_2 = {float(W * W - q2):.4f}"
            if d == 5: extra += f", 4(q + theta q/2) - v^2 = {float(4 * (q + S * S * q * q) - v * v):.3f}"
            if d == 6: extra += f", (2/3) v^2 = {float(2 * v * v / 3):.4f}"
            print(f"   S={float(S):.2f}: |(1-S^2) Var g_* - 1| = {res}, W = {float(W):.4f}, {extra}")


if __name__ == "__main__":
    part2(); part1()
