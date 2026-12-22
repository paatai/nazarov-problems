# Curated by Paata Ivanisvili
"""Exact checks (integers and fractions) for paper/zygmund-union-large-sets, draft 1.

A  parameters of Section 2 on a grid of (J, R, m)
B  Theorem 3 for incidence graphs of projective planes and for other graphs without 4-cycles
C  Lemma 7.1 and uniqueness of the digits
D  Lemma 5.1 and the block version in Lemma 7.3: the translation y(theta)
E  the count (7.8): a cluster is not well placed for at most d*r offsets
No proof depends on these checks.
"""
import itertools
import math
import random
from fractions import Fraction as F

random.seed(20261222)


def part_A():
    n = 0
    for J in range(1, 7):
        for R in (1, 2, 3, 5, 10, 50):
            for k in range(1, 40):
                s = F(k, 40 * J)                       # 0 < s < 1/J
                m = 1 - F(1, J) + s
                m1 = m - s / 2
                c0 = J * s / 4
                N = math.floor(4 * J * R / s**2)
                kap = F(1, 16 * J * J * R)
                eta = s / 4
                assert N >= 4 * J**3 * R
                assert J * (1 - m1 + eta) == 1 - c0 and 0 < c0 < 1
                assert J * kap + F(1, 4) <= F(1, 2) and R * kap == F(1, 16 * J * J)
                assert R / (4 * eta**2) == 4 * R / s**2
                c = s / (8 * N)
                assert N * c < m - m1 and c <= m1 * kap and m1 >= s / 2
                nu0 = s / (4 * N)
                assert s * kap >= nu0 and m >= s
                assert m - s / 4 >= m1
                X = 2 * J * R / s
                assert X >= 2 and 1 / s <= X / 2 and N <= 2 * X / s <= X * X
                # (A0 N^3 / nu0^2) with nu0 = s/(4N) equals 16 A0 N^5 / s^2
                assert F(N**3) / nu0**2 == 16 * F(N**5) / s**2
                n += 1
    print("A  parameters of Section 2: all inequalities hold for", n, "triples (J,R,m)")


def Rmax(S):
    cnt = {}
    S = list(S)
    for a in S:
        for b in S:
            if a != b:
                cnt[a - b] = cnt.get(a - b, 0) + 1
    return max(cnt.values(), default=0)


def plane(q):
    pts = []
    for v in itertools.product(range(q), repeat=3):
        nz = [x for x in v if x]
        if nz and nz[0] == 1:
            pts.append(v)
    E = [(i, len(pts) + j) for i, p in enumerate(pts) for j, l in enumerate(pts)
         if sum(a * b for a, b in zip(p, l)) % q == 0]
    return 2 * len(pts), E


def c4free(nv, tries):
    adj = [set() for _ in range(nv)]
    E = []
    for _ in range(tries):
        u, v = random.sample(range(nv), 2)
        if v in adj[u]:
            continue
        # a new edge uv closes a 4-cycle iff there is a path of length 3 from u to v
        if any(v in adj[y] for x in adj[u] for y in adj[x] if y != u and x != v):
            continue
        adj[u].add(v)
        adj[v].add(u)
        E.append((u, v))
    return nv, E


def part_B():
    graphs = [("plane q=2", plane(2)), ("plane q=3", plane(3)), ("plane q=5", plane(5))]
    graphs += [("random %d" % i, c4free(30, 900)) for i in range(4)]
    for name, (nv, E) in graphs:
        r = [10**(i + 1) for i in range(nv)]
        random.shuffle(r)
        L1 = {r[u] + r[v] for u, v in E}
        L2 = set(r)
        assert len(L1) == len(E) and not (L1 & L2)
        R1, R2 = Rmax(L1), Rmax(L2)
        assert R1 <= 1 and R2 <= 1
        A = F(2 * len(E), nv)
        U = sorted(L1 | L2)
        # (a) for random partitions, for the trivial one, for singletons and for the stars
        worst = None
        parts = [{x: 0 for x in U}, {x: x for x in U}]
        star = {x: x for x in L2}
        for u, v in E:
            star[r[u] + r[v]] = r[u]
        parts.append(star)
        for k in (2, 3, 5, 10):
            for _ in range(10):
                parts.append({x: random.randrange(k) for x in U})
        for P in parts:
            cl = {}
            for x in U:
                cl.setdefault(P[x], []).append(x)
            Rp = max(Rmax(c) for c in cl.values())
            K = {}
            for a in U:
                for b in U:
                    if a != b and P[a] != P[b]:
                        K[a - b] = K.get(a - b, 0) + 1
            K = max(K.values(), default=0)
            assert A <= Rp + 2 * K
            worst = Rp + 2 * K if worst is None else min(worst, Rp + 2 * K)
        # (b) random maps in both directions
        l1, l2 = sorted(L1), sorted(L2)
        bmin = cmin = 10**9
        for _ in range(20):
            phi = {b: random.choice(l1) for b in l2}
            c = {}
            for a in l1:
                for b in l2:
                    if phi[b] != a:
                        c[a - b] = c.get(a - b, 0) + 1
            bmin = min(bmin, max(c.values()))
            phi = {a: random.choice(l2) for a in l1}
            c = {}
            for a in l1:
                for b in l2:
                    if phi[a] != b:
                        c[a - b] = c.get(a - b, 0) + 1
            cmin = min(cmin, max(c.values()))
        assert bmin >= A - 1 and cmin >= A / 2
        print("B  %-10s |V|=%3d |E|=%3d A=%-6s R(L1)=%d R(L2)=%d  min R'+2K=%d  min(b1)=%d min(b2)=%d"
              % (name, nv, len(E), A, R1, R2, worst, bmin, cmin))


