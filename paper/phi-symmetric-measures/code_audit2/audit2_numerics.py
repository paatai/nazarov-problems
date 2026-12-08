"""Independent numerical checks for paper audit 2 (evidence only; nothing here is a proof).

1. Floating-point H_mu(x,t) on lattice patches for the three-coset measures mu_w, with an admissible cut-off that differs
   from the one in the paper's code (phi = 1 on [0,1], 0 on [1.37, oo), different smooth transition), and with two
   non-admissible kernels: a non-monotone member of the class F and a signed oscillating bounded Borel function.
   Also the product nu_1 = mu_w x (Z) in R^3. Controls must be visibly non-zero.
2. Exact integer shell sums for mu_w with unequal integer weights; explicit failure of point symmetry (Lemma 5.4 pairs).
3. Exact shell sums for D_n^+ (n = 3, 5) in doubled coordinates; 2q - 0 not in D_n^+ for odd n; D_4^+ closed under addition.
4. Remark 4.6 by direct quadrature (not the closed form).
5. Identity (6.8): u_lambda(x) computed directly equals the tau-integral of H(x,tau) - H(x,tau/2), for a finite atomic measure.
6. Growth constant of Proposition 5.2: max #(A# cap B(x,R)) / R^2 over random centres and R in [1, 12].
"""
import itertools
import math
from collections import defaultdict

import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261208)

# ---------------------------------------------------------------------------------------------- cut-offs
B0 = 1.37


def _flat(x):
    out = np.zeros_like(x, dtype=float)
    pos = x > 0
    out[pos] = np.exp(-1.0 / x[pos] ** 2)
    return out


def phi_adm(u):
    """Admissible: C^infinity, non-increasing, 1 on [0,1], 0 on [B0, oo)."""
    u = np.asarray(u, dtype=float)
    s = np.clip((B0 - u) / (B0 - 1.0), 0.0, 1.0)
    a, c = _flat(s), _flat(1.0 - s)
    return a / (a + c)


def phi_F(u):
    """In the class F (b = 2.5), neither monotone nor continuous."""
    u = np.asarray(u, dtype=float)
    return np.where(u < 2.5, 1.0 + 0.9 * np.sin(5.0 * u) + 0.5 * (u > 0.8), 0.0)


def phi_signed(u):
    """Signed bounded Borel function with bounded support."""
    u = np.asarray(u, dtype=float)
    return np.where(u < 3.1, np.cos(11.0 * u) - 0.4 * (u > 1.3), 0.0)


CUTS = [("admissible b=1.37", phi_adm, B0), ("non-monotone F, b=2.5", phi_F, 2.5), ("signed, supp [0,3.1]", phi_signed, 3.1)]

# ---------------------------------------------------------------------------------------------- lattices
W1 = np.array([1.0, 0.0])
W2 = np.array([0.5, math.sqrt(3) / 2])
V = (W1 + W2) / 3


def three_coset(radius, w):
    n = int(radius) + 3
    pts, wts = [], []
    for i in range(-2 * n, 2 * n + 1):
        for j in range(-2 * n, 2 * n + 1):
            a = i * W1 + j * W2
            for c in range(3):
                p = a + c * V
                if w[c] > 0 and p @ p <= radius * radius:
                    pts.append(p)
                    wts.append(float(w[c]))
    return np.array(pts), np.array(wts)


def worst_ratio(points, weights, centers, ts, phi):
    worst = 0.0
    for x in centers:
        d = x[None, :] - points
        r = np.sqrt((d * d).sum(axis=1))
        for t in ts:
            k = phi(r / t) * weights
            vec = (d * k[:, None]).sum(axis=0)
            scale = (r * np.abs(k)).sum()
            if scale > 0:
                worst = max(worst, float(np.linalg.norm(vec) / scale))
    return worst


