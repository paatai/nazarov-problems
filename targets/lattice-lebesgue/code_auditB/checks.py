"""Hostile audit B of constructor_B.md: independent numerical checks (evidence only; single-threaded numpy).

Sections:
  const   constants of Theorem C (right angle), Corollary C2, Lemma W, Corollaries B1-B4, Proposition E
  geomO   Example O: distance of the cusps from the square's corners; W_O cap B(corner, 0.13) = square cap B
  colsC   Theorem C, steps (a)-(c): random admissible cones, real apex p, window, column counts and weights
  lemQ    Lemma Q: Re g_L = 1/2 and |Im g_L| >= 0.1321 L on S_L
  lemW    Lemma W (a)-(e)
  overA   Theorem A: each ||s|| lies in at most two enlarged shells S'_a
  loc     Lemma 1 and Theorem C chain on Example O at the corner (Fejer window, Hanson sum with C_0 := 1)
  ba      (BA) for alpha = (theta, theta^2), theta = 2^(1/3): min |q|^2 ||q.alpha|| over |q|_inf <= Q
Usage: python3 checks.py [section ...]
"""
import sys
import numpy as np

PHI = (1 + 5 ** 0.5) / 2


def betahat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def wiener2(coef, factor=4):
    n = max(coef.shape)
    M = factor * n
    a = np.zeros((M, M), dtype=np.complex128)
    a[:coef.shape[0], :coef.shape[1]] = coef
    return float(np.mean(np.abs(np.fft.fft2(a))))


def wiener1(c, factor=8):
    M = factor * max(len(c), 1)
    a = np.zeros(M, dtype=np.complex128)
    a[:len(c)] = c
    return float(np.mean(np.abs(np.fft.fft(a))))


