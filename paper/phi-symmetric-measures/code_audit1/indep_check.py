"""Independent exact checks for paper audit 1 (evidence only).

Written without reusing code/; different coordinates and enumeration.

A. Three-coset measures mu_w (Prop. 5.2) in Eisenstein coordinates z = a + b*omega, omega = exp(2 pi i/3).
   Norm N(a, b) = a^2 - a b + b^2.  The index-3 sublattice is (1 - omega) Z[omega] = {a + b = 0 mod 3}, and the
   coset of z is (a + b) mod 3; multiplication by omega preserves cosets because omega = 1 mod (1 - omega).
   For a centre x, the shell sums sum_{N(d) = n} w(coset(x - d)) d are computed by enumerating ALL difference
   vectors d with N(d) <= NMAX, so the infinite lattice is represented exactly (no truncation box).
B. Lemma 5.4: brute force over w in {0,1,2,3}^3 minus 0 of "atom set closed under 2y - x with equal masses"
   versus "w exceptional"; and whether the SUPPORT is symmetric about each of its points.
C. D_n^+ = D_n u (1/2 + D_n) for n = 3, 5 in doubled coordinates: shell sums about centres in both cosets,
   enumerating difference vectors; D_n^+ is a lattice iff q + q = (1,...,1) lies in it, i.e. iff n is even.
D. Remark 4.6 in closed form: F(T) = Re(T^(2+i g)/(2+i g)) = int_0^T r cos(g log r) dr, H(0,t) = F(t) + F(2t)/4.
"""
import itertools
import random
from collections import defaultdict

import mpmath as mp

NMAX = 147


def diffs(nmax):
    out = []
    r = int((4 * nmax / 3) ** 0.5) + 2
    for a in range(-r, r + 1):
        for b in range(-r, r + 1):
            n = a * a - a * b + b * b
            if 0 < n <= nmax:
                out.append((a, b, n))
    return out


D = diffs(NMAX)


def coset(a, b):
    return (a + b) % 3


def exceptional(w):
    return w[0] == w[1] == w[2] or sum(1 for x in w if x == 0) == 2


def shell_sums(mass, x):
    sums = defaultdict(lambda: [0, 0])
    for (a, b, n) in D:
        m = mass((x[0] - a, x[1] - b))
        if m:
            sums[n][0] += m * a
            sums[n][1] += m * b
    return sums


def part_a():
    random.seed(20261208)
    centres = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]
    ws = [(1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 2, 3), (3, 1, 2), (1, 1, 1), (4, 0, 0)]
    ws += [tuple(random.randint(1, 50) for _ in range(3)) for _ in range(5)]
    ws += [tuple(random.choice([0, random.randint(1, 50)]) for _ in range(3)) for _ in range(5)]
    print("A. three-coset measures, exact shell sums over all shells with N(d) <= %d" % NMAX)
    for w in ws:
        if sum(w) == 0:
            continue
        worst, ns, nc = 0, 0, 0
        for x in centres:
            if w[coset(*x)] == 0:
                continue
            nc += 1
            s = shell_sums(lambda y: w[coset(*y)], x)
            ns += len(s)
            worst = max([worst] + [abs(u) + abs(v) for u, v in s.values()])
        print("   w=%s: %d centres, %d shells, worst |sum| = %d" % (w, nc, ns, worst))
    honey = (1, 1, 0)
    s = shell_sums(lambda y: honey[coset(*y)] * (2 if y == (1, 0) else 1), (0, 0))
    print("   control (honeycomb, atom at 1 doubled), worst |sum| about 0 =",
          max(abs(u) + abs(v) for u, v in s.values()))
    ok = True
    for pa, pb, a, b in itertools.product(range(-3, 4), repeat=4):
        al, be = a - pa, b - pb
        image = (pa - be, pb + al - be)
        ok &= coset(*image) == coset(a, b)
    print("   z -> p + omega (z - p) preserves every coset:", ok)


def part_b():
    pts = [(a, b) for a in range(-4, 5) for b in range(-4, 5)]
    mismatch, supp_sym_nonexc, n = [], [], 0
    for w in itertools.product(range(4), repeat=3):
        if sum(w) == 0:
            continue
        n += 1
        P = [p for p in pts if w[coset(*p)] > 0]
        refl = [(x, (2 * y[0] - x[0], 2 * y[1] - x[1])) for x in P for y in P]
        invariant = all(w[coset(*z)] == w[coset(*x)] for x, z in refl)
        supp_sym = all(w[coset(*z)] > 0 for x, z in refl)
        if invariant != exceptional(w):
            mismatch.append(w)
        if supp_sym and not exceptional(w):
            supp_sym_nonexc.append(w)
    print("B. Lemma 5.4 over %d weight vectors: invariant-vs-exceptional mismatches = %s" % (n, mismatch))
    print("   non-exceptional w whose support is symmetric about each of its points: %d, e.g. %s;"
          % (len(supp_sym_nonexc), supp_sym_nonexc[:3]))
    print("   all of them have three positive weights:", all(min(w) > 0 for w in supp_sym_nonexc))


def member(p, n):
    if all(c % 2 == 0 for c in p):
        return (sum(p) // 2) % 2 == 0
    if all(c % 2 != 0 for c in p):
        return ((sum(p) - n) // 2) % 2 == 0
    return False


def part_c():
    print("C. D_n^+ in doubled coordinates")
    for n, q2max in [(3, 200), (5, 48)]:
        r = int(q2max ** 0.5)
        dv = [d for d in itertools.product(range(-r, r + 1), repeat=n) if 0 < sum(x * x for x in d) <= q2max]
        box = [p for p in itertools.product(range(-3, 4), repeat=n) if member(p, n)]
        even = [p for p in box if p[0] % 2 == 0][:3]
        odd = [p for p in box if p[0] % 2 != 0][:3]
        worst, ns = 0, 0
        for c in even + odd:
            sums = defaultdict(lambda: [0] * n)
            for d in dv:
                if member(tuple(ci - di for ci, di in zip(c, d)), n):
                    s = sums[sum(x * x for x in d)]
                    for i in range(n):
                        s[i] += d[i]
            ns += len(sums)
            worst = max([worst] + [sum(abs(x) for x in s) for s in sums.values()])
        print("   n=%d: centres %s, %d shells with radius^2 <= %g, worst |sum| = %d"
              % (n, even + odd, ns, q2max / 4, worst))
    print("   q+q = (1,...,1) in D_n^+ for n=2..9:", {n: member(tuple([2] * n), n) for n in range(2, 10)})


def part_d():
    mp.mp.dps = 40
    g = mp.pi / mp.log(2)
    F = lambda T: mp.re(mp.power(T, 2 + 1j * g) / (2 + 1j * g))
    print("D. Remark 4.6 closed form; 2^(i g) =", mp.nstr(mp.power(2, 1j * g), 5))
    for t in ["0.37", "1", "2.9", "11.3", "1e-6", "1e6"]:
        t = mp.mpf(t)
        print("   t=%s: H(0,t)=%s  rho_0((0,t))=%s" % (mp.nstr(t, 4), mp.nstr(F(t) + F(2 * t) / 4, 3),
                                                     mp.nstr(F(t), 6)))


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
