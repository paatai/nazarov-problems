"""Evidence only: Monte Carlo for the outside mass of the lambda-transport (Theorem F1),
Out_lambda(U)/|U| = P(y not in U), c uniform in U, y uniform in S_lambda(c) = c + (delta(c)/lambda) K,
and a test of the one-dimensional Lemma F1b on random 1-Lipschitz profiles.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 check_F1_outside_mass.py
"""
import numpy as np

rng = np.random.default_rng(20261210)


def omega(lam):
    return (1 - lam) * (1 + 2 * lam) if lam >= 0.5 else 1.0


def unif_cube(m, n):
    return rng.uniform(-1.0, 1.0, size=(m, n))


def unif_ball(m, n):
    g = rng.standard_normal((m, n))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    r = rng.uniform(size=(m, 1)) ** (1.0 / n)
    return g * r


def unif_l1(m, n):
    e = rng.exponential(size=(m, n + 1))
    x = e[:, :n] / e.sum(axis=1, keepdims=True)
    s = rng.choice([-1.0, 1.0], size=(m, n))
    return x * s


def sample_in(region_sampler, inside, m, n):
    out = []
    got = 0
    while got < m:
        c = region_sampler(4 * m, n)
        c = c[inside(c)]
        out.append(c)
        got += len(c)
    return np.concatenate(out)[:m]


