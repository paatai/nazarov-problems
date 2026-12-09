"""Paper audit 1, version 3: recomputation of the explicit constants of Section 11 and brute-force sanity checks
of the combinatorial lemmas there (Lemma 11.4, Remark 11.8(b), Lemma 11.13, Step 2 of Theorem 11.17).
Evidence for the audit only.  Usage: python3 v3_checks.py > v3_checks.txt   (about half a minute)
"""
import math
import random
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

OK = True


def check(name, cond, detail=""):
    global OK
    OK = OK and bool(cond)
    print(f"[{'ok' if cond else 'FAIL'}] {name}" + (f"   ({detail})" if detail else ""))


def betahat(x):
    x = np.asarray(x, dtype=float)
    y = np.pi * x / 8
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


print("== Lemma 9.5 inputs used in Section 11 (numerical, partial sums to |j| <= 4e6)")
j = np.arange(1, 4_000_001, dtype=float)
for L in (8, 16, 64):
    b2 = betahat(j / L) ** 2
    s_a = 1 + 2 * b2.sum()
    s_e = 2 * (j ** 2 * b2).sum()
    check(f"L={L}: sum betahat^2 = 16L/3", abs(s_a - 16 * L / 3) < 1e-6 * L, f"{s_a:.6f} vs {16*L/3:.6f}")
    check(f"L={L}: sum j^2 betahat^2 <= 47 L^3", s_e <= 47 * L ** 3, f"ratio {s_e / L**3:.3f}")
    T = 2 ** 11
    tail = 2 * b2[j >= T].sum()
    check(f"L={L}, T=2^11: tail <= 28.04(1+3/T) L^4 T^-3", tail <= 28.04 * (1 + 3 / T) * L ** 4 / T ** 3,
          f"ratio {tail / (L**4 / T**3):.3f}")

print("\n== Corollary 11.7")
check("1 + 64 sqrt2 < 92 (disc radius (N-1)/sqrt2 >= 64 for N >= 92)", 1 + 64 * math.sqrt(2) < 92, f"{1+64*math.sqrt(2):.3f}")

print("\n== Theorem 11.9 / Corollary 11.10 (random halos)")
check("betahat(x) <= 6.485 x^-2  (64/pi^2)", 64 / math.pi ** 2 <= 6.485, f"{64/math.pi**2:.5f}")
check("2*6.485*8 = 103.76 <= 104", 2 * 6.485 * 8 <= 104, f"{2*6.485*8:.3f}")
check("sqrt(2*16*47/3) <= 22.4", math.sqrt(2 * 16 * 47 / 3) <= 22.4, f"{math.sqrt(2*16*47/3):.4f}")
check("(16/3)^2 <= 28.45", (16 / 3) ** 2 <= 28.45, f"{(16/3)**2:.4f}")
check("2*14.23/28.45 >= 1 (Hoeffding exponent)", 2 * 14.23 / 28.45 >= 1, f"{2*14.23/28.45:.5f}")
worst = 0.0
for e in range(12, 61):
    N = 2 ** e
    M = math.ceil(6 * math.pi * N)
    calN = 2 * math.log2(N) ** 2 * (5 * N + 1) ** 2 * M ** 2
    worst = max(worst, 4 * calN / N ** 6)
check("4*calN <= N^6 for N = 2^12..2^60 (ratio decreasing in N)", worst <= 1, f"max ratio {worst:.4f}")
for e in (12, 13, 14):
    for N in (2 ** e + 1, 3 * 2 ** (e - 1)):
        M = math.ceil(6 * math.pi * N)
        calN = 2 * math.log2(N) ** 2 * (5 * N + 1) ** 2 * M ** 2
        check(f"4*calN <= N^6 at N={N}", 4 * calN <= N ** 6, f"{4*calN/N**6:.4f}")
bad = 0
for N in range(1, 3000):
    n0 = N // 2
    lo, hi = -N + 1 - n0, 2 * N - 1 - n0
    if max(abs(lo), abs(hi)) >= 1.5 * N:
        bad += 1
