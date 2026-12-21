# Numerical sanity checks (evidence only) for sections 5 and 6 of constructor_A.md, m = 2.
# (1) Lemma 6.3; (2) Lemma 6.2 on ridge functions; (3) Lemma 6.4; (4) the determinant inequality of
# Proposition 6.5; (5) the combinatorial inequality behind Lemma 5.1.
import itertools
import math
import numpy as np
import mpmath as mp

rng = np.random.default_rng(1)
mp.mp.dps = 120
m = 2


def frame(c):
    q, _ = np.linalg.qr(np.column_stack([c, rng.normal(size=(3, 2))]))
    if q[:, 0] @ c < 0:
        q[:, 0] *= -1
    return q[:, 1:]


def rot(v, angle, axis):
    axis = axis / np.linalg.norm(axis)
    return v * math.cos(angle) + np.cross(axis, v) * math.sin(angle) + axis * (axis @ v) * (1 - math.cos(angle))


def check_offdiag(trials=20000):
    worst = -1e9
    for _ in range(trials):
        n = int(rng.integers(100, 3000))
        d = int(rng.integers(1, min(n // 2, 60)))
        rho = rng.uniform(0, min(math.sqrt(n) / 10, 4))
        delta = min(math.pi / 2, abs(rng.normal()) * rng.choice([1, 5, 30]) / math.sqrt(n))
        c = np.array([1.0, 0, 0])
        cp = np.array([math.cos(delta), math.sin(delta), 0])
        w = rng.normal(size=2) + 1j * rng.normal(size=2)
        w *= rho / np.linalg.norm(w)
        op = np.column_stack([[-math.sin(delta), math.cos(delta), 0], [0, 0, 1]])
        z = cp + op @ w / math.sqrt(n)
        a, b = abs(z[0]), math.sqrt(abs(z[1]) ** 2 + abs(z[2]) ** 2)
        logs = [math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1)
                + 2 * (n - j) * math.log(max(a, 1e-300)) + (2 * j * math.log(b) if j else 0.0) for j in range(d + 1)]
        top = max(logs)
        lhs = 0.5 * (top + math.log(sum(math.exp(x - top) for x in logs)))
        rhs = d * math.log(6) + 4 * rho ** 2 - n * delta ** 2 / 32
        worst = max(worst, lhs - rhs)
    return worst


def hermite_eval(nodes, phi_derivs, t):
    # Newton form with doubled nodes; phi_derivs(x) = (phi, phi')
    z = [x for x in nodes for _ in range(2)]
    N = len(z)
    tab = [[mp.mpf(0)] * N for _ in range(N)]
    for i in range(N):
        tab[i][0] = phi_derivs(z[i])[0]
    for j in range(1, N):
        for i in range(N - j):
            if z[i + j] == z[i]:
                tab[i][j] = phi_derivs(z[i])[1]
            else:
                tab[i][j] = (tab[i + 1][j - 1] - tab[i][j - 1]) / (z[i + j] - z[i])
    s, pr = mp.mpc(0), mp.mpc(1)
    for j in range(N):
        s += tab[0][j] * pr
        pr *= t - z[j]
    return s


def check_kergin(trials=60):
    # for a ridge function g(w) = phi(a.w) the map L is one-variable Hermite interpolation of phi at a.x_b
    worst = 0
    for _ in range(trials):
        k = int(rng.integers(1, 9))
        r = math.sqrt(k)
        spread = 10.0 ** (-rng.uniform(0, 6))
        x = spread * r * rng.uniform(-0.7, 0.7, size=(k, 2))
        a = rng.normal(size=2)
        a *= rng.uniform(0.2, 2.0) * r / np.linalg.norm(a)
        nodes = [mp.mpf(float(v)) for v in x @ a]
        rho = rng.uniform(0.5, 2) * r
        w = rng.normal(size=2) + 1j * rng.normal(size=2)
        w *= rho / np.linalg.norm(w)
        val = abs(hermite_eval(nodes, lambda s: (mp.exp(s), mp.exp(s)), mp.mpc(complex(w @ a))))
        bound = 2 * mp.exp(np.linalg.norm(a) * (r + 2 * math.e * (rho + r)))
        worst = max(worst, float(val / bound))
    return worst


def rows(n, c, O, pts, c0, O0, d):
    # rows: functionals (P(x), dP(x)) at chart (c,O); columns: basis e_beta at chart (c0,O0), |beta| <= d
    idx = [(i, j) for i in range(d + 1) for j in range(d + 1 - i)]
    out = []
    for x in pts:
        z = [mp.mpf(float(c[i])) + (mp.mpf(float(O[i, 0])) * x[0] + mp.mpf(float(O[i, 1])) * x[1]) / mp.sqrt(n) for i in range(3)]
        dz = [[mp.mpf(float(O[i, l])) / mp.sqrt(n) for i in range(3)] for l in range(2)]
        lin = lambda v: (sum(mp.mpf(float(c0[i])) * v[i] for i in range(3)),
                         sum(mp.mpf(float(O0[i, 0])) * v[i] for i in range(3)),
                         sum(mp.mpf(float(O0[i, 1])) * v[i] for i in range(3)))
        u0, u1, u2 = lin(z)
        D = [lin(v) for v in dz]
        r0, r1, r2 = [], [], []
        for (i, j) in idx:
            co = mp.sqrt(mp.factorial(n) / (mp.factorial(n - i - j) * mp.factorial(i) * mp.factorial(j)))
            p = n - i - j
            r0.append(co * u0 ** p * u1 ** i * u2 ** j)
            for l, r_ in ((0, r1), (1, r2)):
                a, b1, b2 = D[l]
                s = p * u0 ** (p - 1) * a * u1 ** i * u2 ** j
                if i:
                    s += u0 ** p * i * u1 ** (i - 1) * b1 * u2 ** j
                if j:
                    s += u0 ** p * u1 ** i * j * u2 ** (j - 1) * b2
                r_.append(co * s)
        out += [r0, r1, r2]
    return mp.matrix(out)


def logdet(A):
    return mp.log(abs(mp.det(A * A.T)))


def cluster(k, r, spread):
    base = rng.uniform(-0.5, 0.5, size=2) * r
    return [[mp.mpf(float(v)) for v in base + spread * r * rng.uniform(-0.3, 0.3, size=2)] for _ in range(k)]


def pair_sum(pts, r):
    return sum(mp.log(2 * r / mp.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)) for p, q in itertools.combinations(pts, 2))


def check_one_ball(n=200):
    worst = 0
    for k in (1, 2, 3, 4, 5):
        r = math.sqrt(k)
        c = np.array([1.0, 0, 0])
        O = np.array([[0, 0], [1.0, 0], [0, 1.0]])
        for e in (0, 1, 2, 4):
            pts = cluster(k, r, 10.0 ** (-e))
            L = logdet(rows(n, c, O, pts, c, O, 2 * k - 1))
            worst = min(worst, float((L + 12 * pair_sum(pts, r)) / k ** 2))
    return worst


def exact_cov(n, cs, fr, pts):
    # exact covariance of (P_i(x), dP_i(x)) from the kernel (z.z')^n, z = c_i + O_i x / sqrt(n)
    sq = mp.sqrt(n)
    items = []
    for i in range(len(cs)):
        o = [[mp.mpf(float(fr[i][a, l])) for a in range(3)] for l in range(2)]
        for x in pts[i]:
            z = [mp.mpf(float(cs[i][a])) + (o[0][a] * x[0] + o[1][a] * x[1]) / sq for a in range(3)]
            items.append((z, o))
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    N = 3 * len(items)
    A = mp.matrix(N, N)
    for p, (z, o) in enumerate(items):
        for q, (zz, oo) in enumerate(items):
            s = dot(z, zz)
            sx = [dot(o[l], zz) / sq for l in range(2)]
            sy = [dot(z, oo[l]) / sq for l in range(2)]
            A[3 * p, 3 * q] = s ** n
            for l in range(2):
                A[3 * p + 1 + l, 3 * q] = n * s ** (n - 1) * sx[l]
                A[3 * p, 3 * q + 1 + l] = n * s ** (n - 1) * sy[l]
                for k in range(2):
                    A[3 * p + 1 + l, 3 * q + 1 + k] = n * (n - 1) * s ** (n - 2) * sx[l] * sy[k] + n * s ** (n - 1) * dot(o[l], oo[k]) / n
    return A


def check_many_balls(n=400, k=3):
    # log det of the exact joint covariance minus the sum of the log dets of the one-ball matrices D_i D_i^T
    # (space of degree <= 2k-1 at each centre); Prop. 6.5 claims >= -N log 8 once the separation is large
    res = []
    r = math.sqrt(k)
    for D in (3.0, 4.5, 6.0, 9.0, 14.0):
        c1 = np.array([1.0, 0, 0])
        cs = [c1, rot(c1, D / math.sqrt(n), np.array([0, 0, 1.0])), rot(c1, D / math.sqrt(n), np.array([0, 1.0, 0]))]
        fr = [frame(c) for c in cs]
        pts = [cluster(k, r, 10.0 ** (-e)) for e in (0, 2, 3)]
        single = sum(logdet(rows(n, cs[i], fr[i], pts[i], cs[i], fr[i], 2 * k - 1)) for i in range(3))
        joint = mp.log(mp.det(exact_cov(n, cs, fr, pts)))
        full_single = sum(mp.log(mp.det(exact_cov(n, [cs[i]], [fr[i]], [pts[i]]))) for i in range(3))
        res.append((D, float(joint - single), float(joint - full_single), float(-27 * math.log(8))))
    return res


def check_unequal_radii(n=900):
    # as check_many_balls, with one large ball (k = 7) and three small ones (k = 1, 2, 1)
    res = []
    ks = [7, 1, 2, 1]
    for D in (6.0, 8.0, 12.0):
        c1 = np.array([1.0, 0, 0])
        a = D / math.sqrt(n)
        cs = [c1, rot(c1, a, np.array([0, 0, 1.0])), rot(c1, a, np.array([0, 1.0, 0])), rot(c1, -a, np.array([0, 1.0, 0.3]))]
        fr = [frame(c) for c in cs]
        for e in (0, 2):
            pts = [cluster(k, math.sqrt(k), 10.0 ** (-e)) for k in ks]
            single = sum(logdet(rows(n, cs[i], fr[i], pts[i], cs[i], fr[i], 2 * ks[i] - 1)) for i in range(4))
            joint = mp.log(mp.det(exact_cov(n, cs, fr, pts)))
            res.append((D, e, float(joint - single), -3 * sum(ks) * math.log(8)))
    return res


def check_combinatorial(trials=300):
    # avg ell <= C (1 + sup_t (1 + t log 2) avg[(q_t/K)^(1/m) 1{q_t>=2, q_t>=2^(-mt)K}])
    worst = 0
    for _ in range(trials):
        K = int(rng.integers(50, 500))
        pts = np.zeros((1, 2))
        scale = 0.5
        while len(pts) < K:
            b = int(rng.integers(1, 5))
            pts = (pts[:, None, :] + scale * rng.uniform(-1, 1, size=(1, b, 2)) * rng.choice([1, 0.01])).reshape(-1, 2)
            pts = np.vstack([pts, rng.uniform(-0.7, 0.7, size=(int(rng.integers(0, 6)), 2))])
            scale *= 10.0 ** (-rng.uniform(0, 3))
        pts = pts[rng.permutation(len(pts))[:K]] + 1e-14 * rng.normal(size=(K, 2))
        dist = np.sqrt(((pts[:, None] - pts[None]) ** 2).sum(-1))
        off = ~np.eye(K, dtype=bool)
        ell = np.log(2 / dist[off]).mean()
        s = 0
        for t in range(0, 60):
            q = (dist <= 2.0 ** (1 - t)).sum(1)
            ok = (q >= 2) & (q >= 2.0 ** (-m * t) * K)
            s = max(s, (1 + t * math.log(2)) * np.where(ok, (q / K) ** (1 / m), 0).mean())
        worst = max(worst, ell / (1 + s))
    return worst


if __name__ == "__main__":
    print("(1) Lemma 6.3: max of log(lhs) - log(rhs) (must be <= 0):", round(check_offdiag(), 3))
    print("(2) Lemma 6.2(ii) on exponentials: max ratio |Lg|/bound (must be <= 1): %.3g" % check_kergin())
    print("(3) Lemma 6.4: min over tests of (log det + 4(m+1) sum ell)/k^2 (must stay bounded below):", round(check_one_ball(), 3))
    for D, a, a2, b in check_many_balls():
        print("(4) Prop. 6.5: separation %4.1f: log det(joint) - sum log det(D_i D_i^T) = %8.3f (claim >= %8.3f for large separation);"
              " minus full one-ball dets: %.2e" % (D, a, b, a2))
    for D, e, a, b in check_unequal_radii():
        print("(4b) unequal radii: separation %4.1f, cluster size 1e-%d: difference of log dets = %8.3f (claim >= %8.3f)" % (D, e, a, b))
    print("(5) Lemma 5.1, combinatorial core: max of avg ell/(1+s) over random hierarchical clusters:", round(check_combinatorial(), 3))
