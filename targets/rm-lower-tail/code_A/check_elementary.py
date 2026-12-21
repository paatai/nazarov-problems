"""Sanity checks for the elementary inequalities in constructor_A.md (evidence only; every statement is proved there).

Pure Python, runs in a few seconds, writes nothing to disk.
"""
import itertools
import math
import random


def shell_count_bruteforce(m, t):
    return sum(1 for k in itertools.product(range(-t, t + 1), repeat=m) if max(abs(c) for c in k) == t)


def n_m(m, t):
    return (2 * t + 1) ** m - (2 * t - 1) ** m


def check_shells():
    for m in range(2, 6):
        for t in range(1, 7 if m < 5 else 4):
            assert shell_count_bruteforce(m, t) == n_m(m, t), (m, t)
    for m in range(2, 11):
        for t in range(1, 2001):
            assert n_m(m, t) <= 2 * m * (2 * t + 1) ** (m - 1), (m, t)
    print("shell counts: n_m(t) = #{|k|_inf = t} (m<=5, small t) and n_m(t) <= 2m(2t+1)^(m-1) (m<=10, t<=2000): OK")


def check_separation():
    for s10 in range(10, 1001, 7):
        s = s10 / 10
        for t in range(6, 1001):
            assert s * t - s - 4 >= t - 5 - 1e-12 and t - 5 >= t / 6
    print("separation: s*t - s - 4 >= t - 5 >= t/6 for s in [1,100], 6 <= t <= 1000: OK")


def check_beta_constant():
    """c_{beta,m} = |S^{m-1}| int_0^inf r^{m-1}(1+r)^{-beta} dr = |S^{m-1}| Gamma(m)Gamma(beta-m)/Gamma(beta)."""
    for m, beta in [(2, 2.5), (2, 4.0), (3, 3.5), (3, 5.0), (4, 4.7)]:
        # substitute r = u/(1-u), dr = du/(1-u)^2: integrand u^{m-1}(1-u)^{beta-m-1}
        n = 200000
        a = m
        b = beta - m
        # midpoint rule on the Beta integral
        h = 1.0 / n
        integral = sum(((i + 0.5) * h) ** (a - 1) * (1 - (i + 0.5) * h) ** (b - 1) for i in range(n)) * h
        exact = math.gamma(a) * math.gamma(b) / math.gamma(a + b)
        assert abs(integral - exact) / exact < 5e-3, (m, beta, integral, exact)
        if m == 2:
            assert abs(exact - 1 / ((beta - 1) * (beta - 2))) < 1e-12
    print("c_{beta,m} = |S^{m-1}| B(m, beta-m); equals 2pi/((beta-1)(beta-2)) for m = 2: OK")


def sigma_partial_sums():
    """Partial sums of sum_{t>=6} n_m(t)(1+t/6)^{-beta}: bounded for beta > m, ~ log T growth at beta = m."""
    m = 3
    for beta in (3.5, 3.2, 3.0):
        out = []
        acc = 0.0
        t = 6
        for T in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
            while t <= T:
                acc += n_m(m, t) * (1 + t / 6) ** (-beta)
                t += 1
            out.append(acc)
        print(f"  m=3 beta={beta}: partial sums at T=1e3..1e6: " + ", ".join(f"{v:.1f}" for v in out))
    print("  (beta = 3 = m: increments ~ 24*6^3*log(10) = %.0f per decade, i.e. log growth)" % (24 * 216 * math.log(10)))


