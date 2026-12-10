"""Independent cross-checks for blind_check.py (pure Python integers / Fractions, no numpy in decisions).

1. Inside certificate: re-enumerate every admissible lattice-corner family (p, orientation, m) in pure Python and
   every admissible integer square; exact maxima of q over [0,1]; maxima split by side class.
2. Small squares (side < 1): cells touching dV (inside) / all cells whose closed neighbourhood meets a non-V cell
   (crossing) must have w <= 1; report the maximum w over those cells.
3. Brute force with exact rationals: grids of squares (x, y, s on a 1/q lattice) near the holes, the outer corners
   and edges, including squares touching dV only at a corner, squares crossing holes and squares leaving [0,128]^2;
   admissibility tested directly from the definitions; F = int_Q w - |Q| computed exactly.
"""
import json
import random
import sys
from fractions import Fraction

sys.path.insert(0, '/workspace/targets/uncentered-maximal-dimension/code_blind_B')
import blind_check as bc  # noqa: E402  (only load())

D = 1 << 20
BASE = '/workspace/targets/uncentered-maximal-dimension/code_B/'


def cell_in_V(mask, a, b):
    return 0 <= a < 128 and 0 <= b < 128 and mask[a][b] == 1


def wval(w, mask, a, b):
    return w[a][b] if cell_in_V(mask, a, b) else 0


def lattice_in_dV(mask, x, y):
    cells = [cell_in_V(mask, x - 1, y - 1), cell_in_V(mask, x - 1, y), cell_in_V(mask, x, y - 1), cell_in_V(mask, x, y)]
    return any(cells) and not all(cells)


def orient_cell(p, o, a, b):
    """Cell index of the (a, b)-th cell of the block attached to lattice point p in orientation o=(sx, sy)."""
    (px, py), (sx, sy) = p, o
    cx = px + a if sx > 0 else px - 1 - a
    cy = py + b if sy > 0 else py - 1 - b
    return cx, cy


def qmax_exact(S, R, c, m):
    """max over theta in [0,1] of (S - m^2) + (R - 2m) theta + (c - 1) theta^2, all Fractions."""
    a = c - 1
    b = R - 2 * m
    q0 = S - m * m
    cands = [(q0, Fraction(0)), (q0 + b + a, Fraction(1))]
    if a < 0:
        th = -b / (2 * a)
        if 0 < th < 1:
            cands.append((q0 + b * th + a * th * th, th))
    return max(cands)


def inside_pure(mask, w):
    """Pure-Python enumeration of all admissible lattice-corner families for the inside condition."""
    orients = [(1, 1), (-1, 1), (1, -1), (-1, -1)]
    n_fam = 0
    best = None
    best_m_ge1 = None
    best_side_ge1 = None
    for px in range(129):
        for py in range(129):
            for o in orients:
                sx, sy = o
                # first boundary lattice point along the two sides through p
                t = None
                for k in range(129):
                    if lattice_in_dV(mask, px + sx * k, py) or lattice_in_dV(mask, px, py + sy * k):
                        t = k
                        break
                if t is None:
                    continue
                S = Fraction(0)
                for m in range(0, 129):
                    # (m+1)-block must lie in V: new rim cells
                    rim = [orient_cell((px, py), o, m, b) for b in range(m)] + \
                          [orient_cell((px, py), o, a, m) for a in range(m)]
                    corner = orient_cell((px, py), o, m, m)
                    if not all(cell_in_V(mask, *cc) for cc in rim + [corner]):
                        break
                    R = sum(Fraction(wval(w, mask, *cc), D) for cc in rim)
                    c = Fraction(wval(w, mask, *corner), D)
                    if m >= t:
                        n_fam += 1
                        v, th = qmax_exact(S, R, c, m)
                        if best is None or v > best[0]:
                            best = (v, (px, py), o, m, th)
                        if m >= 1 and (best_m_ge1 is None or v > best_m_ge1[0]):
                            best_m_ge1 = (v, (px, py), o, m, th)
                        # restricted to side >= 1: for m = 0 only theta = 1
                        v1 = v if m >= 1 else (S + R + c - (m + 1) ** 2, Fraction(1))[0]
                        if best_side_ge1 is None or v1 > best_side_ge1[0]:
                            best_side_ge1 = (v1, (px, py), o, m)
                    S = S + R + c
    return n_fam, best, best_m_ge1, best_side_ge1


