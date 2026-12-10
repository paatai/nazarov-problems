"""Hostile auditor B: independent EXACT check of constructor B's planar certificates.

No code from code_B is imported.  Pure Python integers / Fractions only (no numpy, no floats in any decision).

    python3 exact_check.py ../code_B/cert_inside_L128_g16_h1.txt inside
    python3 exact_check.py ../code_B/cert_cross_L128_g16_h1.txt cross

Definition checked (V = union of the closed cells marked 1, U = int V):
  inside : for every closed square Q with Q c V and Q not c int V :  int_Q w <= |Q|
  cross  : for every closed square Q with Q not c int V             :  int_Q w <= |Q|
Reduction (Lemma B3, re-proved in audit_hostile_B.md): for fixed side s the admissible corners (a,b) form a union of
closed faces of the grid {a or a+s in Z} x {b or b+s in Z} on which (a,b) -> int_Q w is bilinear, so it suffices to
check squares with a corner P in Z^2, all 4 orientations, all sides s = m + theta, theta in [0,1].
Admissibility is decided DIRECTLY from the geometry (coordinates compared with the outer box and with each closed /
open non-V cell inside the box), separately at theta = 0, at theta in (0,1) (constant there because all
comparisons are of the form integer + theta vs integer; representative theta = 1/2, coordinates doubled), and at
theta = 1.  For theta in (0,1) admissible, the maximum of F on the CLOSED interval [0,1] is checked (limits count).
"""
import sys, json, random, time
from fractions import Fraction


def load(path):
    V, W, hdr = [], [], None
    with open(path) as fh:
        for line in fh:
            if line.startswith("#V "):
                V.append([ch == "1" for ch in line[3:].strip()])
            elif line.startswith("# {"):
                hdr = json.loads(line[2:])
            elif line.startswith("#"):
                continue
            elif line.strip():
                W.append([int(t) for t in line.split()])
    return V, W, hdr


