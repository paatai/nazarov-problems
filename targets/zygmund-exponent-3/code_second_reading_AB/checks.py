"""Curated by Paata Ivanisvili

Numerical checks for second_reading_AB.md (nothing here is part of a proof).
 1. Counting step (2) in the proof of Proposition A, exact integers: smallest proportion of good steps l in [N/2,N], over random and
    extreme points x in holes; the output says which hypotheses hold with c0 = 2^-13.
 2. log C(E,Lambda) for periodic sets with many levels: smallest eigenvalue of (hat 1_E(l-l')), L up to 60 levels. First for Sidon sets of
    low frequencies (they do not resolve the fine levels), then for unions of dilated Sidon sets, frequencies comparable with 1/d_j, j = 1..J.
 3. Section 2.1 of the reading: tail of the Gram eigenvalues against (n+1)^2 kappa^2 s for random families.
 4. Section 1 of the reading: D_eta F for an arc F and eta close to 1; the inclusion [x,x+r/2] in D_eta F; the gain claim (exact measures).
 5. Growth step in the auditor's proof of Proposition B: max(|H-F|/|F|, |U-H|/|H|) against gamma = eta/288 for sets of cells on a circle.
"""
import math
import random
from itertools import combinations
import numpy as np
from mpmath import mp, mpf, matrix, eigsy, expjpi, log