def sec_const():
    U = np.array([[1.0, 1.0], [0.0, 1.0]])
    kap = np.linalg.norm(np.linalg.inv(U), 2)
    nU = np.linalg.norm(U, 2)
    gam = 2 ** -0.5
    gp = gam * 2 ** 0.5 / nU
    print(f"const: right angle kappa={kap:.5f} ||U||={nU:.5f} gamma'={gp:.5f}  l_C*gamma'/(12 kappa)={gp / (12 * kap):.5f}"
          f"  ln^2(q+e+l)={np.log(2 + np.e) ** 2:.4f}  r0=17 kappa/gamma'={17 * kap / gp:.2f}")
    # gamma'-cone check on UC: y1 >= gamma'|y| for y = U x, x in quadrant
    th = np.linspace(0, np.pi / 2, 10001)
    X = np.stack([np.cos(th), np.sin(th)])
    Y = U @ X
    print(f"const: min over quadrant of y1/|y| = {np.min(Y[0] / np.linalg.norm(Y, axis=0)):.5f} (>= gamma'={gp:.5f})")
    print(f"const: C2: 0.13*{gp / (12 * kap):.5f} = {0.13 * gp / (12 * kap):.5f}; N0 = {17 * kap / (gp * 0.13):.2f}")
    # Theorem C: I >= gamma' r'/6 check over a grid of (gamma', r')
    worst = np.inf
    for g in np.linspace(0.02, 1.0, 50):
        for rr in np.linspace(17 / g, 17 / g + 2000, 4001):
            M = np.floor(rr / 2 ** 0.5)
            I = np.floor(g * (M - 1) / 2) - 1
            worst = min(worst, I - g * rr / 6)
    print(f"const: Thm C: min over grid of I - gamma' r'/6 = {worst:.4f} (must be >= 0)")
    # Theorem C': supp w in B(p, 3 rho + 4), B(p,rho) in inner box
    bad = 0
    for rho in np.linspace(1, 500, 100001):
        M = np.ceil(2 * rho) + 2
        if not (2 ** 0.5 * (M - 0.5) <= 3 * rho + 4 and rho + 0.5 <= M / 2):
            bad += 1
    print(f"const: Thm C': violations of supp/inner-box inclusions over rho in [1,500]: {bad}")
    A = (8 / np.pi) ** 4
    print(f"const: A=(8/pi)^4={A:.4f}; 2A/3={2 * A / 3:.4f}; 64/pi^2={64 / np.pi ** 2:.4f}")
    # B1
    for T in (600 / 2 ** 0.5,):
        c = (16 / 3) * (2 * A / 3) * (1 + 3 / T)
        print(f"const: B1 factor (16/3)(2A/3)(1+3/T) at r=600: {c:.3f} (claimed <= 151); 302*(6.2e-3)^3={302 * 6.2e-3 ** 3:.3e}")
    print(f"const: tau0=0.1321^2={0.1321 ** 2:.5f}; tau0^2/4={0.0174 ** 2 / 4:.3e}; tau0/8={0.0174 / 8:.5f}")
    print(f"const: B2 lines 16/(3*1.5e5)={16 / (3 * 1.5e5):.3e}; far 302*(4.9e-3)^3={302 * 4.9e-3 ** 3:.3e};"
          f" 4.9e-3/sqrt2={4.9e-3 / 2 ** 0.5:.4e}")
    print(f"const: B3 16/(3*2.2e5)={16 / (3 * 2.2e5):.3e}; 28/1.2e6={28 / 1.2e6:.3e}; far 302*(3e-3*sqrt2)^3="
          f"{302 * (3e-3 * 2 ** 0.5) ** 3:.3e}")
    print(f"const: B4 7.2^2={7.2 ** 2:.3f}; 51.9*7e-7={51.9 * 7e-7:.3e}; far 302*(3.4e-3*sqrt2)^3={302 * (3.4e-3 * 2 ** 0.5) ** 3:.3e}")
    print(f"const: D item 2: far part at L<=3e-3 N: {302 * (3e-3 * 2 ** 0.5) ** 3:.3e}; 3.6e-5 + that = {3.6e-5 + 302 * (3e-3 * 2 ** 0.5) ** 3:.3e}")
    # Proposition E
    T3 = 96 * 2 ** 0.5
    print(f"const: E: 12 sqrt2 / (96 sqrt2) = {12 / 96}; (96 sqrt2)^(1/3) = {T3 ** (1 / 3):.4f}; 4*that = {4 * T3 ** (1 / 3):.3f};"
          f" N>=50 => (N-1)/N >= {4 * T3 ** (1 / 3) / 21:.4f}? {49 / 50 >= 4 * T3 ** (1 / 3) / 21}; 21*64={21 * 64}")
    x0 = 9 * np.pi / 64
    print(f"const: Lemma Q: x0 cot x0 = {x0 / np.tan(x0):.5f}, 8/(9 pi) = {8 / (9 * np.pi):.5f}, product/2 = {x0 / np.tan(x0) * 8 / (9 * np.pi) / 2:.5f}")


def g_profile(s):
    """constructor A's g: piecewise-linear interpolation of exp(-1/s) at s = 1/j."""
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    pos = s > 0
    j = np.floor(1.0 / s[pos])                      # s in [1/(j+1), 1/j]
    lo, hi = 1.0 / (j + 1), 1.0 / j
    glo, ghi = np.exp(-(j + 1)), np.exp(-j)
    out[pos] = glo + (ghi - glo) * (s[pos] - lo) / (hi - lo)
    out[s >= 1] = np.exp(-1.0)
    return out


