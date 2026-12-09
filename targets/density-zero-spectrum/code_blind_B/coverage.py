"""Evidence only: does Lambda_{<=J} + [-W, W] + cZ cover R, for finite truncations of Riesz skeletons?

Lambda_{<=J} = { sum_{j=1}^J m_j k_j : |m_j| <= A }.  Reduce mod c, sort, and compute the largest circular gap g.
The truncated set covers R/cZ iff g <= 2W; the uncovered fraction of a period is sum(max(gap - 2W, 0)) / c.
Increasing J can only shrink the uncovered set, so a persistent gap is evidence of a true gap and a vanishing
uncovered fraction is evidence of covering (exact covering of R needs all J, which numerics cannot show).
"""
import sys
import numpy as np


def skeleton(ks, A):
    pts = np.zeros(1)
    for k in ks:
        pts = (pts[:, None] + k * np.arange(-A, A + 1)[None, :]).ravel()
    return pts


def gaps_mod(pts, c, W):
    r = np.sort(np.mod(pts, c))
    g = np.diff(np.concatenate([r, [r[0] + c]]))
    unc = np.clip(g - 2 * W, 0, None).sum() / c
    return g.max(), unc


def report(name, ks, A, W, cs, Js):
    print(f"== {name}: A={A}, W={W}, first k = {[round(x, 4) for x in ks[:4]]}")
    for c in cs:
        row = []
        for J in Js:
            pts = skeleton(ks[:J], A)
            gmax, unc = gaps_mod(pts, c, W)
            row.append(f"J={J}: maxgap={gmax:.4f} unc={unc:.2e}")
        print(f"  c={c:<12.6g} " + " | ".join(row))


def check_S1(ks, A, W):
    r = 0.0
    ok = True
    for k in ks:
        if not k > 4 * (r + W):
            ok = False
        r += A * k
    return ok


if __name__ == "__main__":
    W = 1.0
    Js = [8, 10, 12]
    rng = np.random.default_rng(20261209)
    cs_generic = [5.5, 1.0, 7.0, 10 * np.pi, 30.25, 100 * np.e, 166.375, 1000.0, 2.0 ** 0.5 * 1000]

    # R2: rational non-integer theta = 11/2, A = 1
    th = 11 / 2
    ks = [W * th ** j for j in range(1, 14)]
    print("S1 holds (theta=11/2):", check_S1(ks, 1, W))
    report("R2 theta=11/2", ks, 1, W, cs_generic, Js)

    # R2 with A = 2: theta = 19/2 > 4A+1 = 9
    th = 19 / 2
    ks = [W * th ** j for j in range(1, 11)]
    print("S1 holds (theta=19/2, A=2):", check_S1(ks, 2, W))
    report("R2 theta=19/2, A=2", ks, 2, W, [9.5, 1.0, 7.0, 90.25, 1000.0], [6, 7, 8])

    # R3(a): Pisot theta = (5+sqrt29)/2, A = 1, c = W*theta (gap expected) and other c
    th = (5 + 29 ** 0.5) / 2
    ks = [W * th ** j for j in range(1, 14)]
    print("S1 holds (Pisot theta):", check_S1(ks, 1, W))
    report("R3a Pisot theta=(5+sqrt29)/2", ks, 1, W, [W * th, W * th ** 2, W * th ** 3, 7.0, 1000.0], Js)

    # R3(b): integer theta = 6, A = 1, c = 6W
    ks = [W * 6.0 ** j for j in range(1, 13)]
    report("R3b integer theta=6", ks, 1, W, [6.0, 36.0, 7.0], [8, 10])

    # R4: non-Pisot algebraic sqrt(30) and transcendental e+3
    for name, th in [("sqrt30", 30 ** 0.5), ("e+3", np.e + 3)]:
        ks = [W * th ** j for j in range(1, 14)]
        print(f"S1 holds ({name}):", check_S1(ks, 1, W))
        report(f"R4 theta={name}", ks, 1, W, [W * th, 7.0, 1000.0], Js)

    # R4: random ratios uniform on [5.5, 6.5]
    rho = rng.uniform(5.5, 6.5, size=13)
    ks = [5.5 * W]
    for x in rho[:12]:
        ks.append(ks[-1] * x)
    print("S1 holds (random ratios):", check_S1(ks, 1, W))
    report("R4 random ratios U[5.5,6.5]", ks, 1, W, [ks[0], ks[1], 7.0, 1000.0], Js)

    # Degenerate random ratios with atoms at integers {6,7}, k_1 = 6W: Lambda in 6WZ, gap for c = 6W
    rho = rng.choice([6.0, 7.0], size=12)
    ks = [6.0 * W]
    for x in rho[:11]:
        ks.append(ks[-1] * x)
    report("atomic random ratios {6,7}", ks, 1, W, [6.0], [8, 10])
    sys.stdout.flush()