check("shifted frequencies |k_i - n0| < 3N/2 for k in (-N,2N)^2, N < 3000", bad == 0)
check("3*pi*N/ceil(6*pi*N) <= 1/2", all(3 * math.pi * N / math.ceil(6 * math.pi * N) <= 0.5 for N in range(1, 5000)))
check("6*14.23 = 85.38", abs(6 * 14.23 - 85.38) < 1e-9)
check("2 sqrt2 sqrt(85.38) <= 26.2", 2 * math.sqrt(2) * math.sqrt(85.38) <= 26.2, f"{2*math.sqrt(2)*math.sqrt(85.38):.4f}")
check("4 sqrt(pi) < 7.1", 4 * math.sqrt(math.pi) < 7.1, f"{4*math.sqrt(math.pi):.4f}")
check("4 e^-4 < 0.08", 4 * math.exp(-4) < 0.08, f"{4*math.exp(-4):.4f}")
check("1 - 1/2 - 0.08 > 0.4", 1 - 0.5 - 0.08 > 0.4)
check("1/(2 sqrt2) > 1/4", 1 / (2 * math.sqrt(2)) > 0.25)
check("(52.4)^2 <= 2746", 52.4 ** 2 <= 2746, f"{52.4**2:.2f}")
rng = np.random.default_rng(1)
p = rng.uniform(0, 1, 400)
xi = (rng.uniform(size=(20000, 400)) < p) - p
F = (xi * np.exp(2j * np.pi * np.arange(400) * 0.37)[None, :]).sum(axis=1)
s2 = (p * (1 - p)).sum()
m4 = (np.abs(F) ** 4).mean()
check("Monte Carlo: E|F_xi(t)|^4 <= 3 sigma^4 + sigma^2 (one t, 400 Bernoulli)", m4 <= (3 * s2 ** 2 + s2) * 1.05,
      f"{m4:.1f} vs {3*s2**2+s2:.1f}")

print("\n== Theorem 11.15 (unions of m convex sets): log-space checks at N = N0 and N = N0^2")
check("4.08*(2 sqrt2)^(1/2) < 6.87", 4.08 * (2 * math.sqrt(2)) ** 0.5 < 6.87, f"{4.08*(2*math.sqrt(2))**0.5:.4f}")
check("64*6.87 <= 440 <= 500", 64 * 6.87 <= 440 <= 500, f"{64*6.87:.2f}")
check("192*9 = 1728", 192 * 9 == 1728)
for m in (1, 2, 3, 5, 8):
    beta = 3.0 ** (-(m + 1))
    for C in (1.0, 2.0, 100.0):
        lnB = math.log(500 * m * math.sqrt(C))
        for lnN in (4 * 3 ** (m + 1) * lnB, 8 * 3 ** (m + 1) * lnB):
            allok = True
            for ks in range(1, m + 2):
                ln_rho_k = (1 - 3 ** (ks - 1) * beta) * lnN
                ln_rho_p = (1 - 3 ** ks * beta) * lnN
                lnD = math.log(2 * math.sqrt(2) * C) + lnN
                lnX = math.log(4) + 0.5 * (ln_rho_p + lnD)
                X = math.exp(min(lnX, 700))
                q_ok = lnX >= math.log(100)
                ln_q = math.log(m) + math.log(1.02) + lnX
                ln_q2 = math.log(6.87 * m * math.sqrt(C)) + 0.5 * (lnN + ln_rho_p)
                ln_rho_star = ln_rho_k - ln_q2
                allok &= q_ok and ln_q <= ln_q2 + 1e-12 and ln_q2 < lnN
                allok &= ln_rho_star - math.log(64) >= beta / 4 * lnN - 1e-9
                allok &= ln_rho_star >= math.log(64)
            check(f"m={m}, C={C:g}, lnN/lnN0={lnN/(4*3**(m+1)*lnB):.0f}: X>=100, q<N, rho*>=64, ln(rho*/64)>=beta lnN/4 for all k*",
                  allok)

print("\n== Theorem 11.17 / Corollary 11.18 (rectilinear sets)")
for m in (2, 3, 5, 17, 100):
    M, eps = 2 ** 8, 2.0 ** -18 / (m - 1)
    check(f"m={m}: log2(M/eps) = 26 + log2(m-1)", abs(math.log2(M / eps) - (26 + math.log2(m - 1))) < 1e-12)
    worst = 0
    for g in list(range(1, 3000)) + [random.randint(1, 10 ** 12) for _ in range(3000)]:
        cnt = sum(1 for a in range(0, 80) if eps * 2 ** a < g < M * 2 ** a)
        worst = max(worst, cnt)
    check(f"m={m}: a gap spoils at most 27 + log2(m-1) scales", worst <= 27 + math.log2(m - 1), f"max {worst}")