def part1():
    print("== 1. floating-point H_mu(x,t)")
    R = 36.0
    for name, phi, b in CUTS:
        tmax = 0.99 * (R - 5.0) / b  # window B(x, b t) stays inside the patch for |x| < 5
        # log-uniform random scales: a scale with r/t exactly at a jump of a discontinuous kernel makes the
        # floating-point evaluation split a shell across the jump (this happened with geomspace end points)
        ts = np.exp(rng.uniform(math.log(0.25), math.log(tmax), 37))
        print(f"  cut-off: {name}; 37 random t in [0.25, {tmax:.2f}]")
        for w in [(1, 1, 0), (2, 1, 0), (3, 1, 7), (1, 0, 0), (4, 4, 4)]:
            pts, wts = three_coset(R, w)
            centers = pts[(pts * pts).sum(axis=1) < 25.0]
            print(f"    mu_w, w={w}: {len(centers)} centres, worst |H|/sum|x-y||phi|w = "
                  f"{worst_ratio(pts, wts, centers, ts, phi):.1e}")
        pts, wts = three_coset(R, (1, 1, 0))
        keep = np.linalg.norm(pts - V, axis=1) > 1e-9
        centers = pts[keep][(pts[keep] ** 2).sum(axis=1) < 4.0]
        print(f"    control: honeycomb minus the atom at v: worst = "
              f"{worst_ratio(pts[keep], wts[keep], centers, ts, phi):.2e}")
        pts, wts = three_coset(R, (1, 1, 1))
        wts2 = wts.copy()
        idx = np.argmin(np.linalg.norm(pts - 2 * V, axis=1))
        wts2[idx] = 2.0
        centers = pts[(pts * pts).sum(axis=1) < 4.0]
        print(f"    control: A# with the weight at 2v doubled: worst = "
              f"{worst_ratio(pts, wts2, centers, ts, phi):.2e}")
    # product nu_1 = mu_w x counting(Z) in R^3, admissible cut-off
    print("  product nu_1 = mu_(1,1,0) x Z in R^3 (admissible cut-off)")
    p2, w2 = three_coset(14.0, (1, 1, 0))
    pts3, wts3 = [], []
    for z in range(-14, 15):
        pts3.append(np.c_[p2, np.full(len(p2), float(z))])
        wts3.append(w2)
    pts3, wts3 = np.vstack(pts3), np.concatenate(wts3)
    keep = np.linalg.norm(pts3, axis=1) <= 14.0
    pts3, wts3 = pts3[keep], wts3[keep]
    centers = pts3[np.linalg.norm(pts3, axis=1) < 2.5]
    ts = np.geomspace(0.25, (14.0 - 2.5) / B0, 25)
    print(f"    {len(centers)} centres, worst = {worst_ratio(pts3, wts3, centers, ts, phi_adm):.1e}")


# ---------------------------------------------------------------------------------------------- exact shell sums
def part2():
    print("== 2. exact shell sums for mu_w (integer coordinates (m,n), m = n mod 3, x = (m w1 + n w2)/3)")
    M = 60  # |x-y| <= 12 needs |dm|, |dn| <= 41.6; centres have |m|, |n| <= 6
    for w in [(1, 1, 0), (2, 5, 0), (3, 1, 7), (11, 2, 5)]:
        pts = [(m, n) for m in range(-M, M + 1) for n in range(-M, M + 1) if (m - n) % 3 == 0 and w[m % 3] > 0]
        wt = {p: w[p[0] % 3] for p in pts}
        centres = [p for p in pts if abs(p[0]) <= 6 and abs(p[1]) <= 6]
        rmax2 = 9 * 12 ** 2  # 9|x-y|^2 <= 1296, i.e. |x-y| <= 12; safe inside the patch for these centres
        bad = 0
        shells = 0
        for (m0, n0) in centres:
            acc = defaultdict(lambda: [0, 0])
            for (m, n) in pts:
                dm, dn = m0 - m, n0 - n
                q = dm * dm + dm * dn + dn * dn
                if 0 < q <= rmax2:
                    a = acc[q]
                    a[0] += wt[(m, n)] * dm
                    a[1] += wt[(m, n)] * dn
            shells += len(acc)
            bad += sum(1 for a in acc.values() if a != [0, 0])
        print(f"  w={w}: {len(centres)} centres, {shells} shells, non-zero shell sums: {bad}")
    # explicit pairs of Lemma 5.4 (p = 0): x in C_i, y in C_j
    print("  Lemma 5.4 pairs: 2y - x for x = 0 in C_0 and y in C_1, C_2 (coset index = m mod 3)")
    for (y, name) in [((1, 1), "y=v in C_1"), ((2, 2), "y=2v in C_2")]:
        z = (2 * y[0] - 0, 2 * y[1] - 0)
        print(f"    {name}: 2y - 0 lies in C_{z[0] % 3}")


def shell_sums_Dn(n, centres, rmax2):
    """Doubled coordinates: D_n -> 2 D_n (even coords, sum = 0 mod 4), D_n + q -> odd coords with sum = n mod 4."""
    L = int(math.isqrt(rmax2)) + 2
    rngs = range(-L - 2, L + 3)
    pts = []
    for c in itertools.product(rngs, repeat=n):
        if all(x % 2 == 0 for x in c) and sum(c) % 4 == 0:
            pts.append(c)
        elif all(x % 2 == 1 for x in c) and (sum(c) - n) % 4 == 0:
            pts.append(c)
    P = np.array(pts)
    S = set(pts)
    bad, shells = 0, 0
    for x in centres:
        assert tuple(x) in S
        d = np.array(x)[None, :] - P
        q = (d * d).sum(axis=1)
        sel = (q > 0) & (q <= rmax2)
        acc = defaultdict(lambda: np.zeros(n, dtype=np.int64))
        for qq, dd in zip(q[sel], d[sel]):
            acc[int(qq)] += dd
        shells += len(acc)
        bad += sum(1 for a in acc.values() if np.any(a != 0))
    return S, shells, bad