def run_case(name, n, lam, sample_U, inside_U, delta, sample_K, m=200000, chunk=20000):
    hits = 0
    for _ in range(m // chunk):
        c = sample_U(chunk, n)
        d = delta(c)
        y = c + (d / lam)[:, None] * sample_K(chunk, n)
        hits += int((~inside_U(y)).sum())
    q = hits / m
    se = np.sqrt(q * (1 - q) / m)
    return f"{name:34s} n={n:4d} lam={lam:4.2f}  Out/|U|={q:.4f} (+-{2*se:.4f})  " \
           f"Out/((1-lam)|U|)={q/(1-lam):.3f}  bound omega/(1-lam)={omega(lam)/(1-lam):.3f}"


def cube_in_cube(n, lam, m=200000):
    inside = lambda y: np.max(np.abs(y), axis=1) < 1
    delta = lambda c: 1 - np.max(np.abs(c), axis=1)
    return run_case("K=cube, U=cube", n, lam, unif_cube, inside, delta, unif_cube, m)


def ball_in_ball(n, lam, m=200000):
    inside = lambda y: np.linalg.norm(y, axis=1) < 1
    delta = lambda c: 1 - np.linalg.norm(c, axis=1)
    return run_case("K=ball, U=ball", n, lam, unif_ball, inside, delta, unif_ball, m)


def cube_U_ball_K(n, lam, m=200000):
    inside = lambda y: np.max(np.abs(y), axis=1) < 1
    delta = lambda c: 1 - np.max(np.abs(c), axis=1)
    return run_case("K=ball, U=cube", n, lam, unif_cube, inside, delta, unif_ball, m)


def cube_U_l1_K(n, lam, m=200000):
    inside = lambda y: np.max(np.abs(y), axis=1) < 1
    delta = lambda c: 1 - np.max(np.abs(c), axis=1)
    return run_case("K=cross-polytope, U=cube", n, lam, unif_cube, inside, delta, unif_l1, m)


def ball_U_cube_K(n, lam, m=200000):
    inside = lambda y: np.linalg.norm(y, axis=1) < 1

    def delta(c):
        s1 = np.abs(c).sum(axis=1)
        s2 = (c * c).sum(axis=1)
        return (-s1 + np.sqrt(s1 * s1 - n * (s2 - 1))) / n
    return run_case("K=cube, U=ball", n, lam, unif_ball, inside, delta, unif_cube, m)


def l1_U_cube_K(n, lam, m=200000):
    # U = open cross-polytope {|y|_1 < 1}; delta for the cube norm: largest r with c + r[-1,1]^n inside,
    # i.e. |c|_1 + n r = 1
    inside = lambda y: np.abs(y).sum(axis=1) < 1
    delta = lambda c: (1 - np.abs(c).sum(axis=1)) / n
    return run_case("K=cube, U=cross-polytope", n, lam, unif_l1, inside, delta, unif_cube, m)


def swiss_cheese(n, lam, holes, w, m=200000):
    # U = (-1,1)^n minus closed cubes h_j + w[-1,1]^n ; K = cube
    H = holes

    def inside(y):
        ok = np.max(np.abs(y), axis=1) < 1
        for h in H:
            ok &= np.max(np.abs(y - h), axis=1) > w
        return ok

    def delta(c):
        d = 1 - np.max(np.abs(c), axis=1)
        for h in H:
            d = np.minimum(d, np.max(np.abs(c - h), axis=1) - w)
        return d

    sU = lambda mm, nn: sample_in(unif_cube, inside, mm, nn)
    return run_case(f"K=cube, U=cube minus {len(H)} holes", n, lam, sU, inside, delta, unif_cube, m)


def lemma_F1b(trials=4000, N=4000):
    """Random 1-Lipschitz g >= 0 on [0,1] with g(1) = 0: check |O| <= 2|P| on a grid."""
    worst = 0.0
    for t in range(trials):
        lam = rng.uniform(0.5, 0.999)
        mu = 2 * lam - 1
        kind = t % 3
        if kind == 0:
            a = rng.uniform(-1, 1, size=N)
        elif kind == 1:
            k = rng.integers(1, 12)
            br = np.sort(rng.uniform(0, 1, size=k))
            vals = rng.uniform(-1, 1, size=k + 1)
            u = (np.arange(N) + 0.5) / N
            a = vals[np.searchsorted(br, u)]
        else:
            a = np.clip(lam + rng.standard_normal(N) * rng.uniform(0, 2) + rng.uniform(-1, 1), -1, 1)
        h = 1.0 / N
        # g(s_i) = max(0, sum_{j >= i} a_j h) evaluated at left grid points s_i = i h
        G = np.cumsum(a[::-1])[::-1] * h
        g = np.maximum(G, 0.0)
        s = np.arange(N) * h
        # a.e. derivative of g: -a where G > 0 (both endpoints), 0 where g = 0
        gnext = np.append(g[1:], 0.0)
        slope = -(gnext - g) / h  # = a on cells where G > 0 throughout
        O = (g >= lam * (1 - s)).mean()
        P = (slope > mu + 1e-12).mean()
        if O > 0:
            worst = max(worst, O / (2 * P) if P > 0 else np.inf)
    return worst


if __name__ == "__main__":
    lines = []
    for lam in (0.5, 0.75, 0.9, 0.99):
        for n in (1, 2, 5, 20, 200):
            lines.append(cube_in_cube(n, lam))
    for lam in (0.5, 0.9, 0.99):
        for n in (2, 5, 20, 100):
            lines.append(ball_in_ball(n, lam))
            lines.append(cube_U_ball_K(n, lam))
            lines.append(cube_U_l1_K(n, lam))
            lines.append(ball_U_cube_K(n, lam))
            lines.append(l1_U_cube_K(n, lam))
    for lam in (0.5, 0.9, 0.99):
        holes2 = [np.array(h) for h in ((0.3, 0.2), (-0.5, 0.4), (0.0, -0.6), (0.7, -0.7), (-0.6, -0.4))]
        lines.append(swiss_cheese(2, lam, holes2, 0.08))
        hg = [np.array((x, y)) for x in np.linspace(-0.8, 0.8, 5) for y in np.linspace(-0.8, 0.8, 5)]
        lines.append(swiss_cheese(2, lam, hg, 0.02))
        holes3 = [rng.uniform(-0.8, 0.8, size=3) for _ in range(12)]
        lines.append(swiss_cheese(3, lam, holes3, 0.05))
        holes10 = [rng.uniform(-0.8, 0.8, size=10) for _ in range(30)]
        lines.append(swiss_cheese(10, lam, holes10, 0.1))
    w = lemma_F1b()
    lines.append(f"Lemma F1b: max over 4000 random profiles of |O|/(2|P|) = {w:.4f} (should be <= 1)")
    print("\n".join(lines))