def in_WO(x, y):
    """membership in W_O = [0,1]^2 union the four cusps (rotations about (1/2,1/2))."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    sq = (x >= 0) & (x <= 1) & (y >= 0) & (y <= 1)
    res = sq.copy()
    u, v = x - 0.5, y - 0.5
    for (cu, cv) in ((u, v), (-v, u), (-u, -v), (v, -u)):      # rotate so the cusp is T_1
        X, Y = cu + 0.5, cv + 0.5
        s = 2 - X
        res |= (s > 0) & (s <= 1) & (np.abs(Y - 0.5) <= g_profile(np.clip(s, 1e-300, None)))
    return res


def sec_geomO():
    # cusp T_1 boundary points; distance to corners
    s = np.concatenate([np.linspace(1e-6, 1, 200001), 1.0 / np.arange(1, 2000)])
    g = g_profile(s)
    pts = np.concatenate([np.stack([2 - s, 0.5 + g], 1), np.stack([2 - s, 0.5 - g], 1)])
    corners = np.array([[0, 0], [1, 0], [0, 1], [1, 1]], float)
    d = np.min(np.linalg.norm(pts[:, None, :] - corners[None], axis=2))
    print(f"geomO: min distance from the boundary of T_1 to a corner = {d:.5f} (1/2 - 1/e = {0.5 - np.exp(-1):.5f}); max g = {g.max():.5f}")
    rng = np.random.default_rng(0)
    for c in corners:
        P = c + 0.13 * np.sqrt(rng.random(400000))[:, None] * np.stack([np.cos(t := 2 * np.pi * rng.random(400000)), np.sin(t)], 1)
        a = in_WO(P[:, 0], P[:, 1])
        b = (P[:, 0] >= 0) & (P[:, 0] <= 1) & (P[:, 1] >= 0) & (P[:, 1] <= 1)
        print(f"geomO: corner {c}: #mismatch(W_O vs square) in B(corner,0.13), 4e5 samples: {int(np.sum(a != b))}")


def sec_colsC(trials=300):
    """Theorem C steps (a)-(c) for random admissible cones and real apex p (convex type, R = Z^2 cap (p+C) cap B)."""
    rng = np.random.default_rng(1)
    worst_count, worst_w, nviol = np.inf, np.inf, 0
    for _ in range(trials):
        # random primitive pi and a cone C = union of q sectors inside {pi.x >= gamma|pi||x|}
        while True:
            pi = rng.integers(-3, 4, 2)
            if np.gcd(abs(pi[0]), abs(pi[1])) == 1:
                break
        ang0 = np.arctan2(pi[1], pi[0])
        half = rng.uniform(0.2, 1.4)                       # cone within angle 'half' of pi
        q = rng.integers(1, 4)
        secs = []
        for _ in range(q):
            a1, a2 = np.sort(rng.uniform(-half, half, 2))
            if a2 - a1 < 0.05:
                a2 = a1 + 0.05
            secs.append((ang0 + a1, ang0 + min(a2, half)))
        gam = np.cos(half)
        # U with first row pi
        g, x, y = egcd(int(pi[0]), int(pi[1]))
        U = np.array([[pi[0], pi[1]], [-y, x]], float)    # det = pi0*x + pi1*y = 1
        assert abs(np.linalg.det(U) - 1) < 1e-9
        kap = np.linalg.norm(np.linalg.inv(U), 2)
        gp = gam * np.linalg.norm(pi) / np.linalg.norm(U, 2)
        # l_C: length of UC cap {x1 = 1}
        r = 17 * kap / gp * rng.uniform(1, 3)
        p = rng.uniform(-50, 50, 2)
        pp = U @ p
        rp = r / kap
        v = np.round(pp)
        M = int(np.floor(rp / 2 ** 0.5))
        I = int(np.floor(gp * (M - 1) / 2)) - 1

        def in_cone_open(y):          # y in U-coordinates relative to p'
            x = np.linalg.solve(U, y)
            th = np.arctan2(x[1], x[0])
            nr = np.hypot(*x)
            if nr == 0:
                return False
            return any(_inside(th, s0, s1, strict=True) for (s0, s1) in secs)

        lC = 0.0
        ys = np.linspace(-1 / gp, 1 / gp, 20001)
        dy = ys[1] - ys[0]
        lC = dy * sum(in_cone_open(np.array([1.0, t])) for t in ys)
        m0 = int(np.ceil(pp[0]))
        for i in range(0, I + 1):
            m = m0 + i
            h = m - pp[0]
            ks = np.arange(int(np.floor(pp[1] - h / gp)) - 1, int(np.ceil(pp[1] + h / gp)) + 2)
            cnt = 0
            for k2 in ks:
                y = np.array([m, k2]) - pp
                if in_cone_open(y):
                    cnt += 1
                    w = max(0, 1 - abs(m - v[0]) / M) * max(0, 1 - abs(k2 - v[1]) / M)
                    worst_w = min(worst_w, w)
                    if np.hypot(*(np.array([m, k2]) - pp)) >= rp:
                        nviol += 1
            worst_count = min(worst_count, cnt - (lC * h - q) + 0.02 * max(1, h))   # tolerance for the l_C quadrature
    print(f"colsC: {trials} random cones: min weight on columns i<=I = {worst_w:.4f} (>= 1/4); points outside B(p',r') = {nviol};"
          f" min(#Lambda_m - (l_C h - q)) (with quadrature slack) = {worst_count:.3f} (>= 0)")


def _inside(th, s0, s1, strict):
    d0 = (th - s0) % (2 * np.pi)
    w = (s1 - s0) % (2 * np.pi)
    return (0 < d0 < w) if strict else (d0 <= w)


def egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def sec_lemQ():
    for L in (8, 8.5, 16, 33.3, 64, 256):
        J = int(4000 * L)
        j = np.arange(J)
        w = betahat(j / L)
        s = np.linspace(1 / (2 * L), 1 / L, 801, endpoint=False)
        G = np.exp(2j * np.pi * np.outer(s, j)) @ w
        # tail beyond J: |sum_{j>=J} w_j| <= sum 6.485 L^2/j^2 ~ 6.485 L^2 / J
        tail = 6.485 * L ** 2 / J
        print(f"lemQ: L={L}: max|Re g - 1/2| = {np.max(np.abs(G.real - 0.5)):.2e} (tail bound {tail:.1e}); "
              f"min Im g / L = {np.min(G.imag) / L:.4f} (claim >= 0.1321); int_S_L |g| = {2 * np.mean(np.abs(G)) / (2 * L) * 1:.4f}")


def sec_lemW():
    A = (8 / np.pi) ** 4
    for L in (8, 16, 64, 256, 1024):
        J = int(20000 * L)
        j = np.arange(-J, J + 1)
        b2 = betahat(j / L) ** 2
        m = np.minimum(1, A * (j / L) ** -4.0, where=j != 0, out=np.ones(len(j)))
        assert np.all(b2 <= m + 1e-15)
        a = b2.sum() / L
        c = m.sum() / L
        d = (m * np.abs(j)).sum() / L ** 2
        e = (m * j.astype(float) ** 2).sum() / L ** 3
        tb = []
        for T in (1, 5, 50, 500):
            tail = b2[np.abs(j) >= T].sum()
            tb.append(tail / (28.04 * (1 + 3 / T) * L ** 4 * T ** -3.0))
        print(f"lemW: L={L}: (a) sum bhat^2/L={a:.5f} (16/3={16 / 3:.5f}); (b) tail/bound at T=1,5,50,500: "
              f"{[round(x, 4) for x in tb]}; (c) {c:.3f}<=7.2; (d) {d:.3f}<=14; (e) {e:.3f}<=47 (e truncated)")


def sec_overA():
    x = np.linspace(1e-9, 0.5, 2000001)
    cnt = np.zeros_like(x)
    for a in range(1, 40):
        cnt += (x >= 3 / 8 * 2.0 ** -a) & (x < 9 / 8 * 2.0 ** -a)
    print(f"overA: max number of enlarged shells S'_a containing a point = {int(cnt.max())} (claim <= 2)")


def lattice_WO(N, b=(0.0, 0.0)):
    lo = int(np.floor(-1.0 * N + min(b))) - 2
    hi = int(np.ceil(2.0 * N + max(b))) + 2
    k1, k2 = np.meshgrid(np.arange(lo, hi + 1), np.arange(lo, hi + 1), indexing="ij")
    mask = in_WO((k1 - b[0]) / N, (k2 - b[1]) / N)
    return mask, lo


def sec_loc():
    """Lemma 1 numerically and the Theorem C chain for Example O at the corner p = b (convex type)."""
    print("loc: N | b | ||R|| | ||w 1_R|| (Fejer window at corner, U-coords) | Hanson sum S=sum_i ||col_i||/(i+1) (C_0:=1)"
          " | S/ln^2(N) | claimed bound/C_0^2 = [ln^2(0.0041N)-2.41]/16")
    U = np.array([[1, 1], [0, 1]])
    for N in (200, 400, 800):
        for b in ((0.0, 0.0), (0.37, 0.81)):
            mask, lo = lattice_WO(N, b)
            idx = np.argwhere(mask)
            K = idx + lo                                    # lattice points of N W_O + b
            normR = wiener_points(K)
            Y = K @ U.T                                     # U-coordinates
            pp = U @ np.array(b)
            rp = 0.13 * N / np.linalg.norm(np.linalg.inv(U), 2)
            M = int(np.floor(rp / 2 ** 0.5))
            v = np.round(pp)
            w = np.clip(1 - np.abs(Y[:, 0] - v[0]) / M, 0, None) * np.clip(1 - np.abs(Y[:, 1] - v[1]) / M, 0, None)
            sel = w > 0
            Ys, ws = Y[sel], w[sel]
            # Lambda in p'+C' (convex type) -- check that every supported point is in the cone (clean corner)
            rel = Ys - pp
            incone = (rel[:, 1] >= -1e-9) & (rel[:, 1] <= rel[:, 0] + 1e-9)
            normw = wiener_coef(Ys, ws)
            m0 = int(np.ceil(pp[0]))
            S = 0.0
            cols = {}
            for (y, ww) in zip(Ys, ws):
                cols.setdefault(int(y[0]), []).append((int(y[1]), ww))
            ms = sorted(cols)
            for rank, m in enumerate(ms, start=1):
                ys = sorted(cols[m])
                c = np.zeros(ys[-1][0] - ys[0][0] + 1)
                for (yy, ww) in ys:
                    c[yy - ys[0][0]] = ww
                S += wiener1(c) / rank
            bound = (max(np.log(0.0041 * N), 0) ** 2 - 2.41) / 16
            print(f"loc: {N} | {b} | {normR:.3f} | {normw:.3f} (all supported points in cone: {bool(incone.all())}; first col {ms[0]} = m0 {m0}) "
                  f"| {S:.3f} | {S / np.log(N) ** 2:.4f} | {bound:.4f}")


def wiener_points(K, factor=2):
    K = K - K.min(axis=0)
    n = int(K.max()) + 1
    a = np.zeros((n, n))
    a[K[:, 0], K[:, 1]] = 1.0
    return wiener2(a, factor)


def wiener_coef(K, c, factor=4):
    K = K - K.min(axis=0)
    n = int(K.max()) + 1
    a = np.zeros((n, n))
    a[K[:, 0], K[:, 1]] = c
    return wiener2(a, factor)


def sec_ba(Q=400):
    th = 2 ** (1 / 3)
    al = np.array([th, th * th])
    q1, q2 = np.meshgrid(np.arange(-Q, Q + 1), np.arange(-Q, Q + 1), indexing="ij")
    q1 = q1.ravel(); q2 = q2.ravel()
    nz = (q1 != 0) | (q2 != 0)
    q1, q2 = q1[nz], q2[nz]
    import mpmath as mp
    x = q1 * al[0] + q2 * al[1]
    dist = np.abs(x - np.round(x))
    val = dist * (q1.astype(float) ** 2 + q2.astype(float) ** 2)
    i = np.argsort(val)[:5]
    mp.mp.dps = 50
    tho = mp.cbrt(2)
    exact = []
    for t in i:
        xx = q1[t] * tho + q2[t] * tho ** 2
        exact.append(float(abs(xx - mp.nint(xx)) * (q1[t] ** 2 + q2[t] ** 2)))
    print(f"ba: theta=2^(1/3): smallest |q|^2 ||q.alpha|| over 0<|q|_inf<={Q}: {[round(e, 5) for e in exact]} at q="
          f"{[(int(q1[t]), int(q2[t])) for t in i]}")


if __name__ == "__main__":
    secs = sys.argv[1:] or ["const", "geomO", "colsC", "lemQ", "lemW", "overA", "ba", "loc"]
    for s in secs:
        globals()["sec_" + s]()