d1 = (32 / 3) * 2 ** -18
c2 = 28.04 * (1 + 3 * 2 ** -11) * 16 / 3
check("28.04(1+3*2^-11)(16/3) <= 149.8", c2 <= 149.8, f"{c2:.4f}")
tot = d1 + 2 * 149.8 * 2 ** -24
check("(32/3)2^-18 + 299.6*2^-24 < 5.86e-5", tot < 5.86e-5, f"{tot:.6e}")
check("sqrt(5.86e-5) < 0.00766", math.sqrt(5.86e-5) < 0.00766, f"{math.sqrt(5.86e-5):.6f}")
check("(0.0174-0.00766)/4 > 0.00243", (0.0174 - 0.00766) / 4 > 0.00243, f"{(0.0174-0.00766)/4:.6f}")
check("0.00243/(4 ln^2 2) > 0.00126", 0.00243 / (4 * math.log(2) ** 2) > 0.00126, f"{0.00243/(4*math.log(2)**2):.6f}")
check("0.00243/ln^2 2 > 0.0050", 0.00243 / math.log(2) ** 2 > 0.0050, f"{0.00243/math.log(2)**2:.6f}")
check("0.0174-0.00766 > 0.0097 (Cor 11.18)", 0.0174 - 0.00766 > 0.0097)
check("1/(4 ln^2 2) > 0.52 (Cor 11.18)", 1 / (4 * math.log(2) ** 2) > 0.52, f"{1/(4*math.log(2)**2):.5f}")
check("Remark 11.8(c): 0.0174 - sqrt(7.2e-5) > 0.0089", 0.0174 - math.sqrt(7.2e-5) > 0.0089, f"{0.0174-math.sqrt(7.2e-5):.6f}")


def corner_check(trials=400, seed=3):
    """Step 2 of Theorem 11.17 with small parameters: the inclusion (2e) for random rectilinear R containing Q_N."""
    rnd = random.Random(seed)
    fails, used = 0, 0
    for _ in range(trials):
        N = rnd.randint(8, 30)
        L1, L2 = rnd.choice([2, 4]), rnd.choice([2, 4])
        Mloc, epsL = 3, 1

        def cuts(L):
            xs, x = [], rnd.randint(-40, -1) + 0.5
            for _ in range(rnd.randint(2, 6)):
                xs.append(x)
                x += rnd.choice([1, 1, 2, Mloc * L + rnd.randint(0, 30)])
            xs.append(max(x, N + 0.5 + rnd.randint(0, 5)))
            return sorted(set(xs))

        X, Y = cuts(L1), cuts(L2)
        if any(epsL * L1 < g < Mloc * L1 for g in np.diff(X)) or any(epsL * L2 < g < Mloc * L2 for g in np.diff(Y)):
            continue
        cellx = [(math.ceil(X[i]), math.floor(X[i + 1])) for i in range(len(X) - 1)]
        celly = [(math.ceil(Y[i]), math.floor(Y[i + 1])) for i in range(len(Y) - 1)]
        chosen = {(i, jj) for i in range(len(cellx)) for jj in range(len(celly)) if rnd.random() < 0.4}
        for i, (lo, hi) in enumerate(cellx):
            for jj, (lo2, hi2) in enumerate(celly):
                if hi >= 0 and lo <= N - 1 and hi2 >= 0 and lo2 <= N - 1:
                    chosen.add((i, jj))

        def inR(k1, k2):
            for i, (lo, hi) in enumerate(cellx):
                if lo <= k1 <= hi:
                    for jj, (lo2, hi2) in enumerate(celly):
                        if lo2 <= k2 <= hi2:
                            return (i, jj) in chosen
            return False

        def clusters(Z, L):
            cl = [[Z[0]]]
            for z in Z[1:]:
                (cl[-1].append(z) if z - cl[-1][-1] <= epsL * L else cl.append([z]))
            return cl

        CX, CY = clusters(X, L1), clusters(Y, L2)
        It = [(-10 ** 9, math.floor(CX[0][0]))] + [(math.ceil(CX[i][-1]), math.floor(CX[i + 1][0])) for i in range(len(CX) - 1)] \
            + [(math.ceil(CX[-1][-1]), 10 ** 9)]
        Jt = [(-10 ** 9, math.floor(CY[0][0]))] + [(math.ceil(CY[i][-1]), math.floor(CY[i + 1][0])) for i in range(len(CY) - 1)] \
            + [(math.ceil(CY[-1][-1]), 10 ** 9)]
        chi = {}
        for i, (a1, b1) in enumerate(It):
            for jj, (a2, b2) in enumerate(Jt):
                x0 = a1 if a1 > -10 ** 8 else b1
                y0 = a2 if a2 > -10 ** 8 else b2
                chi[i, jj] = inR(x0, y0)
        ones = [(jj, i) for (i, jj), val in chi.items() if val]
        if not ones:
            continue
        jstar, istar = min(ones)
        assert 1 <= istar <= len(CX) - 1 and 1 <= jstar <= len(CY) - 1
        used += 1
        v = (It[istar][0], Jt[jstar][0])
        Sig = (math.ceil(CX[istar - 1][0]), math.floor(CX[istar - 1][-1]))
        Sigp = (math.ceil(CY[jstar - 1][0]), math.floor(CY[jstar - 1][-1]))
        for k1 in range(v[0] - Mloc * L1 - 2, v[0] + Mloc * L1 + 3):
            for k2 in range(v[1] - Mloc * L2 - 2, v[1] + Mloc * L2 + 3):
                inS = k1 >= v[0] and k2 >= v[1]
                if inR(k1, k2) != inS:
                    allowed = (Sig[0] <= k1 <= Sig[1]) or (Sigp[0] <= k2 <= Sigp[1]) \
                        or abs(k1 - v[0]) >= Mloc * L1 or abs(k2 - v[1]) >= Mloc * L2
                    if not allowed:
                        fails += 1
    return fails, used


