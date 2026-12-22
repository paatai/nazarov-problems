"""Independent checks for paper audit 1 of version 3 (Section 10, Lemma 10.1, Remarks 10.2-10.4, Proposition 8.1(c)).

(1) exact arithmetic: identity and lower bound of Step 2, number of exceptional indices, choice of the rotation (Step 3),
    on heads built from random chains of proper divisors D_0 | D_1 | ... | D_{n-1};
(2) true extremal values: for a weight w = rho^-2 on F, 1 off F, the largest |hat h(N)| (or |hat h(N-k_j)|) over h in H^2
    with the given head and int |h|^2 w <= 1 is a quadratic problem (inverse of a Gram matrix). Such h are admissible in
    Theorem G, so the bounds of Lemma 10.1, (10.2), Remarks 10.2 and 10.3 must be at least as large;
(3) the head [(3/2)^j]: growth, scales, condition (10.1), and for which m Remark 10.3 could apply;
(4) constants of Steps 3-5 and of Proposition 8.1(c);
(5) the two sentences that are false as printed (Remark 10.2, Section 1.3), and the optional Remark 10.5.

Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_audit1_v3.py
"""
import math
import random
from fractions import Fraction as Fr
from functools import reduce

import numpy as np

rng = random.Random(134)
ok_all = []


def report(name, ok, info=""):
    ok_all.append(bool(ok))
    print(("ok    " if ok else "WRONG ") + name + ("   " + info if info else ""), flush=True)


def gcds(k):
    return [reduce(math.gcd, k[j:]) for j in range(len(k))]