def check_homothety(trials=20000):
    """Lemma 3.8(c): x in S(R)-bar, |v| <= tau  =>  (x+v)/(R+tau/r_S) in S-bar."""
    random.seed(1)
    m = 3
    shapes = []
    a = (1.0, 2.0, 0.5)
    shapes.append(("ellipsoid", lambda y: sum((y[i] / a[i]) ** 2 for i in range(m)) <= 1 + 1e-12, min(a),
                   lambda: [random.uniform(-ai, ai) for ai in a]))
    lo, hi = (-0.3, -1.0, -2.0), (1.0, 0.4, 2.0)
    shapes.append(("box", lambda y: all(lo[i] - 1e-12 <= y[i] <= hi[i] + 1e-12 for i in range(m)),
                   min(min(-l for l in lo), min(hi)), lambda: [random.uniform(lo[i], hi[i]) for i in range(m)]))
    # simplex {y_i >= -c, sum y_i <= 1} contains 0; inradius about 0 is min(c, 1/sqrt(3))
    c = 0.2
    shapes.append(("simplex", lambda y: all(yi >= -c - 1e-12 for yi in y) and sum(y) <= 1 + 1e-12, min(c, 1 / math.sqrt(3)),
                   lambda: [random.uniform(-c, 1 + 2 * c) for _ in range(m)]))
    for name, inside, r_S, sampler in shapes:
        checked = 0
        while checked < trials:
            y = sampler()
            if not inside(y):
                continue
            R = random.uniform(0.1, 20)
            tau = random.uniform(0, 5)
            v = [random.gauss(0, 1) for _ in range(m)]
            nv = math.sqrt(sum(vi * vi for vi in v))
            rad = tau * random.random() ** (1 / m)
            x = [R * yi + rad * vi / nv for yi, vi in zip(y, v)]
            lam = R + tau / r_S
            assert inside([xi / lam for xi in x]), (name, y, R, tau)
            checked += 1
    print(f"homothety S(R)+B(0,tau) in (R+tau/r_S)S: {trials} random points each for ellipsoid, box, simplex in R^3: OK")


def check_radial_lower_bound():
    """Prop D: int_{B(0,R')} (1+|z|^2)^{-beta/2} dz >= theta(R')."""
    for m, beta in [(3, 2.0), (3, 2.5), (3, 3.0), (4, 3.0), (4, 4.0)]:
        area = 2 * math.pi ** (m / 2) / math.gamma(m / 2)
        for Rp in (10.0, 100.0, 1000.0):
            n = 200000
            h = Rp / n
            integral = area * sum(((i + 0.5) * h) ** (m - 1) * (1 + ((i + 0.5) * h) ** 2) ** (-beta / 2) for i in range(n)) * h
            if beta < m:
                theta = 2 ** (-beta / 2) * area / (2 * (m - beta)) * Rp ** (m - beta)
                need = Rp ** (m - beta) >= 2
            else:
                theta = 2 ** (-m / 2) * area * math.log(Rp)
                need = True
            if need:
                assert integral >= theta, (m, beta, Rp, integral, theta)
    print("radial lower bound int_{B(0,R')} q_beta >= theta(R') (m=3,4; several beta, R'): OK")


def check_negative_moment():
    """Prop 8.2: E|Z-l|^{-s} <= 1 + 2(2pi)^{-1/2}/(1-s) for Z ~ N(0,1), 0 < s < 1, every l."""
    for s in (0.3, 0.6, 0.9):
        bound = 1 + 2 * (2 * math.pi) ** -0.5 / (1 - s)
        for l in (0.0, 0.5, 2.0, -3.0):
            # integrate |y-l|^{-s} phi(y) with the singularity removed by y = l + sign*u^{1/(1-s)}
            total = 0.0
            n = 100000
            for sign in (1, -1):
                # int_0^inf u^{-s} phi(l + sign*u) du; substitute u = w^{1/(1-s)}: du = w^{s/(1-s)}/(1-s) dw
                W = 40.0 ** (1 - s)
                h = W / n
                acc = 0.0
                for i in range(n):
                    w = (i + 0.5) * h
                    u = w ** (1 / (1 - s))
                    acc += math.exp(-(l + sign * u) ** 2 / 2) / math.sqrt(2 * math.pi) / (1 - s)
                total += acc * h
            assert total <= bound, (s, l, total, bound)
    print("negative moments E|Z-l|^{-s} <= 1 + 2(2pi)^{-1/2}/(1-s): OK")


if __name__ == "__main__":
    check_shells()
    check_separation()
    check_beta_constant()
    print("sigma_W^2 series, partial sums:")
    sigma_partial_sums()
    check_homothety()
    check_radial_lower_bound()
    check_negative_moment()