print("\n== Step 2 of Theorem 11.17, inclusion (2e), random rectilinear sets (small M, eps)")
fails, used = corner_check(trials=3000)
check(f"R triangle S inside the four sets of (2e) ({used} random sets with good scales)", fails == 0 and used >= 100)


def dlip_const(R):
    """Smallest Lambda with the inequalities of Definition 11.3 (inf if a column/row is not consecutive)."""
    lam = 0.0
    for axis in (0, 1):
        lines = {}
        for k in R:
            lines.setdefault(k[axis], set()).add(k[1 - axis])
        keys = sorted(lines)
        for s in lines.values():
            if max(s) - min(s) + 1 != len(s):
                return math.inf
        lo, hi = keys[0] - 3, keys[-1] + 3
        for x in range(lo, hi + 1):
            for y in range(x + 1, hi + 1):
                d = len(lines.get(x, set()) ^ lines.get(y, set()))
                lam = max(lam, d / (2 * (y - x)))
    return lam


print("\n== Lemma 11.4(a): diamond; Remark 11.8(b): octagons")
okd = True
for N in range(2, 41):
    c2 = N - 1
    R = {(x, y) for x in range(-N, 2 * N) for y in range(-N, 2 * N) if abs(2 * x - c2) + abs(2 * y - c2) <= 2 * (N - 1)}
    Q = {(x, y) for x in range(N) for y in range(N)}
    okd &= Q <= R and all(-(N - 1) / 2 <= k[i] <= 3 * (N - 1) / 2 for k in R for i in (0, 1)) and dlip_const(R) <= 1
check("diamond: Q_N in R, R in [-(N-1)/2, 3(N-1)/2]^2, 1-doubly Lipschitz, N=2..40", okd)
oko = True
for C in (Fraction(21, 20), Fraction(6, 5), Fraction(13, 10), Fraction(29, 20)):
    lam = 2 * (C - 1)
    for N in (5, 12, 25, 40):
        c = Fraction(N - 1, 2)
        H = (1 + lam) * c
        R = {(x, y) for x in range(-2 * N, 3 * N) for y in range(-2 * N, 3 * N)
             if abs(x - c) + lam * abs(y - c) <= H and lam * abs(x - c) + abs(y - c) <= H}
        Q = {(x, y) for x in range(N) for y in range(N)}
        inbox = all(-C * N <= k[i] <= C * N for k in R for i in (0, 1))
        oko &= Q <= R and inbox and dlip_const(R) <= 1 + 1 / lam + 1e-9
check("octagons of Remark 11.8(b): Q_N in R in [-CN,CN]^2, (1+1/lambda)-doubly Lipschitz", oko)

