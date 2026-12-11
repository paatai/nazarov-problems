"""Hostile audit of constructor F, part 2 (evidence only).

 1. high-precision rerun of the tightest 2D case of irregular_2d.py
 2. Lemma F1b: exhaustive / random search for the extremal ratio |O|/|P|
 3. Lemma F1e: exact spherical cap vs (1-mu^2)^{n/2}
 4. Lemma F1f: cross-polytope caps (Monte Carlo) vs e^{-n mu^2/32} + (sqrt e/2)^n
 5. Lemma F1d: random symmetric polytopes, caps vs (1 - s0 mu)/(2(1 - s0^n)),
    and the Brunn step |{w in K: <v,w> > t}| <= (1-t)|K|/2 for h_K(v) = 1
 6. high-dimensional outside mass: cube in cube (exact formula of E9(b) vs
    Monte Carlo), frames, boxes, ball and cross-polytope norms; Theorem F1
    with exact caps and optimised mu
 7. Theorem F2 algebra and Theorem F4 threshold n0; Corollary F2' numbers

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 caps_highdim.py
"""
import itertools
import numpy as np
from scipy.special import betainc
from scipy.optimize import brentq, linprog

rng = np.random.default_rng(7)


def hdr(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


# ---------------------------------------------------------------- 1
def rerun_tight():
    import irregular_2d as I
    K = I.NORMS[0]
    lams = (0.9, 0.97, 0.99)
    for U in (I.SETS[0], I.SETS[6]):
        outs = {l: [] for l in lams}
        f1a = {l: [] for l in lams}
        for _ in range(25):
            N = 80000
            C = U.sample(N)
            d = U.delta(K, C)
            TH = K.sample(N)
            TH = TH / K.norm(TH)[:, None]
            bt = U.exit(C, TH)
            Z = K.sample(N)
            for lam in lams:
                Y = C + (d / lam)[:, None] * Z
                outs[lam].append(1 - U.inside(Y).mean())
                f1a[lam].append((1 - lam ** 2) * (bt <= d / lam).mean())
        for lam in lams:
            o, a = np.mean(outs[lam]), np.mean(f1a[lam])
            so, sa = np.std(outs[lam]) / 5, np.std(f1a[lam]) / 5
            print("K=square U=%-11s lam=%.2f  Out=%.5f+-%.5f  F1a(iii)=%.5f+-%.5f  "
                  "(F1a-Out)/se=%+.1f" % (U.name, lam, o, so, a, sa, (a - o) / np.hypot(so, sa)))
    # exact 1D comparison: slab, F1a(ii) average (1-l)/(1+l) vs exact 1-l+l log(2l/(1+l))
    for lam in lams:
        print("1D exact: lam=%.2f  Out=%.6f  F1a(iii)=%.6f"
              % (lam, 1 - lam + lam * np.log(2 * lam / (1 + lam)), (1 - lam) / (1 + lam)))


# ---------------------------------------------------------------- 2
def ratio_binary(bits, lam, mu, h):
    return ratio_profile(np.where(bits, 1.0, mu), lam, mu, h)


def ratio_profile(a, lam, mu, h):
    """a = -g' piecewise constant on cells of width h ordered from beta
    leftwards (|a| <= 1); return |O|/|P| computed exactly for the piecewise
    linear g, the domain being cut where g first becomes negative."""
    bits = a > mu
    g_right = np.concatenate([[0.0], np.cumsum(a * h)[:-1]])
    g_left = g_right + a * h
    dist_right = h * np.arange(len(a))
    dist_left = dist_right + h
    # truncate the domain where g first becomes negative
    neg = np.nonzero(g_left < -1e-15)[0]
    m = neg[0] if len(neg) else len(a)
    # on cell j, F(s) = g(s) - lam (beta - s) is linear; measure of F >= 0
    Fr = g_right[:m] - lam * dist_right[:m]
    Fl = g_left[:m] - lam * dist_left[:m]
    meas = np.where((Fr >= 0) & (Fl >= 0), h,
                    np.where((Fr < 0) & (Fl < 0), 0.0,
                             h * np.maximum(Fr, Fl) / (np.abs(Fr) + np.abs(Fl) + 1e-300)))
    O = meas.sum()
    P = h * bits[:m].sum()
    return O / P if P > 0 else (np.inf if O > 0 else 0.0)


def f1b_search():
    print("Lemma F1b: sup |O|/|P| over profiles, against (1-mu)/(lam-mu)")
    worst = 0.0
    for lam in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
        for mu in (-0.9, -0.5, 0.0, 2 * lam - 1, (lam + max(2 * lam - 1, -0.99)) / 2):
            if not (-1 < mu < lam):
                continue
            bound = (1 - mu) / (lam - mu)
            best = 0.0
            m = 14
            for bits in itertools.product((0, 1), repeat=m):
                b = np.array(bits, bool)
                if not b.any():
                    continue
                best = max(best, ratio_binary(b, lam, mu, 1.0 / m))
            for _ in range(3000):
                m2 = rng.integers(20, 300)
                p = rng.uniform(0.02, 0.9)
                b = rng.uniform(size=m2) < p
                if not b.any():
                    continue
                best = max(best, ratio_binary(b, lam, mu, 1.0 / m2))
            # continuous profiles with a in [-1,1] (not only two values)
            for _ in range(2000):
                m2 = 400
                a = np.clip(np.cumsum(rng.normal(0, 0.3, m2)) * rng.uniform(0, 1)
                            + rng.uniform(-1, 1), -1, 1)
                r = ratio_profile(a, lam, mu, 1.0 / m2)
                if np.isfinite(r):
                    best = max(best, r)
            worst = max(worst, best / bound)
            print("  lam=%.2f mu=%+.3f  best=%.4f  bound=%.4f  ratio=%.4f"
                  % (lam, mu, best, bound, best / bound))
    print("  max best/bound = %.4f (must be <= 1)" % worst)
    # the attainment example of the text on [beta-3l, beta]
    print("  attainment example of the text, g(beta-3l) = l(4 lam - 1):",
          ", ".join("lam=%.2f: %+.2f" % (l, 4 * l - 1) for l in (0.1, 0.2, 0.25, 0.5)))


# ---------------------------------------------------------------- 3
def ball_caps():
    print("Lemma F1e: sigma_B{theta_1 > mu} = I_{1-mu^2}((n-1)/2, 1/2)/2 vs (1-mu^2)^{n/2}")
    worst = 0.0
    for n in list(range(1, 11)) + [20, 50, 100, 200, 1000]:
        for mu in np.linspace(0, 1 / np.sqrt(2), 41):
            exact = 0.5 if n == 1 else 0.5 * betainc((n - 1) / 2, 0.5, 1 - mu ** 2)
            if n == 1 and mu == 0:
                exact = 0.5
            bnd = (1 - mu ** 2) ** (n / 2)
            worst = max(worst, exact / bnd)
    print("  max exact/bound over n<=1000, mu in [0,1/sqrt2]: %.4f (must be <= 1)" % worst)
    # beyond 1/sqrt 2 the lemma is not claimed; check where it would fail
    fails = []
    for n in (1, 2, 3, 5, 10):
        for mu in np.linspace(1 / np.sqrt(2), 0.999, 300):
            exact = 0.5 if n == 1 else 0.5 * betainc((n - 1) / 2, 0.5, 1 - mu ** 2)
            if exact > (1 - mu ** 2) ** (n / 2):
                fails.append((n, round(mu, 3)))
                break
    print("  first failures beyond 1/sqrt2 (not claimed):", fails)


# ---------------------------------------------------------------- 4
def cross_caps():
    print("Lemma F1f: cross-polytope caps (Monte Carlo, 2e5 samples) vs e^{-n mu^2/32}+(sqrt e/2)^n")
    for n in (2, 5, 10, 20, 50, 100, 200):
        N = 200000 if n <= 50 else 50000
        E = rng.exponential(size=(N, n))
        eps = rng.choice([-1.0, 1.0], size=(N, n))
        TH = eps * E / E.sum(1, keepdims=True)
        rows = []
        for mu in (0.1, 0.25, 0.5, 0.75):
            vs = {"ones": np.ones(n), "e1": np.eye(n)[0],
                  "half": np.r_[np.ones(n // 2), np.zeros(n - n // 2)]}
            best = max(((TH @ v) > mu).mean() for v in vs.values())
            bnd = np.exp(-n * mu ** 2 / 32) + (np.sqrt(np.e) / 2) ** n
            rows.append("mu=%.2f cap=%.4f bnd=%.4f" % (mu, best, bnd))
            assert best <= bnd + 3 * np.sqrt(best / N) + 1e-3, (n, mu, best, bnd)
        print("  n=%4d  " % n + "  ".join(rows))


# ---------------------------------------------------------------- 5
def poly_caps():
    print("Lemma F1d on random symmetric polytopes K = [-1,1]^n cap {|<a_j,x>| <= 1}")
    worst_cap, worst_brunn = 0.0, 0.0
    for n in (2, 3, 4, 5):
        for trial in range(12):
            m = rng.integers(1, 6)
            A = rng.normal(size=(m, n)) * rng.uniform(0.3, 1.5)
            A = np.r_[A, np.eye(n)]
            chunks, tot = [], 0
            while tot < 60000:
                X = rng.uniform(-1, 1, (200000, n))
                X = X[(np.abs(X @ A.T) <= 1).all(1)]
                chunks.append(X)
                tot += len(X)
            X = np.concatenate(chunks)[:60000]
            nrm = np.abs(X @ A.T).max(1)
            TH = X / nrm[:, None]
            dirs = np.r_[A, -A, rng.normal(size=(30, n))]
            for v in dirs:
                res = linprog(-v, A_ub=np.r_[A, -A], b_ub=np.ones(2 * len(A)),
                              bounds=[(None, None)] * n, method="highs")
                hv = -res.fun
                v = v / hv                     # h_K(v) = 1
                proj_th = TH @ v
                proj_x = X @ v
                for mu in (0.0, 0.2, 0.5, 0.8, 0.95):
                    cap = (proj_th > mu).mean()
                    s = np.linspace(0.01, 0.99, 99)
                    bnd = ((1 - s * mu) / (2 * (1 - s ** n))).min()
                    worst_cap = max(worst_cap, cap - bnd)
                for t in (0.0, 0.3, 0.6, 0.9):
                    worst_brunn = max(worst_brunn, (proj_x > t).mean() - (1 - t) / 2)
    print("  max (cap - min_s0 bound)          = %+.4f (must be <= MC error ~ 0.003)" % worst_cap)
    print("  max (|{<v,w> > t}|/|K| - (1-t)/2)  = %+.4f (must be <= MC error ~ 0.003)" % worst_brunn)


# ---------------------------------------------------------------- 6
def sample_ball(N, n):
    G = rng.normal(size=(N, n))
    G /= np.linalg.norm(G, axis=1, keepdims=True)
    return G * rng.uniform(size=(N, 1)) ** (1 / n)


def sample_cross(N, n):
    E = rng.exponential(size=(N, n + 1))
    eps = rng.choice([-1.0, 1.0], size=(N, n))
    return eps * E[:, :n] / E.sum(1, keepdims=True)


def exact_cube_in_cube(n, lam):
    q = (1 - lam) * (3 + lam) / 4
    return 1 - (2 * lam / (1 + lam)) * (1 - q ** n), (1 - lam) ** n


def highdim():
    print("cube in cube: Monte Carlo vs E9(b) formula 1 - (2l/(1+l))(1-q^n) - e_n, 0<=e_n<=(1-l)^n")
    for n in (1, 2, 3, 5, 10, 50, 200):
        for lam in (0.3, 0.5, 0.75, 0.9, 0.99):
            N = 200000 if n <= 50 else 50000
            C = rng.uniform(-1, 1, (N, n))
            d = 1 - np.abs(C).max(1)
            Y = C + (d / lam)[:, None] * rng.uniform(-1, 1, (N, n))
            out = 1 - (np.abs(Y).max(1) < 1).mean()
            main, err = exact_cube_in_cube(n, lam)
            se = np.sqrt(out * (1 - out) / N)
            ok = (main - err - 3 * se - 1e-9 <= out <= main + 3 * se + 1e-9)
            lo = 0.5 * (1 - lam)
            hi = (1 - lam) * (1 + 2 * lam) if lam >= 0.5 else 1.0
            print("  n=%3d lam=%.2f  MC=%.4f  formula=[%.4f,%.4f]  %s  F3 lower=%.4f  CorF1(a)=%.4f"
                  % (n, lam, out, main - err, main, "ok" if ok else "MISMATCH", lo, hi))

    print("\nother sets, cube norm (exact delta):")
    for n in (2, 5, 20, 100):
        for lam in (0.5, 0.9):
            N = 100000
            # frame: cube minus inner closed cube of half-side a
            a = 0.7
            C = rng.uniform(-1, 1, (4 * N, n))
            r = np.abs(C).max(1)
            C = C[r > a][:N]
            r = np.abs(C).max(1)
            d = np.minimum(1 - r, r - a)
            Y = C + (d / lam)[:, None] * rng.uniform(-1, 1, (len(C), n))
            rY = np.abs(Y).max(1)
            out_frame = 1 - ((rY < 1) & (rY > a)).mean()
            # elongated box: sides 1 x 4 x ... x 4
            sides = np.r_[1.0, 4.0 * np.ones(n - 1)]
            C = rng.uniform(-1, 1, (N, n)) * sides
            d = (sides - np.abs(C)).min(1)
            Y = C + (d / lam)[:, None] * rng.uniform(-1, 1, (N, n))
            out_box = 1 - (np.abs(Y) < sides).all(1).mean()
            # union of two overlapping cubes (non-convex)
            sh = np.zeros(n); sh[0] = 1.0; sh[1 % n] = 1.0 if n > 1 else 0.0
            def inside2(P):
                return (np.abs(P).max(1) < 1) | (np.abs(P - sh).max(1) < 1)
            box_lo = np.minimum(-1, sh - 1); box_hi = np.maximum(1, sh + 1)
            C = rng.uniform(box_lo, box_hi, (4 * N, n))
            C = C[inside2(C)][:N]
            # l_inf distance to the complement of a union of two cubes:
            # complement = intersection of complements; distance = max of the
            # two (exact in l_inf for unions of two boxes? no) -> use the
            # robust formula: delta = sup r with c + r Q inside the union,
            # found by bisection with random probing of the boundary of c+rQ
            def delta_union(Cs):
                lo = np.zeros(len(Cs)); hi = np.full(len(Cs), 2.0)
                for _ in range(30):
                    mid = (lo + hi) / 2
                    ok = np.ones(len(Cs), bool)
                    # c + mid*Q inside union iff every vertex-direction probe
                    # and face probe inside; for two axis boxes it suffices to
                    # test the box c + mid*Q against each cube exactly:
                    in1 = (np.abs(Cs) + mid[:, None] < 1 + 1e-15).all(1)
                    in2 = (np.abs(Cs - sh) + mid[:, None] < 1 + 1e-15).all(1)
                    # c + mid Q covered by the union of two boxes: covered iff
                    # contained in one, or the two pieces tile it; test the
                    # tiling exactly along the axes where the cubes differ
                    lo1 = np.maximum(Cs - mid[:, None], -1); hi1 = np.minimum(Cs + mid[:, None], 1)
                    lo2 = np.maximum(Cs - mid[:, None], sh - 1); hi2 = np.minimum(Cs + mid[:, None], sh + 1)
                    vol = np.prod(np.clip(hi1 - lo1, 0, None), 1) + np.prod(np.clip(hi2 - lo2, 0, None), 1) \
                        - np.prod(np.clip(np.minimum(hi1, hi2) - np.maximum(lo1, lo2), 0, None), 1)
                    ok = in1 | in2 | (vol >= (2 * mid) ** n * (1 - 1e-12))
                    lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
                return lo
            d = delta_union(C)
            Y = C + (d / lam)[:, None] * rng.uniform(-1, 1, (len(C), n))
            out_union = 1 - inside2(Y).mean()
            hi = (1 - lam) * (1 + 2 * lam) if lam >= 0.5 else 1.0
            print("  n=%3d lam=%.2f  frame=%.4f  box(1x4..)=%.4f  union2cubes=%.4f   CorF1(a)=%.4f  "
                  "[/(1-lam): %.3f %.3f %.3f]" % (n, lam, out_frame, out_box, out_union, hi,
                                                 out_frame / (1 - lam), out_box / (1 - lam),
                                                 out_union / (1 - lam)))

    print("\nball and cross-polytope norms: MC Out vs Theorem F1 with exact cap, optimised mu,"
          " and Cor F1(b)/(c)")
    for n in (2, 5, 10, 20, 50):
        for lam in (0.5, 0.9):
            N = 100000
            # ball norm, U = Euclidean ball
            C = sample_ball(N, n)
            d = 1 - np.linalg.norm(C, axis=1)
            Y = C + (d / lam)[:, None] * sample_ball(N, n)
            out_bb = (np.linalg.norm(Y, axis=1) >= 1).mean()
            # ball norm, U = cube: Euclidean distance to complement of cube
            C = rng.uniform(-1, 1, (N, n))
            d = (1 - np.abs(C)).min(1)
            Y = C + (d / lam)[:, None] * sample_ball(N, n)
            out_bc = 1 - (np.abs(Y) < 1).all(1).mean()
            mus = np.linspace(0, lam * 0.999, 400)
            caps = np.array([0.5 if n == 1 else 0.5 * betainc((n - 1) / 2, 0.5, 1 - m ** 2) for m in mus])
            f1 = ((1 - lam ** n) * (1 - mus) / (lam - mus) * caps).min()
            corb = ((2 - lam) / lam) * (1 - lam ** 2 / 4) ** (n / 2)
            # cross-polytope norm, U = cross-polytope and U = cube
            C = sample_cross(N, n)
            d = 1 - np.abs(C).sum(1)
            Y = C + (d / lam)[:, None] * sample_cross(N, n)
            out_xx = (np.abs(Y).sum(1) >= 1).mean()
            C = rng.uniform(-1, 1, (N, n))
            d = (1 - np.abs(C)).min(1)
            Y = C + (d / lam)[:, None] * sample_cross(N, n)
            out_xc = 1 - (np.abs(Y) < 1).all(1).mean()
            corc = ((2 - lam) / lam) * (np.exp(-n * lam ** 2 / 128) + (np.sqrt(np.e) / 2) ** n)
            print("  n=%3d lam=%.2f  ball: U=ball %.4f U=cube %.4f | F1(exact cap, best mu) %.4f  CorF1(b) %.4f"
                  " | cross: U=cross %.4f U=cube %.4f  CorF1(c) %.3g"
                  % (n, lam, out_bb, out_bc, f1, corb, out_xx, out_xc, corc))
            assert max(out_bb, out_bc) <= f1 + 0.01


# ---------------------------------------------------------------- 7
def algebra():
    print("Theorem F2 step (d): minimal X solving gamma/(p-1) = A sqrt(X(X-1)) + omega X")
    worst = np.inf
    for _ in range(20000):
        A = rng.uniform(1, 10)
        om = rng.uniform(0, 3)
        lhs = rng.uniform(1e-4, 5)
        eps = lhs - om
        if eps <= 0:
            continue
        F = lambda X: A * np.sqrt(X * (X - 1)) + om * X - lhs
        if F(1.0) >= 0:
            Xmin = 1.0
        else:
            hi = 2.0
            while F(hi) < 0:
                hi *= 2
            Xmin = brentq(F, 1.0, hi, xtol=1e-15)
        claim = min(1.0, eps ** 2 / (4 * A ** 2 + 2 * om * eps))
        worst = min(worst, (Xmin - 1) / claim)
    print("  min over 2e4 random (A,omega,eps) of (X_min - 1)/claimed gain = %.4f (must be >= 1)" % worst)

    print("Theorem F4(a): omega_B(n0) <= eps_B on a grid of (lam, p)")
    bad = 0
    for lam in np.linspace(0.01, 0.999, 120):
        for p in np.exp(np.linspace(np.log(1.001), np.log(1e4), 120)):
            epsB = lam / (2 * (1 + lam) * (p - 1))
            n0 = (8 / lam ** 2) * max(0.0, np.log(4 * (1 + lam) * (p - 1) / lam ** 2))
            for n in (max(1, int(np.ceil(n0))), int(np.ceil(n0)) + 7):
                if n < 1:
                    continue
                omB = ((2 - lam) / lam) * (1 - lam ** 2 / 4) ** (n / 2)
                if omB > epsB * (1 + 1e-12):
                    bad += 1
    print("  violations: %d (must be 0)" % bad)

    print("Corollary F2': p_F values and the threshold lambda_p")
    om = lambda l: (1 - l) * (1 + 2 * l) if l >= 0.5 else 1.0
    pF = lambda l: 1 + l / ((1 + l) * om(l))
    for l in (0.5, 0.7, (np.sqrt(17) - 1) / 4, 0.8, 0.9, 0.95, 0.99, 0.999):
        print("  lam=%.4f  p_F=%.4f  1+lam=%.4f  6(1-lam)(p_F-1)=%.4f" % (l, pF(l), 1 + l, 6 * (1 - l) * (pF(l) - 1)))
    for p in (2, 5, 10, 100, 1000):
        Fp = lambda l: (1 - l) * (1 + l) * (1 + 2 * l) * (p - 1) - l
        grid = np.linspace(0.5, 1, 200001)
        nonneg = grid[Fp(grid) >= 0]
        lp = nonneg.max() if len(nonneg) else 0.5
        print("  p=%5d  lambda_p=%.6f  6(p-1)(1-lambda_p)=%.4f  F_p(lambda_p)=%.2e"
              % (p, lp, 6 * (p - 1) * (1 - lp), Fp(lp)))


if __name__ == "__main__":
    hdr("1. high-precision rerun of the tightest 2D case")
    rerun_tight()
    hdr("2. Lemma F1b")
    f1b_search()
    hdr("3. Lemma F1e")
    ball_caps()
    hdr("4. Lemma F1f")
    cross_caps()
    hdr("5. Lemma F1d")
    poly_caps()
    hdr("6. outside mass in high dimension")
    highdim()
    hdr("7. algebra")
    algebra()
