"""Dense heads on the half circle for large n (evidence only).

For P = {1..n} the head problem is explicit: with d_j = [z^j] O_t^{-1}, O_t^{-1} = (1+t)^{-1/4} exp(-beta arctan z),
beta = log(1+t)/pi,   K_n(rho)^2 = min_t (1 + t rho^2) sum_{j<=n} |d_j|^2.
Saddle-point prediction for rho = e^{-An}:  -(1/n) log K_n -> eps(A) = -e(2A/pi) for A > pi and 0 for A <= pi, where
e(b) = b arctan|z+| + log(1/|z+|) - pi b/4,  |z+| = (b - sqrt(b^2-4))/2.
"""
import mpmath as mp

mp.mp.dps = 600


def neglogK_over_n(n, A):
    rho2 = mp.e ** (-2 * A * n)

    def val(u):
        t = mp.e ** u
        beta = mp.log1p(t) / mp.pi
        e0, e1 = mp.mpf(1), -beta
        s = e0 * e0 + e1 * e1
        for k in range(1, n):
            e0, e1 = e1, (-beta * e1 - (k - 1) * e0) / (k + 1)
            s += e1 * e1
        s *= (1 + t) ** (-0.5)
        return mp.log((1 + t * rho2) * s)

    grid = [mp.mpf(x) / 4 for x in range(0, int(4 * (2 * A * n + 40)))]
    vals = [val(u) for u in grid]
    i = min(range(len(vals)), key=lambda j: vals[j])
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    g = (mp.sqrt(5) - 1) / 2
    for _ in range(60):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        if val(m1) < val(m2):
            hi = m2
        else:
            lo = m1
    return -val((lo + hi) / 2) / (2 * n)


def eps_pred(A):
    b = 2 * A / mp.pi
    if b <= 2:
        return mp.mpf(0)
    z = (b - mp.sqrt(b * b - 4)) / 2
    return -(b * mp.atan(z) + mp.log(1 / z) - mp.pi * b / 4)


for A in [2, 3, 4, 8]:
    row = [f"n={n}: {mp.nstr(neglogK_over_n(n, A), 5)}" for n in [5, 9, 20, 40, 80, 160]]
    print(f"A={A}: " + "  ".join(row) + f"   predicted limit {mp.nstr(eps_pred(A), 5)}")