def chain_head(n, maxk=4000):
    """k_1<...<k_n with gcd(k_{j+1..n}) not dividing k_j: go down from k_n through a chain of proper divisors."""
    while True:
        facs = [rng.choice([2, 2, 2, 3, 3, 4, 5]) for _ in range(n - 1)]
        D = [rng.choice([1, 1, 2, 3])]
        for f in facs:
            D.append(D[-1] * f)
        k = [0] * n
        k[n - 1] = D[n - 1]
        good = True
        # the largest k must be D_{n-1}; earlier ones: gcd(k_j, D_j) = D_{j-1}, k_j < k_{j+1}
        for j in range(n - 2, -1, -1):
            cand = [D[j] * r for r in range(1, k[j + 1] // D[j] + 1) if D[j] * r < k[j + 1] and math.gcd(D[j] * r, D[j + 1]) == D[j]]
            if not cand:
                good = False
                break
            k[j] = rng.choice(cand[-6:] if rng.random() < .7 else cand)
        if good and k[-1] <= maxk and gcds(k) == D:
            return k


def part1():
    worst_id, worst_low, cnt, seen, choice, half = 0.0, 9.0, True, {}, True, True
    big_ratio = 0
    for _ in range(500):
        n = rng.randrange(2, 7)
        k = chain_head(n, 360)
        D = gcds(k)
        M = D[-1] * rng.choice([1, 1, 2, 3, 5])
        p = rng.random()
        mode = rng.randrange(3)
        if mode == 0:
            F = [rng.random() < p for _ in range(M)]
        elif mode == 1:  # nearly periodic with period 1/D_i, to force exceptional indices
            d = rng.choice(D)
            per = M // d if M % d == 0 else M
            base = [rng.random() < .5 for _ in range(per)]
            F = [base[i % per] ^ (rng.random() < .03) for i in range(M)]
        else:  # half circles of one frequency
            kk = rng.choice(k)
            F = [math.cos(2 * math.pi * kk * (i + .5) / M) > 0 for i in range(M)]
        F = np.array(F, dtype=np.int64)
        if F.sum() == 0:
            continue
        nu = Fr(int(F.sum()), M)
        v = [Fr(int((F * np.roll(F, -s)).sum()), M) for s in range(M)]
        u = [sum((v[s * (M // d)] for s in range(d)), Fr(0)) / d for d in D]
        assert nu ** 2 <= u[-1] and u[0] <= nu and all(u[i] >= u[i + 1] for i in range(n - 1))
        b = 0
        for j in range(1, n):
            d, kj = D[j], k[j - 1]
            w = np.array([4 * math.sin(math.pi * ((kj * s) % d) / d) ** 2 for s in range(d)])
            vv = np.array([float(v[s * (M // d)]) for s in range(d)])
            mean = float((w * vv).mean())
            # exact value from the residue classes: sums of |c_m|^2 over m = +-k_j (mod D_j) by discrete averages
            cls = float(np.mean([2 * math.cos(2 * math.pi * kj * s / d) * vv[s] for s in range(d)]))
            worst_id = max(worst_id, abs(mean - (2 * float(u[j]) - cls)))
            worst_low = min(worst_low, mean - float(4 * u[j] - 2 * u[j - 1]))
            if u[j - 1] > Fr(3, 2) * u[j]:
                b += 1
                if max(w * vv) < 1e-12:
                    big_ratio += 1
            else:
                choice &= any(x >= float(nu) - 1e-9 and y >= float(nu) ** 2 / 4 - 1e-12 for x, y in zip(w, vv))
        J = 0
        while Fr(3, 2) ** (J + 1) <= 1 / nu:
            J += 1
        cnt &= b <= J
        if nu >= Fr(1, 2):
            half &= b <= 1
        seen[b] = seen.get(b, 0) + 1
    report("Step 2: mean value formula", worst_id < 1e-9, f"max error {worst_id:.1e}")
    report("Step 2: mean value >= 4u_j - 2u_{j-1}", worst_low > -1e-9, f"min slack {worst_low:.1e}")
    report("Step 3: b <= J_nu, and b <= 1 for |F| >= 1/2", cnt and half, f"number of exceptional indices: {dict(sorted(seen.items()))}")
    report("Step 3: a good rotation for every non-exceptional j", choice)
    print(f"      (indices for which no rotation at all is useful: {big_ratio} times)")


def arcs(kind, nu):
    """Random union of arcs of total measure nu, list of (left, length)."""
    if kind == 0:
        m = rng.randrange(1, 9)
        L = np.random.default_rng(rng.randrange(10 ** 9)).dirichlet(np.ones(m)) * nu
        G = np.random.default_rng(rng.randrange(10 ** 9)).dirichlet(np.ones(m)) * (1 - nu)
    else:  # many small equal arcs with random gaps
        m = rng.randrange(10, 60)
        L = np.ones(m) * nu / m
        G = np.random.default_rng(rng.randrange(10 ** 9)).dirichlet(0.5 * np.ones(m)) * (1 - nu)
    x, out = rng.random(), []
    for l, g in zip(L, G):
        out.append((x, float(l)))
        x += float(l + g)
    return out


def fourier(A, m):
    """int_F e(-m x) dx for an integer array m."""
    m = np.asarray(m, float)
    s = np.zeros(m.shape, complex)
    for x, l in A:
        s += np.where(m == 0, l, np.exp(-2j * np.pi * m * (x + l / 2)) * np.sinc(m * l) * l)
    return s


def extremal(A, rho, positions, target, tail, N):
    """max |hat h(target)| over h with frequencies in positions + [N, N+tail) and rho^-2 int_F|h|^2 + int_{off F}|h|^2 <= 1."""
    f = np.array(sorted(set(positions)) + list(range(N, N + tail)))
    diff = f[:, None] - f[None, :]
    T = np.eye(len(f)) + (rho ** -2 - 1) * fourier(A, diff)
    e = np.zeros(len(f))
    e[list(f).index(target)] = 1
    x = np.linalg.solve(T, e)
    return math.sqrt(max(0.0, float(np.real(x @ e))))


def overlap(A, t):
    """|F n (F-t)| for a union of arcs."""
    pts = 0.0
    for x, l in A:
        for y, m in A:
            for s in (-2, -1, 0, 1, 2):
                a, b = max(x, y - t + s), min(x + l, y - t + s + m)
                pts += max(0.0, b - a)
    return pts


def part2():
    r1 = r2 = r3 = r4 = 0.0
    trials = 0
    for _ in range(90):
        n = rng.randrange(1, 6)
        k = chain_head(n, 90) if n > 1 else [rng.randrange(1, 40)]
        D = gcds(k)
        N = k[-1] + rng.randrange(0, 5)
        nu = rng.uniform(.55, .97)
        A = arcs(rng.randrange(2), nu)
        rho = 10 ** -rng.uniform(1, 4.5)
        pos = [N - q for q in k]
        tail = 110
        top = extremal(A, rho, pos, N, tail, N)
        r2 = max(r2, top / min(1e9, math.sqrt(2) * (3 * math.sqrt(n) * rho ** (2 * nu - 1)) ** nu))
        a_n = extremal(A, rho, pos, N - k[-1], tail, N)
        r1 = max(r1, a_n / (math.sqrt(2) * rho ** nu))
        if n > 1:
            j = rng.randrange(1, n)
            aj = extremal(A, rho, pos, N - k[j - 1], tail, N)
            for s in range(1, min(D[j], 40)):
                t = s / D[j]
                c = 2 * abs(math.sin(math.pi * k[j - 1] * t))
                if c > 1e-9:
                    r4 = max(r4, c * aj / (2 * math.sqrt(2) * rho ** overlap(A, t)))
        for m in (2, 3, 4, 5, 7):
            if all(q % m for q in k) and nu > 1 - 1 / m:
                r3 = max(r3, top / (math.sqrt(2) * rho ** (1 - m * (1 - nu))))
        trials += 1
    report("Lemma 10.1 (lowest coefficient): extremal value / bound <= 1", r1 <= 1 + 1e-6, f"largest quotient {r1:.3f} in {trials} trials")
    report("(10.2) one rotation: extremal value / bound <= 1", r4 <= 1 + 1e-6, f"largest quotient {r4:.3f}")
    report("Remark 10.2 (|F| > 1/2): extremal value / bound <= 1", r2 <= 1 + 1e-6, f"largest quotient {r2:.3f}")
    report("Remark 10.3 (residue class): extremal value / bound <= 1", r3 <= 1 + 1e-6, f"largest quotient {r3:.3f}")


def part3():
    k = [3 ** j >> j for j in range(1, 401)]
    inc = all(a < b for a, b in zip(k, k[1:]))
    per = {}
    for q in k:
        per[q.bit_length()] = per.get(q.bit_length(), 0) + 1
    fails = all(any(k[j - 1] % reduce(math.gcd, k[j:n]) == 0 for j in range(1, n)) for n in range(3, 60))
    report("Remark 10.4(d): [(3/2)^j] increasing, at most 2 per dyadic scale, (10.1) fails for 3 <= n < 60", inc and max(per.values()) == 2 and fails)
    M, first, p3, j = 3000, {}, 1, 0
    missing = list(range(2, M + 1))
    while missing and j < 60000:
        j += 1
        p3 *= 3
        q = p3 >> j
        hit = [m for m in missing if q % m == 0]
        if hit:
            first.update({m: j for m in hit})
            missing = [m for m in missing if m not in first]
    report(f"every m in [2,{M}] divides some [(3/2)^j] (exact)", not missing, f"largest first index {max(first.values())}")
    print(f"      so Remark 10.3 does not cover the head [(3/2)^j], n large, unless |F| > 1 - 1/{M + 1}")


def part5():
    """Two sentences of version 3 that are false as printed, and the optional Remark 10.5."""
    nu = Fr(55, 100)  # F = {x : frac(2^i x) < nu}, k_j = 2^j: u_{i-1} = nu, u_i = (v(0) + v(half period))/2 = (nu + 2nu-1)/2
    ratio = nu / ((nu + 2 * nu - 1) / 2)
    report("Remark 10.2 as printed is false: an index can be exceptional for |F| = 0.55", ratio > Fr(3, 2), f"u_(i-1)/u_i = {float(ratio):.3f} > 3/2")
    root = (1 + math.sqrt(1 + 8 / 64)) / 4
    report("Section 1.3 as printed is false: nu(2nu-1) < 1/64 for 1/2 < nu < 0.515", .5 < root < .5152 and .51 * .02 < 1 / 64, f"equality at nu = {root:.4f}")
    good, viol = True, {}
    for _ in range(400):  # arbitrary heads: only the indices with D_j | k_j need extra care
        n = rng.randrange(2, 7)
        top = rng.choice([12, 24, 30, 36, 60, 72, 120, 180])
        k = sorted(rng.sample(range(1, top), min(n - 1, top - 1))) + [top]
        n, D = len(k), gcds(k)
        M = top * rng.choice([1, 2, 3])
        F = np.array([rng.random() < .5 for _ in range(M)] if rng.random() < .5 else
                     [math.cos(2 * math.pi * rng.choice([1, 1, 1]) * k[0] * (i + .5) / M) > 0 for i in range(M)], dtype=np.int64)
        if F.sum() == 0:
            continue
        nu = Fr(int(F.sum()), M)
        v = [Fr(int((F * np.roll(F, -s)).sum()), M) for s in range(M)]
        u = [sum((v[s * (M // d)] for s in range(d)), Fr(0)) / d for d in D]
        b = sum(u[j - 1] > Fr(3, 2) * u[j] for j in range(1, n))
        good &= Fr(3, 2) ** b <= 1 / nu
        r = 0
        for j in range(1, n):
            if k[j - 1] % D[j] == 0:
                r += 1
            elif u[j - 1] <= Fr(3, 2) * u[j]:
                good &= any(4 * math.sin(math.pi * ((k[j - 1] * s) % D[j]) / D[j]) ** 2 >= float(nu) - 1e-9 and v[s * (M // D[j])] >= nu ** 2 / 4 for s in range(D[j]))
        viol[r] = viol.get(r, 0) + 1
    report("optional Remark 10.5: Steps 2 and 3 for arbitrary heads, apart from the indices with D_j | k_j", good, f"numbers of such indices: {dict(sorted(viol.items()))}")


def part4():
    s2 = math.sqrt(2)
    c1 = s2 * math.sqrt(1 + s2) * (4 * s2) ** .25
    c2 = s2 * 3 ** .75
    good = c1 < 4 and 4 * s2 < 6 and 1 + 2 * s2 < 4 and c2 < 4 and 2 * math.sqrt(2 / 3) < 1.64 and 2.64 < 3
    for nu in [x / 200 for x in range(1, 201)]:
        J = 0
        while 1.5 ** (J + 1) * nu <= 1 + 1e-12:
            J += 1
        for n in (1, 3, 40):
            for L in (0, 5, 100, 1e4, 1e7):  # L = log 1/rho
                s0 = math.log(4) + .5 * math.log(n / nu) - nu ** 2 / 4 * L
                if s0 < 0:
                    for b in range(J + 1):
                        s = s0
                        for _ in range(b):
                            s = math.log(1 + s2) + nu * s
                        val = min(0.0, .5 * math.log(2) + nu * s)
                        bound = math.log(6) + J * math.log(1 + s2) + .5 * math.log(n / nu) - .25 * nu ** (J + 3) * L
                        good &= val <= bound + 1e-9
    report("constants of Steps 3-5 and of Remark 10.2", good, f"(i): {c1:.4f} < 4, Remark 10.2: {c2:.4f} < 4")
    # Proposition 8.1(c): exponent balance for random parameters
    good = True
    for _ in range(2000):
        nu, eta, th, lC = rng.uniform(.5, .999), rng.uniform(1e-3, 1), rng.uniform(.01, 1), rng.uniform(0.01, 5)
        CQ = 4 * (1 + eta) * lC / ((1 - nu) * th) * (1 + 1e-9)
        ap = 1 / (2 * (1 - nu))
        heads = 4 * ap * (1 + eta)
        good &= ap >= 1 - 1e-12 and abs(2 * eta / (2 * (1 + eta)) + 1 / (1 + eta) - 1) < 1e-12
        good &= heads * lC < th / 2 * CQ and abs(1 / (2 * ap) - (1 - nu)) < 1e-12
    report("Proposition 8.1(c): parameters and balance of the exponents", good)


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    part5()
    print(f"{sum(ok_all)} of {len(ok_all)} checks passed")