def part1():
    rng = random.Random(1)
    c1 = 1 / 64
    c0 = 2 ** -13
    for n, Q, b in ((8, 2 ** 18, 1), (8, 2 ** 18, 2), (8, 2 ** 18, 3), (12, 98317, 2), (32, 2 ** 21, 2), (8, 2 ** 16, 2), (32, 2 ** 18, 2),
                    (64, 2 ** 14, 2), (64, 2 ** 12, 2)):
        N = int(c1 * Q ** b // n)
        if N < 4:
            print(f"   n={n} Q={Q} b={b}: N = {N} too small"); continue
        rmax = max(1, int(Q * c0 / n))
        r = [rng.randint(1, rmax) for _ in range(b)]                  # level p+1 is index 0 (coarsest), unit lambda
        place = [rng.randrange(0, Q - r[j]) for j in range(b)]
        small = max(r) / Q <= c0 / n
        divisors = n * sum(Q % g == 0 for g in range(1, n + 1)) <= c0 * Q
        note = f"rho_j <= c0/n: {'yes' if small else 'NO'}, divisor condition: {'yes' if divisors else 'NO'}"
        def inhole(pos):
            """pos: integer array in units of lambda; True if in a hole of one of the b levels"""
            out = np.zeros(pos.shape, bool)
            for j in range(b):
                cell = Q ** (b - 1 - j)                              # length of a d_{j+1}-cell in units of lambda
                idx = (pos // cell) % Q
                out |= (idx >= place[j]) & (idx < place[j] + r[j])
            return out
        lo = (N + 1) // 2                                            # all l if there are at most 40000, else a random sample
        ls = np.arange(lo, N + 1) if N - lo < 40000 else np.array([rng.randint(lo, N) for _ in range(40000)], dtype=np.int64)
        worst = 1.0
        for trial in range(60):
            j = rng.randrange(b)
            x = 0
            for i in range(b):                                       # digits of x: hole digit at level j, edges are tried often
                dig = rng.choice((place[i] - 1, place[i] + r[i], rng.randrange(Q))) % Q if i != j else rng.choice((place[i], place[i] + r[i] - 1))
                x = x * Q + dig
            good = np.ones(len(ls), bool)
            for m in list(range(1, n + 1)) + list(range(-n, 0)):
                good &= ~inhole(x + 10 * Q ** b + m * ls)
            worst = min(worst, float(good.mean()))
        print(f"   n={n:3d} Q={Q:6d} b={b} N={N}: smallest proportion of good l = {worst:.3f}   ({note})")


def sidon(p):
    return sorted(2 * p * k + (k * k) % p for k in range(p))


def part2():
    mp.dps = 60
    for p, M, invd1, Q, r, J in ((7, 8, 16, 40, 1, 0), (7, 8, 16, 80, 2, 0), (11, 8, 128, 40, 1, 0), (11, 8, 128, 80, 2, 0),
                                 (5, 8, 32, 40, 1, 2), (5, 8, 32, 40, 2, 4), (5, 8, 32, 40, 4, 4)):
        lam = sorted(set(sidon(p)) | {invd1 * Q ** j * a for j in range(J) for a in sidon(p)})
        cnt = {}
        for a in lam:
            for b in lam:
                if a != b: cnt[a - b] = cnt.get(a - b, 0) + 1
        diffs = sorted(set(a - b for a in lam for b in lam))
        d1 = mpf(1) / invd1
        rows = []
        for L in (0, 1, 2, 5, 10, 20, 40, 60):
            rng = random.Random(4)
            place = [rng.randrange(0, Q - r + 1) for _ in range(L)]
            hat = {}
            for m in diffs:
                d = d1 / mpf(Q) ** L                                 # d_{L+1}
                phi = d if m == 0 else (1 - expjpi(-2 * m * d)) / (2j * mp.pi * m)
                for j in range(L - 1, -1, -1):
                    d = d1 / mpf(Q) ** (j + 1)                       # d_{j+2}: cells inside a d_{j+1}-cell
                    z = expjpi(-2 * m * d)
                    full = Q if m == 0 or z == 1 else (1 - z ** Q) / (1 - z)
                    phi = phi * (full - sum(z ** i for i in range(place[j], place[j] + r)))
                z = expjpi(-2 * m * d1)
                hat[m] = phi * sum(z ** k for k in range(M))
            A = matrix(2 * len(lam))                                 # real symmetric form of the Hermitian matrix
            for i, a in enumerate(lam):
                for k, b in enumerate(lam):
                    h = mp.mpc(hat[a - b]); q = len(lam)
                    A[i, k] = h.real; A[i + q, k + q] = h.real; A[i, k + q] = h.imag; A[i + q, k] = -h.imag
            ev = min(eigsy(A, eigvals_only=True))
            rows.append((L, float(hat[0].real), float(-log(ev))))
        print(f"   |I|={M}/{invd1}, Q={Q}, r={r}, " + (f"Sidon set of {p} elements" if J == 0 else f"{len(lam)} frequencies on {J + 1} scales, R = {max(cnt.values())}") + ": (L, mu, log C, log C - log(1/mu)) = " + "  ".join(f"({L},{mu:.4f},{c:.2f},{c + math.log(mu):.2f})" for L, mu, c in rows))


def part3():
    rng = np.random.default_rng(2)
    worst = 0.0
    for _ in range(200):
        n, s = int(rng.integers(1, 4)), int(rng.integers(5, 10))
        V = rng.normal(size=(12, n)) @ rng.normal(size=(n, s)) + 10 ** rng.uniform(-3, 0.5) * rng.normal(size=(12, s))
        kap2 = max(np.linalg.eigvalsh(V[:, J].T @ V[:, J])[0] for J in combinations(range(s), n + 1))
        tail = np.sum(np.sort(np.linalg.eigvalsh(V.T @ V))[:s - n])
        worst = max(worst, tail / ((n + 1) ** 2 * kap2 * s))
    print(f"   tail / ((n+1)^2 kappa^2 s): largest value {worst:.3f} (must be <= 1)")


def in_D(x, F, eta, S):
    """F: list of (a,b) in [0,1); test the scales S; F is extended periodically"""
    per = [(a + k, b + k) for k in (-1, 0, 1) for a, b in F]
    miss = lambda p, q: (q - p) - sum(max(0.0, min(b, q) - max(a, p)) for a, b in per)
    return any(miss(x - s, x) <= eta * s + 1e-12 and miss(x, x + s) <= eta * s + 1e-12 for s in S)


def part4():
    S = np.linspace(0.001, 0.5, 500)
    for ell, eta in ((0.4, 0.3), (0.4, 0.49), (0.4, 0.55), (0.4, 0.7), (0.4, 0.9)):
        xs = np.linspace(ell + 0.002, 0.998, 300)
        ex = [x for x in xs if in_D(x, [(0.0, ell)], eta, S)]
        print(f"   F = [0,{ell}], eta = {eta}: points of D_eta F outside F: " + (f"[{min(ex):.3f}, {max(ex):.3f}]" if ex else "none"))
    rng = random.Random(5)
    bad = checked = bad2 = 0
    least = 9.0
    for _ in range(300):
        eta = rng.uniform(0.05, 0.95)
        k = rng.randint(2, 9)
        c = sorted(rng.random() for _ in range(2 * k))
        F = [(c[2 * i], c[2 * i + 1]) for i in range(k)]
        for _ in range(20):
            a, b = rng.choice(F); x = a + rng.random() * (b - a)
            r = exact_r(x, F, eta)
            for _ in range(5):
                t = rng.random() * r / 2
                checked += 1
                bad += not in_D(x + t, F, eta, [t])
            if r < 0.5:                                              # step (3): some arc of length r/16 gains, or everything is covered
                hole = missing(x, x + r, F)
                bad2 += abs(hole - eta / 2 * r) > 1e-12
                least = min(least, gain(x, r, F) / (min(eta / 2, 1 / 32) * r))
    print(f"   inclusion [x,x+r/2] in D_eta F, r(x) computed exactly: {checked} points checked, {bad} failures")
    print(f"   |[x,x+r] minus F| = (eta/2) r: {bad2} failures; |(U cap [x,x+r]) minus F| / (min(eta/2,1/32) r): smallest value {least:.7f} (must be >= 1 up to rounding; equality occurs)")


def missing(p, q, F):
    return (q - p) - sum(max(0.0, min(b + k, q) - max(a + k, p)) for k in (-1, 0, 1) for a, b in F)


def exact_r(x, F, eta):
    """largest r <= 1/2 with |[x,x+t] minus F| <= (eta/2) t for 0 < t <= r; the condition can fail for the first time only inside a gap"""
    per = sorted((a + k, b + k) for k in (0, 1) for a, b in F)
    pos = [iv for iv in per if iv[1] > x]
    miss, end = 0.0, pos[0][1]
    for (a, b) in pos[1:]:
        t = (end - x - miss) / (1 - eta / 2)                         # solution of miss + (t - (end-x)) = (eta/2) t
        if x + t <= a:
            return min(t, 0.5)
        miss += a - end; end = b
        if end - x > 0.5:
            return 0.5
    return 0.5


def gain(x, r, F):
    """|(U cap [x,x+r]) minus F|, U = union of the arcs of length w = r/16 in [x,x+r] with at least half of their measure in F;
    no grid: u -> |[u,u+w] cap F| is piecewise linear with known break points"""
    w = r / 16
    per = [(a + k, b + k) for k in (0, 1) for a, b in F]
    m = lambda u: sum(max(0.0, min(b, u + w) - max(a, u)) for a, b in per) - w / 2
    end = x + r - w
    br = sorted({x, end} | {q for ab in per for z in ab for q in (z, z - w) if x < q < end})
    arcs = []
    for u, v in zip(br, br[1:]):
        fu, fv = m(u), m(v)
        if fu >= -1e-13 and fv >= -1e-13: arcs.append((u, v + w))
        elif fu >= -1e-13: arcs.append((u, u + (v - u) * max(fu, 0) / (max(fu, 0) - fv) + w))
        elif fv >= -1e-13: arcs.append((v - (v - u) * max(fv, 0) / (max(fv, 0) - fu), v + w))
    return sum(missing(u, v, F) for u, v in union(arcs))


def union(arcs):
    U = []
    for u, v in sorted(arcs):
        if U and u <= U[-1][1]: U[-1][1] = max(U[-1][1], v)
        else: U.append([u, v])
    return U


def random_cells(rng, M):
    """a set of cells (True = in F) of one of four types"""
    kind = rng.integers(4)
    F = np.zeros(M, bool)
    if kind == 0:                                                    # arcs and gaps with log-uniform lengths
        x, inside = 0, True
        while x < M:
            l = int(2 ** rng.uniform(2, 8)) if inside else max(1, int(2 ** rng.uniform(0, 8)))
            if inside: F[x:x + l] = True
            x += l; inside = not inside
    else:                                                            # holes at one, two or three scales removed from an arc or from everything
        F[:int(M * rng.choice([1, 0.5, 0.25]))] = True
        for _ in range(kind):
            per = int(2 ** rng.uniform(4, 9)); hole = max(1, int(per * 2 ** rng.uniform(-5, -0.5)))
            for y in range(0, M, per):
                z = y + (int(rng.integers(0, per - hole + 1)) if rng.random() < 0.5 else (per - hole) // 2)
                F[z:min(M, z + hole)] = False
    F[M - 1] = False
    return F


def part5():
    rng = np.random.default_rng(3)
    M = 4096
    for eta in (0.9, 0.5, 0.25, 0.1):
        gamma, least, done, full = eta / 288, 1e9, 0, 0
        for _ in range(250):
            F = random_cells(rng, M)
            if not F.any(): continue
            miss = np.concatenate([[0], np.cumsum(np.tile(~F, 3))])
            x = np.arange(M, 2 * M)
            D = np.zeros(M, bool)
            for s in range(1, M // 2 + 1):
                D |= (miss[x] - miss[x - s] <= eta * s) & (miss[x + s] - miss[x] <= eta * s)
            H = F | (D & np.roll(D, -1))                             # a cell belongs to H if both end points belong to D_eta F
            if F.mean() >= 1 - eta / 2 or H.all():
                full += 1; continue
            k = int(np.nonzero(~H)[0][0]) + 1                        # start after a cell outside H
            G = np.roll(H, -k)
            d = np.diff(np.concatenate([[0], G.astype(int), [0]]))
            comp = list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
            ls = sorted((b - a for a, b in comp), reverse=True)
            med = next(l for i, l in enumerate(ls) if 2 * sum(ls[:i + 1]) >= G.sum())      # 8 delta* : components of length >= med carry half
            ext = union([(a - (b - a) / 16, b + (b - a) / 16) for a, b in comp if b - a <= med] + [(float(a), float(b)) for a, b in comp])
            size = min(float(M), sum(v - u for u, v in ext) - max(0.0, ext[-1][1] - M - ext[0][0]) * (len(ext) > 1))
            least = min(least, max((H.sum() - F.sum()) / F.sum(), (size - H.sum()) / H.sum()) / gamma)
            done += 1
        print(f"   eta = {eta}: {done} sets ({full} more with F_1 = circle at once), smallest max(|H-F|/|F|, |U-H|/|H|) = {least:.1f} gamma (must be >= 1)")


if __name__ == "__main__":
    print("1. counting step of Proposition A"); part1()
    print("2. periodic sets with many levels"); part2()
    print("3. Gram tail"); part3()
    print("4. Proposition B, own proof"); part4()
    print("5. Proposition B, growth step of the auditor"); part5()
