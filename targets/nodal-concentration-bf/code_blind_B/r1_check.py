"""Numerical sanity check for claim R1. No proof depends on it.

    u_n(x, y) = (y - 1/2)^2 + d_n * T_n(2x - 1),   d_n = 11^(-n) / 8,

with T_n the Chebyshev polynomial. For each n the script checks:
  1. the number of closed intervals inside (0, 1) on which T_n(2x - 1) <= 0, which is
     the number of ovals of Z(u_n) inside the open unit square, equals floor(n/2);
  2. the ovals stay inside (0, 1)^2, and the value of u_n at the centre of each oval
     is -d_n;
  3. sup_U |u_n| >= 1/8;
  4. random points z with dist(z, U) < 2 never give |u_n(z)| above the proved
     bound 25/4 + 1/8; the largest value found is printed.
Standard library only.
"""
import math
import random


def cheb(n, w):
    t0, t1 = 1.0 + 0j, complex(w)
    if n == 0:
        return t0
    for _ in range(n - 1):
        t0, t1 = t1, 2 * w * t1 - t0
    return t1


def u(n, z1, z2):
    d = 11.0 ** (-n) / 8
    return (z2 - 0.5) ** 2 + d * cheb(n, 2 * z1 - 1)


def ovals(n):
    """Closed negativity intervals of x -> T_n(2x-1) strictly inside (0, 1)."""
    zeros = sorted((1 + math.cos((2 * k - 1) * math.pi / (2 * n))) / 2 for k in range(1, n + 1))
    out = []
    for a, b in zip(zeros, zeros[1:]):
        mid = (a + b) / 2
        if cheb(n, 2 * mid - 1).real < 0:
            out.append((a, b))
    return zeros, out


def random_point(rng, on_sphere):
    a1, a2 = rng.random(), rng.random()
    while True:
        w = [rng.gauss(0, 1) for _ in range(4)]
        r = math.sqrt(sum(t * t for t in w))
        if r > 0:
            break
    rad = 2 * (1 - 1e-12) if on_sphere else 2 * rng.random() ** 0.25
    w = [rad * t / r for t in w]
    return complex(a1 + w[0], w[1]), complex(a2 + w[2], w[3])


def main():
    rng = random.Random(20261220)
    bound = 25 / 4 + 1 / 8
    print(f"{'n':>4} {'#ovals':>7} {'floor(n/2)':>10} {'inside':>7} {'min u in ovals':>15} "
          f"{'sup_U|u| >=':>12} {'max |u| on U_2^C (sampled)':>27}")
    for n in (2, 3, 5, 8, 13, 21, 34, 55):
        d = 11.0 ** (-n) / 8
        zeros, ovs = ovals(n)
        assert all(0 < z < 1 for z in zeros)
        inside = all(0 < a and b < 1 for a, b in ovs) and math.sqrt(d) < 0.5
        # centre of each oval: y = 1/2 and the minimum of T_n(2x-1) on the interval, which is -1
        mins = []
        for a, b in ovs:
            xs = [a + (b - a) * t / 400 for t in range(401)]
            mins.append(min(u(n, x, 0.5).real for x in xs))
        sup_U = max(abs(u(n, x / 50, y / 50)) for x in range(51) for y in range(51))
        best = 0.0
        for i in range(40000):
            z1, z2 = random_point(rng, on_sphere=(i % 2 == 0))
            best = max(best, abs(u(n, z1, z2)))
        assert len(ovs) == n // 2 and inside and sup_U >= 1 / 8 and best < bound
        print(f"{n:>4} {len(ovs):>7} {n // 2:>10} {str(inside):>7} {min(mins) / d:>13.6f}*d "
              f"{sup_U:>12.4f} {best:>27.4f}")
    print(f"proved bound on U_2^C: {bound}; ratio bound: {bound / (1 / 8):.1f} < 56")


if __name__ == "__main__":
    main()
