"""Numerical checks of the preliminaries (Section 2): Lemmas 2.1, 2.2, 2.3, 2.4.

Evidence only; no proof in the paper uses this script.

  Lemma 2.1  g(z) = arccosh((|w-1|+|w+1|)/2), w = 2z-1, equals log|J^{-1}(w)|,
             and log|2z-1| <= g(z) <= 2 sqrt(dist(z,[0,1])).
  Lemma 2.2  u <= mu(C) g for random admissible discrete potentials.
  Lemma 2.3  closed form of the potential of the arcsine distribution vs quadrature.
  Lemma 2.4  U^nu >= log(|K|/4) on C for the pulled-back measure nu, K a finite union
             of intervals; equality on K when K is a single interval.
"""
import random

import mpmath as mp

mp.mp.dps = 30
random.seed(20261208)


def g(z):
    w = 2 * z - 1
    return mp.acosh((abs(w - 1) + abs(w + 1)) / 2)


def dist01(z):
    x, y = mp.re(z), mp.im(z)
    if x < 0:
        return mp.sqrt(x ** 2 + y ** 2)
    if x > 1:
        return mp.sqrt((x - 1) ** 2 + y ** 2)
    return abs(y)


def jinv(w):
    v = w + mp.sqrt(w - 1) * mp.sqrt(w + 1)
    return v if abs(v) >= 1 else 1 / v


def check_lemma21(out):
    worst_formula = mp.mpf(0)
    worst_ratio = mp.mpf(0)
    worst_lower = mp.mpf(-10)
    for _ in range(400):
        r = 10 ** random.uniform(-6, 2)
        a = random.uniform(0, 2 * float(mp.pi))
        base = random.choice([0.0, 1.0, random.uniform(0, 1)])
        z = mp.mpc(base + r * mp.cos(a), r * mp.sin(a))
        if abs(mp.im(z)) < mp.mpf(10) ** -25 and 0 <= mp.re(z) <= 1:
            continue
        gz = g(z)
        worst_formula = max(worst_formula, abs(gz - mp.log(abs(jinv(2 * z - 1)))))
        worst_ratio = max(worst_ratio, gz / (2 * mp.sqrt(dist01(z))))
        worst_lower = max(worst_lower, mp.log(abs(2 * z - 1)) - gz)
    out.append("Lemma 2.1 (400 random points off [0,1], distances 1e-6..1e2):")
    out.append("  max |g - log|J^{-1}(w)||          = %s" % mp.nstr(worst_formula, 3))
    out.append("  max g / (2 sqrt(dist(z,[0,1])))    = %s  (must be <= 1)" % mp.nstr(worst_ratio, 6))
    out.append("  max (log|2z-1| - g)                = %s  (must be <= 0)" % mp.nstr(worst_lower, 3))


def check_lemma22(out):
    out.append("Lemma 2.2 (random admissible discrete potentials, 30 trials x 200 points):")
    worst = mp.mpf(-10)
    for trial in range(30):
        n = random.randint(1, 12)
        m0 = mp.mpf(random.uniform(0.2, 1.0))
        zs = [mp.mpc(random.uniform(-1, 2), random.choice([0, 1]) * random.uniform(-1, 1)) for _ in range(n)]

        def U(z):
            return m0 / n * mp.fsum(mp.log(abs(z - zj)) for zj in zs)

        grid = [mp.mpf(i) / 4000 for i in range(4001)]
        vals = [U(x) for x in grid]
        best = max(range(len(grid)), key=lambda i: vals[i])
        lo, hi = grid[max(best - 1, 0)], grid[min(best + 1, 4000)]
        for _ in range(80):
            a1 = lo + (hi - lo) / 3
            a2 = hi - (hi - lo) / 3
            if U(a1) < U(a2):
                lo = a1
            else:
                hi = a2
        top = max(vals[best], U((lo + hi) / 2))
        C = -top
        for _ in range(200):
            r = 10 ** random.uniform(-4, 2)
            a = random.uniform(0, 2 * float(mp.pi))
            base = random.uniform(0, 1)
            z = mp.mpc(base + r * mp.cos(a), r * mp.sin(a))
            if abs(mp.im(z)) < mp.mpf(10) ** -25:
                continue
            worst = max(worst, U(z) + C - m0 * g(z))
    out.append("  max (u - mu(C) g)                  = %s  (must be <= 0 up to the error of max_[0,1] u)" % mp.nstr(worst, 3))