def main(path, mode, seed=12345):
    t0 = time.time()
    V, W, hdr = load(path)
    nx, ny = len(V), len(V[0])
    assert len(W) == nx and all(len(r) == ny for r in W) and all(len(r) == ny for r in V)
    K, E, T = hdr["K"], hdr["E"], hdr["T"]
    # w = w_int * 2^E / (2^K * T);   int_Q w <= s^2  <=>  NUM * int_Q w_int <= DEN * s^2
    NUM, DEN = 1 << E, (1 << K) * T
    assert all(W[i][j] >= 0 for i in range(nx) for j in range(ny))
    assert all(W[i][j] == 0 for i in range(nx) for j in range(ny) if not V[i][j])
    holes = [(i, j) for i in range(nx) for j in range(ny) if not V[i][j]]
    area = nx * ny - len(holes)
    total = sum(sum(r) for r in W)
    sum_w = Fraction(total * NUM, DEN)
    wmax = Fraction(max(max(r) for r in W) * NUM, DEN)

    S_triv = 1                     # squares of side >= S_triv: int_Q w <= sum w < S_triv^2 <= s^2
    while Fraction(S_triv * S_triv) <= sum_w:
        S_triv += 1
    pad = max(nx, ny, S_triv) + 4
    NX, NY = nx + 2 * pad, ny + 2 * pad
    Wp = [[0] * NY for _ in range(NX)]
    for i in range(nx):
        for j in range(ny):
            Wp[i + pad][j + pad] = W[i][j]
    Pf = [[0] * (NY + 1) for _ in range(NX + 1)]
    for i in range(NX):
        row, prev, acc = Pf[i + 1], Pf[i], 0
        for j in range(NY):
            acc += Wp[i][j]
            row[j + 1] = prev[j + 1] + acc

    def rect(i0, i1, j0, j1):          # sum of w_int over cells i0<=i<i1, j0<=j<j1 (box coordinates)
        if i1 <= i0 or j1 <= j0:
            return 0
        i0 += pad; i1 += pad; j0 += pad; j1 += pad
        assert 0 <= i0 and i1 <= NX and 0 <= j0 and j1 <= NY
        return Pf[i1][j1] - Pf[i0][j1] - Pf[i1][j0] + Pf[i0][j0]

    def wcell(i, j):
        assert 0 <= i + pad < NX and 0 <= j + pad < NY
        return Wp[i + pad][j + pad]

    # ---- geometry in doubled coordinates (endpoints are integers or integers + 1/2) ----
    LX2, LY2 = 2 * nx, 2 * ny
    holes2 = [(2 * i, 2 * i + 2, 2 * j, 2 * j + 2) for (i, j) in holes]

    def inside2(x0, x1, y0, y1):       # closed Q c V  <=>  Q c box and Q misses every OPEN hole cell
        if x0 < 0 or y0 < 0 or x1 > LX2 or y1 > LY2:
            return False
        for (a0, a1, b0, b1) in holes2:
            if x0 < a1 and x1 > a0 and y0 < b1 and y1 > b0:
                return False
        return True

    def touch2(x0, x1, y0, y1):        # Q not c int V  <=>  Q meets complement of open box or a CLOSED hole cell
        if x0 <= 0 or y0 <= 0 or x1 >= LX2 or y1 >= LY2:
            return True
        for (a0, a1, b0, b1) in holes2:
            if x0 <= a1 and x1 >= a0 and y0 <= b1 and y1 >= b0:
                return True
        return False

    stats = dict(families=0, adm_open=0, adm_t1=0, adm_t0=0, vertex_tests=0)
    best = [None]
    viol = []

    def record(num, den, descr):
        v = Fraction(num, den)
        if best[0] is None or v > best[0][0]:
            best[0] = (v, descr)
        if v > 0:
            viol.append((float(v), descr))

    def family(sx, sy, px, py, m):
        """Check the lattice-corner family (corner P, orientation, sides m+theta).  Returns inside-ness of theta=1/2."""
        if sx == 1:
            xa2, xb2 = 2 * px, 2 * px + 2 * m           # x-extent at theta: [xa2, xb2 + 2 theta]
            fx0, fx1, pxc = px, px + m, px + m
            X = lambda t2: (xa2, xb2 + t2)
        else:
            xa2, xb2 = 2 * px - 2 * m, 2 * px           # x-extent at theta: [xa2 - 2 theta, xb2]
            fx0, fx1, pxc = px - m, px, px - m - 1
            X = lambda t2: (xa2 - t2, xb2)
        if sy == 1:
            ya2, yb2 = 2 * py, 2 * py + 2 * m
            fy0, fy1, pyc = py, py + m, py + m
            Y = lambda t2: (ya2, yb2 + t2)
        else:
            ya2, yb2 = 2 * py - 2 * m, 2 * py
            fy0, fy1, pyc = py - m, py, py - m - 1
            Y = lambda t2: (ya2 - t2, yb2)
        stats["families"] += 1
        xo, yo = X(1), Y(1)
        if mode == "inside":
            ins_o = inside2(*xo, *yo)
            if not ins_o:
                return False
            a_open = touch2(*xo, *yo)
            x1, y1 = X(2), Y(2)
            a_t1 = inside2(*x1, *y1) and touch2(*x1, *y1)
            x0, y0 = X(0), Y(0)
            a_t0 = m >= 1 and inside2(*x0, *y0) and touch2(*x0, *y0)
        else:
            ins_o = True
            a_open = touch2(*xo, *yo)
            a_t1 = touch2(*X(2), *Y(2))
            a_t0 = m >= 1 and touch2(*X(0), *Y(0))
        if not (a_open or a_t1 or a_t0):
            return ins_o
        c0 = rect(fx0, fx1, fy0, fy1)
        c1 = rect(fx0, fx1, pyc, pyc + 1) + rect(pxc, pxc + 1, fy0, fy1)
        c2 = wcell(pxc, pyc)
        A = NUM * c0 - DEN * m * m
        B = NUM * c1 - DEN * 2 * m
        C = NUM * c2 - DEN
        F0, F1 = A, A + B + C
        d = (sx, sy, px, py, m)
        if a_open:
            stats["adm_open"] += 1
            if m >= 1:
                record(F0, DEN, d + ("theta->0 in open family",))
            elif F0 != 0:
                viol.append(("degenerate F0 != 0", d))
            record(F1, DEN, d + ("theta->1 in open family",))
            if C < 0 and 0 < B < -2 * C:
                stats["vertex_tests"] += 1
                record(4 * A * C - B * B, 4 * C * DEN, d + ("vertex", str(Fraction(-B, 2 * C))))
        if a_t1:
            stats["adm_t1"] += 1
            record(F1, DEN, d + ("theta=1",))
        if a_t0:
            stats["adm_t0"] += 1
            record(F0, DEN, d + ("theta=0",))
        return ins_o

    if mode == "inside":
        for sx in (1, -1):
            for sy in (1, -1):
                for px in range(-2, nx + 3):
                    for py in range(-2, ny + 3):
                        for m in range(0, max(nx, ny) + 2):
                            if not family(sx, sy, px, py, m):
                                break      # theta=1/2 square not in V: no larger square of this corner is
    else:
        # every square of side <= S_triv meeting the closed box; families m = 0..S_triv-1 cover sides (0, S_triv]
        for sx in (1, -1):
            for sy in (1, -1):
                for m in range(0, S_triv):
                    # x-extent [x0,x1] with x1 - x0 <= m+1 must meet [0, nx]
                    pxs = range(-m - 1, nx + 1) if sx == 1 else range(0, nx + m + 2)
                    pys = range(-m - 1, ny + 1) if sy == 1 else range(0, ny + m + 2)
                    for px in pxs:
                        for py in pys:
                            family(sx, sy, px, py, m)

    # ---- formula check: polynomial vs brute-force cell-overlap sum at random rational theta ----
    rng = random.Random(seed)
    nform = 0
    for _ in range(400):
        sx, sy = rng.choice((1, -1)), rng.choice((1, -1))
        m = rng.randrange(0, max(1, min(60, pad - 5)))
        px, py = rng.randrange(-3, nx + 3), rng.randrange(-3, ny + 3)
        th = Fraction(rng.randrange(1, 10 ** 6), 10 ** 6)
        s = m + th
        xa, xb = (px, px + s) if sx == 1 else (px - s, px)
        ya, yb = (py, py + s) if sy == 1 else (py - s, py)
        brute = Fraction(0)
        for i in range(nx):
            ox = min(xb, i + 1) - max(xa, i)
            if ox <= 0:
                continue
            for j in range(ny):
                oy = min(yb, j + 1) - max(ya, j)
                if oy > 0 and W[i][j]:
                    brute += W[i][j] * ox * oy
        if sx == 1:
            fx0, fx1, pxc = px, px + m, px + m
        else:
            fx0, fx1, pxc = px - m, px, px - m - 1
        if sy == 1:
            fy0, fy1, pyc = py, py + m, py + m
        else:
            fy0, fy1, pyc = py - m, py, py - m - 1
        poly = rect(fx0, fx1, fy0, fy1) + th * (rect(fx0, fx1, pyc, pyc + 1) + rect(pxc, pxc + 1, fy0, fy1)) \
            + th * th * wcell(pxc, pyc)
        assert poly == brute, (sx, sy, px, py, m, th, poly, brute)
        nform += 1

    b = best[0]
    out = dict(file=path, mode=mode, grid=[nx, ny], holes=holes, area=area, K=K, E=E, T=T,
               sum_w=f"{sum_w.numerator}/{sum_w.denominator}", sum_w_float=float(sum_w),
               margin=float(sum_w - area), w_max=float(wmax), stats=stats, side_trivial_from=S_triv,
               max_F_over_candidates=None if b is None else [str(b[0]), float(b[0]), [str(z) for z in b[1]]],
               n_violations=len(viol), violations=viol[:20], formula_checks=nform,
               valid=(len(viol) == 0 and sum_w > area), sec=round(time.time() - t0, 1))
    print(json.dumps(out))
    return out


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