def part3():
    print("== 3. D_n^+ (doubled coordinates)")
    S3, sh, bad = shell_sums_Dn(3, [(0, 0, 0), (1, 1, 1), (2, 2, 0), (3, 1, -1), (1, 1, -3), (3, -1, 1)], 4 * 40)
    print(f"  n=3: 6 centres (both cosets), {sh} shells of radius <= sqrt(40), non-zero sums: {bad}; "
          f"2q-0 = (2,2,2) in D_3^+: {(2, 2, 2) in S3}")
    S5, sh, bad = shell_sums_Dn(5, [(0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (2, 0, 0, 2, 0), (1, -1, 1, 1, 3)], 4 * 6)
    print(f"  n=5: 4 centres, {sh} shells of radius <= sqrt(6), non-zero sums: {bad}; "
          f"2q-0 = (2,2,2,2,2) in D_5^+: {(2, 2, 2, 2, 2) in S5}")
    q4 = (1, 1, 1, 1)
    print(f"  n=4: q+q = (2,2,2,2) in D_4^+ (doubled coords): "
          f"{all(x % 2 == 0 for x in (2, 2, 2, 2)) and sum((2, 2, 2, 2)) % 4 == 0}  (so D_4^+ = D_4 u (D_4+q) is a group)")


# ---------------------------------------------------------------------------------------------- Remark 4.6
def part4():
    print("== 4. Remark 4.6 by direct quadrature (30 digits)")
    mp.mp.dps = 30
    g = mp.pi / mp.log(2)

    def shell(r):
        return r * mp.cos(g * mp.log(r))

    def integral(a, b):
        # substitution r = e^s removes the oscillation blow-up at 0
        f = lambda s: shell(mp.e ** s) * mp.e ** s
        lo = mp.log(a) if a > 0 else -mp.inf
        n = int(abs(g * (mp.log(b) - (mp.log(a) if a > 0 else mp.log(b) - 60))) / mp.pi) + 4
        if a > 0:
            pts = mp.linspace(lo, mp.log(b), n)
        else:
            pts = [-mp.inf] + list(mp.linspace(mp.log(b) - 60, mp.log(b), n))
        return mp.quad(f, pts)

    for t in [mp.mpf("0.37"), mp.mpf(1), mp.mpf("2.9"), mp.mpf("11.3"), mp.mpf("0.0123"), mp.mpf(57)]:
        # H(0,t) = int_0^{2t} r phi_*(r/t) cos(g log r) dr, phi_* = 5/4 on [0,1), 1/4 on [1,2)
        H = mp.mpf(5) / 4 * integral(0, t) + mp.mpf(1) / 4 * integral(t, 2 * t)
        ball = integral(0, t)
        print(f"  t={mp.nstr(t, 4):>7}: H(0,t) = {mp.nstr(H, 3):>10}   int_B(0,t) (0-y) dmu = {mp.nstr(ball, 6)}")


# ---------------------------------------------------------------------------------------------- identity (6.8)
def part5():
    print("== 5. identity (6.8) for a finite atomic measure on R^2, admissible cut-off")
    mp.mp.dps = 20

    def phi1(u):
        return float(phi_adm(np.array([float(u)]))[0])

    def psi(t):
        return phi1(1.0 / t) - phi1(2.0 / t)

    def w(r2):  # w(z) for real z with |z|^2 = r2
        return mp.quad(lambda t: mp.e ** (-mp.pi * r2 * t * t) * psi(float(t)) / t, [0.5, 0.75, 1, 1.37, 2])

    atoms = np.array([[0.3, -0.2], [1.1, 0.4], [-0.7, 0.9], [0.0, -1.3]])
    mass = np.array([1.0, 2.0, 0.5, 1.5])
    x = np.array([0.2, 0.1])
    lam = 1.7
    direct = np.zeros(2)
    for a, m in zip(atoms, mass):
        d = x - a
        direct += m * d * float(w(lam * float(d @ d)))

    def Hx(tau):
        out = np.zeros(2)
        for a, m in zip(atoms, mass):
            d = x - a
            out += m * d * phi1(np.linalg.norm(d) / tau)
        return out

    def integrand(tau, i):
        return mp.e ** (-mp.pi * lam * tau * tau) * (Hx(float(tau))[i] - Hx(float(tau) / 2)[i]) / tau

    breaks = sorted({0.05} | {float(np.linalg.norm(x - a)) * c for a in atoms for c in (0.5, 1 / B0, 1.0, 2 / B0, 2.0)} | {6.0})
    via_tau = [float(mp.quad(lambda s: integrand(s, i), breaks)) for i in range(2)]
    print(f"  u_lambda(x) direct      = {direct}")
    print(f"  via (6.8) tau-integral  = {np.array(via_tau)}")


# ---------------------------------------------------------------------------------------------- growth constant
def part6():
    print("== 6. growth bound of Proposition 5.2: #(A# cap B(x,R)) <= 48 R^2 for R >= 1")
    pts, _ = three_coset(20.0, (1, 1, 1))
    worst = 0.0
    for _ in range(4000):
        x = rng.uniform(-3, 3, size=2)
        R = rng.uniform(1.0, 12.0)
        cnt = int(((pts - x) ** 2).sum(axis=1).__lt__(R * R).sum())
        worst = max(worst, cnt / R ** 2)
    print(f"  max count / R^2 over 4000 random (x, R): {worst:.2f}  (bound used in the paper: 48)")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