def chains(D, length, count, divis=True):
    q0 = 2 * D + 2
    for _ in range(count):
        N = [random.randint(1, 5)]
        for _ in range(length - 1):
            N.append(N[-1] * (q0 + random.choice((0, 0, 1, 2, 5))))
        yield N


def part_C():
    n = 0
    for D in (1, 2):
        for N in chains(D, 4, 6):
            sums = {}
            for a in itertools.product(range(-2 * D, 2 * D + 1), repeat=4):
                if not any(a):
                    continue
                v = sum(x * y for x, y in zip(a, N))
                p = max(i for i in range(4) if a[i])
                q = min(i for i in range(4) if a[i])
                assert abs(v) * (2 * D + 1) >= N[p]
                if q + 1 < 4:
                    assert v % N[q + 1] != 0
                n += 1
            for k in itertools.product(range(-D, D + 1), repeat=4):
                v = sum(x * y for x, y in zip(k, N))
                assert v not in sums
                sums[v] = k
    print("C  Lemma 7.1 (a), (b) and uniqueness of the digits: ", n, "digit families, no exception")


def distZ(x):
    x = x - math.floor(x)
    return min(x, 1 - x)


def part_D():
    worst51 = worst73 = F(0)
    for _ in range(300):
        rho = random.randint(2, 9)
        n = random.randint(2, 7)
        J = random.randint(0, n - 1)
        N = [random.randint(1, 9)]
        for j in range(1, n):
            if j + 1 <= max(J, 1):                      # no condition below position J
                N.append(N[-1] + random.randint(1, 5))
            else:
                N.append(N[-1] * rho + random.randint(0, 5))
        th = [F(random.randrange(997), 997) for _ in range(n)]
        y = F(0)
        for j in range(J, n):
            t = N[j] * y - th[j]
            fl = math.floor(t + F(1, 2))
            dl = -(t - fl) / N[j]
            if dl == -F(1, 2 * N[j]):
                dl = F(1, 2 * N[j])
            assert -F(1, 2 * N[j]) < dl <= F(1, 2 * N[j])
            y += dl
            assert (N[j] * y - th[j]).denominator == 1
        b = F(1, 2 * (rho - 1))
        for j in range(n):
            e = distZ(N[j] * y - (th[j] if j >= J else 0))
            assert e <= b
            worst51 = max(worst51, e / b)
    for _ in range(300):
        D = random.choice((1, 2, 3))
        g = random.randint(1, 3)
        N = next(chains(D, 14, 1))
        starts = [0] + sorted(random.sample(range(2, 14), 2))
        th = [F(random.randrange(997), 997) for _ in starts]
        y = F(0)
        for p, t0 in zip(starts, th):
            t = N[p] * y - t0
            y -= (t - math.floor(t + F(1, 2))) / N[p]
        ends = starts[1:] + [14]
        for a, (p, e) in enumerate(zip(starts, ends)):
            last = a == len(starts) - 1
            for j in range(p, e if last else e - g):
                err = distZ(N[j] * y - F(N[j], N[p]) * th[a])
                bound = F(1, (2 * D + 2)**g)
                assert err <= bound
                worst73 = max(worst73, err / bound)
    print("D  Lemma 5.1: 300 cases, largest error/bound = %.3f; blocks: 300 cases, largest error/bound = %.3f"
          % (float(worst51), float(worst73)))


def part_E():
    n = 0
    for d in (1, 2, 3, 4):
        for r in (1, 2, 3):
            for ell in (r + 1, 7, 12, 25):
                for _ in range(60):
                    c = [random.randint(1, 40)]
                    for _ in range(random.randint(0, d - 1)):
                        c.append(c[-1] + random.randint(1, r))
                    bad = 0
                    for o in range(1, ell + 1):
                        starts = sorted({1} | {o + i * ell for i in range(0, 80)})
                        blk = max(i for i, p in enumerate(starts) if p <= c[0])
                        end = starts[blk + 1]
                        good = c[-1] < end and all(j < end - r for j in c)
                        crit = not any(c[0] < p <= c[-1] + r for p in starts)
                        assert good == crit
                        bad += not good
                    assert bad <= d * r
                    n += 1
    print("E  offsets: ", n, "clusters, never more than d*r bad offsets; criterion in the text confirmed")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