def arcsine_potential_quad(alpha, beta, y):
    c0, r0 = (alpha + beta) / 2, (beta - alpha) / 2
    pts = [0, mp.pi]
    if alpha < y < beta:
        pts = [0, mp.acos((y - c0) / r0), mp.pi]
    return mp.quad(lambda p: mp.log(abs(y - c0 - r0 * mp.cos(p))), pts) / mp.pi


def arcsine_potential_formula(alpha, beta, y):
    return mp.log((beta - alpha) / 4) + mp.acosh(max(mp.mpf(1), abs(2 * y - alpha - beta) / (beta - alpha)))


def check_lemma23(out):
    worst = mp.mpf(0)
    for _ in range(60):
        alpha = mp.mpf(random.uniform(-2, 2))
        beta = alpha + mp.mpf(10 ** random.uniform(-3, 1))
        y = alpha + (beta - alpha) * mp.mpf(random.uniform(-1.5, 2.5))
        worst = max(worst, abs(arcsine_potential_quad(alpha, beta, y) - arcsine_potential_formula(alpha, beta, y)))
    out.append("Lemma 2.3 (60 random intervals and points): max |quadrature - formula| = %s" % mp.nstr(worst, 3))


def make_K(nint):
    cuts = sorted(random.uniform(0, 1) for _ in range(2 * nint))
    return [(mp.mpf(cuts[2 * i]), mp.mpf(cuts[2 * i + 1])) for i in range(nint)]


def pulled_back_potential(K, z):
    lengths = [b - a for a, b in K]
    k = mp.fsum(lengths)
    cum = [mp.mpf(0)]
    for L in lengths:
        cum.append(cum[-1] + L)

    def tau(t):
        for j in range(len(K)):
            if t <= cum[j + 1]:
                return K[j][0] + (t - cum[j])
        return K[-1][1]

    def phi_of_t(t):
        return mp.acos(1 - 2 * t / k)

    pts = sorted(set([mp.mpf(0), mp.pi] + [phi_of_t(cum[j]) for j in range(1, len(K))]))
    x = mp.re(z)
    if mp.im(z) == 0:
        for j, (a, b) in enumerate(K):
            if a < x < b:
                pts = sorted(set(pts + [phi_of_t(cum[j] + (x - a))]))
    val = mp.quad(lambda p: mp.log(abs(z - tau(k * (1 - mp.cos(p)) / 2))), pts) / mp.pi
    return val, k


def check_lemma24(out):
    out.append("Lemma 2.4 (pulled-back arcsine measure on K, a union of intervals):")
    for nint in [1, 2, 4]:
        worst = mp.mpf(10)
        worst_on_K = mp.mpf(0)
        for trial in range(6):
            K = make_K(nint)
            for _ in range(25):
                if random.random() < 0.5:
                    a, b = random.choice(K)
                    z = mp.mpc(a + (b - a) * mp.mpf(random.uniform(0.01, 0.99)), 0)
                else:
                    z = mp.mpc(random.uniform(-0.5, 1.5), random.choice([0, 1]) * 10 ** random.uniform(-3, 0))
                val, k = pulled_back_potential(K, z)
                d = val - mp.log(k / 4)
                worst = min(worst, d)
                inK = mp.im(z) == 0 and any(a <= mp.re(z) <= b for a, b in K)
                if nint == 1 and inK:
                    worst_on_K = max(worst_on_K, abs(d))
        line = "  %d interval(s): min (U^nu(z) - log(|K|/4)) = %s  (must be >= 0 up to rounding)" % (nint, mp.nstr(worst, 3))
        if nint == 1:
            line += ";  max |U^nu - log(|K|/4)| on K = %s  (equality expected)" % mp.nstr(worst_on_K, 3)
        out.append(line)


def main():
    out = []
    check_lemma21(out)
    check_lemma22(out)
    check_lemma23(out)
    check_lemma24(out)
    text = "\n".join(out) + "\n"
    print(text, end="")
    with open(__file__.replace(".py", "_output.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