_COLPREF = {}


def colpref(mask, w):
    key = id(w)
    if key not in _COLPREF:
        cp = []
        for a in range(128):
            row = [0]
            for b in range(128):
                row.append(row[-1] + (w[a][b] if mask[a][b] == 1 else 0))
            cp.append(row)
        _COLPREF[key] = cp
    return _COLPREF[key]


def integral_exact(mask, w, x, y, s):
    """Exact int_Q w for Q = [x,x+s]x[y,y+s] (w = 0 off V)."""
    cp = colpref(mask, w)
    ylo, yhi = max(y, Fraction(0)), min(y + s, Fraction(128))
    if ylo >= yhi:
        return Fraction(0)
    b_lo, b_hi = int(ylo // 1), int(yhi // 1)  # cells b_lo .. (b_hi or b_hi-1)
    tot = Fraction(0)
    for a in range(max(int(x // 1), 0), min(int((x + s) // 1), 127) + 1):
        lx = min(x + s, a + 1) - max(x, a)
        if lx <= 0:
            continue
        if b_lo == b_hi:  # inside one row of cells
            g = (yhi - ylo) * (w[a][b_lo] if mask[a][b_lo] == 1 else 0)
        else:
            g = (b_lo + 1 - ylo) * (w[a][b_lo] if mask[a][b_lo] == 1 else 0)
            g += cp[a][b_hi] - cp[a][b_lo + 1]
            if b_hi <= 127 and yhi > b_hi:
                g += (yhi - b_hi) * (w[a][b_hi] if mask[a][b_hi] == 1 else 0)
        tot += lx * g
    return tot / D


def grid_holes(mask):
    return [(a, b) for a in range(128) for b in range(128) if mask[a][b] == 0]


def meets_closed_cell(x, y, s, a, b):
    return x <= a + 1 and x + s >= a and y <= b + 1 and y + s >= b


def interiors_meet(x, y, s, a, b):
    return x < a + 1 and x + s > a and y < b + 1 and y + s > b


def inside_admissible(mask, x, y, s):
    # Q in V: Q inside [0,128]^2 and no interior of a non-V grid cell meets int Q
    if x < 0 or y < 0 or x + s > 128 or y + s > 128:
        return False
    holes = grid_holes_cached(mask)
    if any(interiors_meet(x, y, s, a, b) for (a, b) in holes):
        return False
    # Q meets dV: Q touches the outer boundary or a closed hole cell
    return x == 0 or y == 0 or x + s == 128 or y + s == 128 or any(meets_closed_cell(x, y, s, a, b) for (a, b) in holes)


def cross_admissible(mask, x, y, s):
    # Q not inside int V: Q meets a closed non-V cell (outside (0,128)^2, or a hole)
    if x <= 0 or y <= 0 or x + s >= 128 or y + s >= 128:
        return True
    return any(meets_closed_cell(x, y, s, a, b) for (a, b) in grid_holes_cached(mask))


_HOLES = {}


def grid_holes_cached(mask):
    if id(mask) not in _HOLES:
        _HOLES[id(mask)] = grid_holes(mask)
    return _HOLES[id(mask)]


def brute(mask, w, mode, rng, qden=8):
    holes = [(55, 63), (72, 63)]
    windows = []
    for (hx, hy) in holes:
        windows.append((hx - 3, hx + 4, hy - 3, hy + 4))
    windows += [(-2, 3, -2, 3), (125, 130, -2, 3), (-2, 3, 125, 130), (125, 130, 125, 130),  # outer corners
                (60, 66, -2, 2), (-2, 2, 60, 66), (60, 66, 126, 130), (126, 130, 60, 66)]  # outer edges
    adm_fn = inside_admissible if mode == 'inside' else cross_admissible
    n_test = 0
    n_adm = 0
    best = None
    worst_cnt = 0
    # deterministic: corners on a 1/qden grid inside windows, sides 1/qden .. 3 (step 1/qden)
    for (xa, xb, ya, yb) in windows:
        xs = [Fraction(k, qden) for k in range(xa * qden, xb * qden + 1)]
        ys = [Fraction(k, qden) for k in range(ya * qden, yb * qden + 1)]
        for x in xs[::3]:
            for y in ys[::3]:
                for sk in range(1, 3 * qden + 1, 2):
                    s = Fraction(sk, qden)
                    n_test += 1
                    if not adm_fn(mask, x, y, s):
                        continue
                    n_adm += 1
                    F = integral_exact(mask, w, x, y, s) - s * s
                    if F > 0:
                        worst_cnt += 1
                    if best is None or F > best[0]:
                        best = (F, (x, y, s))
    # random squares: sides log-uniform in [1/64, 140], centres near holes / boundary / anywhere, odd denominators
    for _ in range(40000):
        r = rng.random()
        s = Fraction(int(64 * 2 ** (rng.random() * 13.1)), 64 * 37)
        if r < 0.4:
            hx, hy = holes[rng.randrange(2)]
            cx = Fraction(hx * 74 + rng.randrange(-200, 274), 74)
            cy = Fraction(hy * 74 + rng.randrange(-200, 274), 74)
        elif r < 0.7:
            side = rng.randrange(4)
            tpos = Fraction(rng.randrange(0, 128 * 53), 53)
            off = Fraction(rng.randrange(-300, 300), 53)
            cx, cy = [(off, tpos), (128 + off, tpos), (tpos, off), (tpos, 128 + off)][side]
        else:
            cx = Fraction(rng.randrange(-20 * 31, 148 * 31), 31)
            cy = Fraction(rng.randrange(-20 * 31, 148 * 31), 31)
        x, y = cx - s * Fraction(rng.randrange(0, 101), 100), cy - s * Fraction(rng.randrange(0, 101), 100)
        n_test += 1
        if not adm_fn(mask, x, y, s):
            continue
        n_adm += 1
        F = integral_exact(mask, w, x, y, s) - s * s
        if F > 0:
            worst_cnt += 1
        if best is None or F > best[0]:
            best = (F, (x, y, s))
    return dict(tested=n_test, admissible=n_adm, positive=worst_cnt, max_F=str(best[0]), max_F_float=float(best[0]),
                argmax=[str(u) for u in best[1]])


def small_square_cells(mask, w, mode):
    """Max w over cells that admissible squares of side < 1 can sit in (corner families m = 0)."""
    mx = None
    cnt = 0
    for a in range(128):
        for b in range(128):
            if not cell_in_V(mask, a, b):
                continue
            corners = [(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)]
            if mode == 'inside':
                ok = any(lattice_in_dV(mask, *p) for p in corners)
            else:
                ok = any(not cell_in_V(mask, a + da, b + db) for da in (-1, 0, 1) for db in (-1, 0, 1))
            if ok:
                cnt += 1
                v = Fraction(w[a][b], D)
                if mx is None or v > mx[0]:
                    mx = (v, (a, b))
    return dict(cells=cnt, max_w=str(mx[0]), max_w_float=float(mx[0]), at=mx[1])


def main():
    rng = random.Random(20261210)
    out = {}
    hdr, mask, w = bc.load(BASE + 'cert_inside_L128_g16_h1.txt')
    n_fam, best, best1, bests1 = inside_pure(mask, w)
    out['inside_pure_families'] = dict(families=n_fam, max=str(best[0]), max_at=str(best[1:]),
                                       max_m_ge1=str(best1[0]), max_m_ge1_float=float(best1[0]),
                                       max_m_ge1_at=str(best1[1:]),
                                       max_side_ge1=str(bests1[0]), max_side_ge1_float=float(bests1[0]),
                                       max_side_ge1_at=str(bests1[1:]))
    print(json.dumps(out['inside_pure_families']), flush=True)
    out['inside_small_cells'] = small_square_cells(mask, w, 'inside')
    print(json.dumps(out['inside_small_cells'], default=str), flush=True)
    out['inside_brute'] = brute(mask, w, 'inside', rng)
    print(json.dumps(out['inside_brute']), flush=True)
    hdr, maskc, wc = bc.load(BASE + 'cert_cross_L128_g16_h1.txt')
    out['cross_small_cells'] = small_square_cells(maskc, wc, 'cross')
    print(json.dumps(out['cross_small_cells'], default=str), flush=True)
    out['cross_brute'] = brute(maskc, wc, 'cross', rng)
    print(json.dumps(out['cross_brute']), flush=True)
    json.dump(out, open('/workspace/targets/uncentered-maximal-dimension/code_blind_B/blind_check_details_out.txt',
                        'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