print("\n== Lemma 11.4(b): random convex polygons without horizontal/vertical edges")
rnd = random.Random(7)
okp, tested = True, 0
while tested < 150:
    pts = np.array([[rnd.uniform(-1, 1), rnd.uniform(-1, 1)] for _ in range(rnd.randint(3, 7))])
    try:
        hull = ConvexHull(pts)
    except Exception:
        continue
    V = pts[hull.vertices]
    E = np.roll(V, -1, axis=0) - V
    if np.any(np.abs(E[:, 0]) < 1e-3) or np.any(np.abs(E[:, 1]) < 1e-3):
        continue
    slopes = E[:, 1] / E[:, 0]
    LamP = max(1.0, np.max(np.abs(slopes)), np.max(1 / np.abs(slopes)))
    if LamP > 30:
        continue
    lam_, b = rnd.uniform(3, 25), np.array([rnd.uniform(-3, 3), rnd.uniform(-3, 3)])
    W = lam_ * V + b
    eq = hull.equations
    lo, hi = int(np.floor(W.min())) - 1, int(np.ceil(W.max())) + 1
    R = set()
    for x in range(lo, hi + 1):
        for y in range(lo, hi + 1):
            z = (np.array([x, y]) - b) / lam_
            if np.all(eq[:, :2] @ z + eq[:, 2] <= 1e-12):
                R.add((x, y))
    if len(R) < 3:
        continue
    tested += 1
    okp &= dlip_const(R) <= LamP + 1 + 1e-9
check(f"Z^2 cap (lambda P + b) is (Lambda_P+1)-doubly Lipschitz ({tested} polygons)", okp)

print("\n== Lemma 11.13 (thin convex sets): random thin polygons, inradius by LP, lines by a search over primitive xi")
rnd = random.Random(11)
okt, tested = True, 0
while tested < 120:
    ang = rnd.uniform(0, math.pi)
    u, up = np.array([math.cos(ang), math.sin(ang)]), np.array([-math.sin(ang), math.cos(ang)])
    Lg, wd = rnd.uniform(20, 300), rnd.uniform(0.3, 6)
    base = np.array([[rnd.uniform(0, Lg), rnd.uniform(0, wd)] for _ in range(rnd.randint(3, 6))])
    base[0], base[1] = [0, rnd.uniform(0, wd)], [Lg, rnd.uniform(0, wd)]
    pts = base[:, :1] * u + base[:, 1:] * up + np.array([rnd.uniform(-5, 5), rnd.uniform(-5, 5)])
    try:
        hull = ConvexHull(pts)
    except Exception:
        continue
    eq = hull.equations
    nrm = np.linalg.norm(eq[:, :2], axis=1)
    res = linprog(c=[0, 0, -1], A_ub=np.column_stack([eq[:, :2], nrm]), b_ub=-eq[:, 2], bounds=[(None, None)] * 2 + [(0, None)])
    rin = res.x[2]
    Vv = pts[hull.vertices]
    D = max(np.linalg.norm(a - c) for a in Vv for c in Vv)
    lo = np.floor(Vv.min(axis=0)).astype(int) - 1
    hi = np.ceil(Vv.max(axis=0)).astype(int) + 1
    gx, gy = np.meshgrid(np.arange(lo[0], hi[0] + 1), np.arange(lo[1], hi[1] + 1), indexing="ij")
    P = np.column_stack([gx.ravel(), gy.ravel()]).astype(float)
    inside = np.all(P @ eq[:, :2].T + eq[:, 2] <= 1e-12, axis=1)
    pts_in = P[inside]
    if len(pts_in) < 2:
        continue
    tested += 1
    rho = rin * 1.0001
    bound = 4 * math.sqrt(rho * D) + 1
    best = math.inf
    for a1 in range(-40, 41):
        for a2 in range(0, 41):
            if (a1, a2) == (0, 0) or math.gcd(a1, a2) != 1 or (a2 == 0 and a1 < 0):
                continue
            best = min(best, len(np.unique(np.rint(pts_in @ np.array([a1, a2])).astype(np.int64))))
    okt &= best <= bound
check(f"Z^2 cap K lies on <= 4(rho' D)^(1/2)+1 parallel lines, rho' slightly above the inradius ({tested} sets)", okt)

print("\nALL CHECKS PASSED" if OK else "\nSOME CHECK FAILED")
