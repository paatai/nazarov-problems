"""Blind exact checker for the stored certificates (inside and crossing versions).

Reduction (proved in blind_reconstruction_B.md, R1(b)):
  For fixed side s, F(Q) = int_Q w - |Q| is piecewise bilinear in the lower-left corner (x, y) on the arrangement
  x in Z u (Z - s), y in Z u (Z - s).  Every admissible square (inside: Q in V meeting dV; crossing: Q meets a closed
  non-V cell) is dominated by an admissible square with a lattice corner.  A lattice-cornered square is described by
  (corner p, orientation o, m = floor(s), theta = s - m in [0,1)); for theta in (0,1) admissibility does not depend on
  theta and F = q(theta) = (S - m^2) + (R - 2m) theta + (c - 1) theta^2 with S = sum over the m x m block at p,
  R = sum over the 2m cells of the L-shaped rim, c = far corner cell.  Integer squares are the endpoints.

All decisions use Python / numpy int64 integers (overflow bounds asserted); exact maxima via fractions.Fraction.
w = w_int / D with D = 2^20.
"""
import sys
import json
from fractions import Fraction

import numpy as np

D = 1 << 20


def load(path):
    lines = open(path).read().splitlines()
    mask_lines = [l for l in lines if l.startswith('#V ')]
    data_lines = [l for l in lines if l.strip() and not l.startswith('#')]
    mask = [[int(ch) for ch in l[3:].strip()] for l in mask_lines]
    w = [[int(tok) for tok in l.split()] for l in data_lines]
    assert len(mask) == 128 and all(len(r) == 128 for r in mask), 'mask shape'
    assert len(w) == 128 and all(len(r) == 128 for r in w), 'w shape'
    return lines[:3], mask, w


def basic_facts(mask, w):
    holes = [(i, j) for i in range(128) for j in range(128) if mask[i][j] == 0]
    tot_V = sum(w[i][j] for i in range(128) for j in range(128) if mask[i][j] == 1)
    tot_off = sum(w[i][j] for i in range(128) for j in range(128) if mask[i][j] == 0)
    wmin = min(min(r) for r in w)
    wmax = max(w[i][j] for i in range(128) for j in range(128) if mask[i][j] == 1)
    area = sum(map(sum, mask))
    return dict(holes=holes, sum_w_int_on_V=tot_V, sum_w_int_off_V=tot_off, w_int_min=wmin, w_int_max_on_V=wmax,
                area=area, integral=Fraction(tot_V, D), margin=Fraction(tot_V, D) - area)


def pad(mask, w, P):
    N = 128 + 2 * P
    A = np.zeros((N, N), dtype=np.int64)
    NV = np.ones((N, N), dtype=np.int64)  # 1 = cell not in V
    for i in range(128):
        for j in range(128):
            if mask[i][j] == 1:
                NV[i + P, j + P] = 0
                A[i + P, j + P] = w[i][j]
    return A, NV


def prefix(M):
    N0, N1 = M.shape
    P = np.zeros((N0 + 1, N1 + 1), dtype=np.int64)
    P[1:, 1:] = M.cumsum(0).cumsum(1)
    return P


def blocksum(P, i0, j0, k, ni, nj):
    """Sums of k x k blocks with lower-left cell (i0 + a, j0 + b), a < ni, b < nj (vectorised)."""
    return (P[i0 + k:i0 + k + ni, j0 + k:j0 + k + nj] - P[i0:i0 + ni, j0 + k:j0 + k + nj]
            - P[i0 + k:i0 + k + ni, j0:j0 + nj] + P[i0:i0 + ni, j0:j0 + nj])


def lattice_boundary(NV):
    """B[x, y] = 1 iff lattice point (x, y) lies in dV (some adjacent cell in V and some not)."""
    N = NV.shape[0]
    NVp = np.ones((N + 2, N + 2), dtype=np.int64)
    NVp[1:-1, 1:-1] = NV
    # lattice point (x, y), x,y in 0..N, adjacent cells (x-1,y-1),(x-1,y),(x,y-1),(x,y) -> NVp indices +1
    s = NVp[0:N + 1, 0:N + 1] + NVp[0:N + 1, 1:N + 2] + NVp[1:N + 2, 0:N + 1] + NVp[1:N + 2, 1:N + 2]
    return ((s > 0) & (s < 4)).astype(np.int64)


def family_max(S, S1, c, m):
    """Exact data for max_{theta in [0,1]} q(theta), in units 1/D, vectorised over int64 arrays.

    Returns (q0, q1, vert_mask, num, den): endpoint values q0 = S - m^2 D, q1 = S1 - (m+1)^2 D and, where the vertex
    of the concave parabola lies in (0,1), its value num / den (den = 4 (D - c) > 0)."""
    R = S1 - S - c
    q0 = S - m * m * D
    q1 = S1 - (m + 1) * (m + 1) * D
    b = R - 2 * m * D
    a = c - D  # coefficient of theta^2 (units 1/D)
    vert = (a < 0) & (b > 0) & (b < -2 * a)
    bb = np.where(vert, b, 0)
    den = np.where(vert, -4 * a, 1)
    num = np.where(vert, den * q0 + bb * bb, 0)  # = 4(D-c) q0 + b^2
    return q0, q1, vert, num, den


class Tracker:
    """Track the exact maximum of a collection of rationals given as int64 arrays (value = num/den, den > 0)."""

    def __init__(self):
        self.best = None
        self.where = None

    def offer(self, num, den, mask, info_fn, integer=False):
        if not mask.any():
            return
        if integer:
            vals = np.where(mask, num, np.iinfo(np.int64).min)
            t = np.unravel_index(np.argmax(vals), vals.shape)
            v = Fraction(int(vals[t]))
            if self.best is None or v > self.best:
                self.best = v
                self.where = info_fn(tuple(int(u) for u in t))
            return
        fl = np.where(mask, num // den, np.iinfo(np.int64).min)
        top = fl.max()
        if self.best is not None and Fraction(int(top) + 1) <= self.best:
            return
        idx = np.argwhere(mask & (fl == top))
        for t in idx:
            t = tuple(int(u) for u in t)
            v = Fraction(int(num[t]), int(den[t]))
            if self.best is None or v > self.best:
                self.best = v
                self.where = info_fn(t)


def orient_views(A, NV):
    """Four orientations: flips so that orientation o becomes lower-left (LL)."""
    out = []
    for fx in (False, True):
        for fy in (False, True):
            A2, N2 = A, NV
            if fx:
                A2, N2 = A2[::-1, :], N2[::-1, :]
            if fy:
                A2, N2 = A2[:, ::-1], N2[:, ::-1]
            out.append(((fx, fy), np.ascontiguousarray(A2), np.ascontiguousarray(N2)))
    return out


def to_orig_corner(fx, fy, x, y, N, P):
    """Map a lattice point of a flipped padded grid back to original coordinates."""
    if fx:
        x = N - x
    if fy:
        y = N - y
    return x - P, y - P


def check(mask, w, mode, mmax=128, P=130):
    A, NV = pad(mask, w, P)
    N = A.shape[0]
    wmax = int(A.max())
    # |S|,|S1| <= 128^2 2^23 = 2^37, |q0| < 2^38; vertex case: den <= 2^22, 0 < b < 2^21  =>  |num| < 2^61
    assert int(A.min()) >= 0 and wmax <= (1 << 23), 'overflow guard: need 0 <= w_int <= 2^23'
    trk = Tracker()
    n_fam = 0
    n_vert = 0
    n_viol = 0
    for (fx, fy), A2, N2 in orient_views(A, NV):
        PA = prefix(A2)
        PN = prefix(N2)
        if mode == 'inside':
            B = lattice_boundary(N2)  # (N+1) x (N+1)
            # t_row[x, y] = min{a >= 0 : B[x + a, y] = 1}, t_col[x, y] = min{a >= 0: B[x, y + a] = 1}
            INF = 10 ** 6
            t_row = np.full((N + 1, N + 1), INF, dtype=np.int64)
            t_col = np.full((N + 1, N + 1), INF, dtype=np.int64)
            for x in range(N, -1, -1):
                nxt = t_row[x + 1, :] + 1 if x < N else np.full(N + 1, INF, dtype=np.int64)
                t_row[x, :] = np.where(B[x, :] == 1, 0, np.minimum(nxt, INF))
            for y in range(N, -1, -1):
                nxt = t_col[:, y + 1] + 1 if y < N else np.full(N + 1, INF, dtype=np.int64)
                t_col[:, y] = np.where(B[:, y] == 1, 0, np.minimum(nxt, INF))
            touch = np.minimum(t_row, t_col)
        for m in range(0, mmax + 1):
            if mode == 'inside':
                # corners p = (i, j) with lattice coords in [lo, hi]; block cells (i..i+m, j..j+m) inside array
                lo = 1
                n = N - m - lo  # i from lo to N-m-1
                if n <= 0:
                    break
                i0 = lo
                nonV = blocksum(PN, i0, i0, m + 1, n, n)
                adm = (nonV == 0) & (touch[i0:i0 + n, i0:i0 + n] <= m)
            else:
                lo = 1
                n = N - m - lo - 1  # need (m+2)-block from (i-1) to (i+m) inside array
                if n <= 0:
                    break
                i0 = lo
                nonV = blocksum(PN, i0 - 1, i0 - 1, m + 2, n, n)
                adm = nonV > 0
            S = blocksum(PA, i0, i0, m, n, n) if m > 0 else np.zeros((n, n), dtype=np.int64)
            S1 = blocksum(PA, i0, i0, m + 1, n, n)
            c = A2[i0 + m:i0 + m + n, i0 + m:i0 + m + n]
            # skip families whose block meets no mass only for bookkeeping speed: q <= 0 trivially there
            q0, q1, vert, num, den = family_max(S, S1, c, m)
            n_fam += int(adm.sum())
            n_vert += int((adm & vert).sum())
            one = np.ones_like(q0)

            def info(t, m=m, fx=fx, fy=fy, i0=i0, kind=''):
                x, y = t[0] + i0, t[1] + i0
                ox, oy = to_orig_corner(fx, fy, x, y, N, P)
                return dict(corner=(ox, oy), orientation=('R' if fx else 'L') + ('U' if fy else 'D'), m=m)

            for arr_num, arr_den, msk, kind, integer in ((q0, one, adm, 'theta=0', True),
                                                         (q1, one, adm, 'theta=1', True),
                                                         (num, den, adm & vert, 'vertex', False)):
                trk.offer(arr_num, arr_den, msk,
                          lambda t, kind=kind, info=info: dict(info(t), kind=kind), integer=integer)
            # exact violation count: q0 > 0 or q1 > 0 or (vertex and num > 0)
            viol = adm & ((q0 > 0) | (q1 > 0) | (vert & (num > 0)))
            n_viol += int(viol.sum())
    best = trk.best / D if trk.best is not None else None
    return dict(mode=mode, families_checked=n_fam, families_with_interior_vertex=n_vert, violating_families=n_viol,
                max_excess=best, max_excess_float=float(best) if best is not None else None, argmax=trk.where)


def integer_squares_inside(mask, w, P=2):
    """All integer squares [i,i+k]x[j,j+k] inside V touching dV (some boundary lattice point in dV)."""
    A, NV = pad(mask, w, P)
    N = A.shape[0]
    PA, PN = prefix(A), prefix(NV)
    B = lattice_boundary(NV)
    # prefix sums of B along x (rows) and y (columns)
    Bx = np.zeros((N + 2, N + 1), dtype=np.int64)
    Bx[1:, :] = B.cumsum(0)
    By = np.zeros((N + 1, N + 2), dtype=np.int64)
    By[:, 1:] = B.cumsum(1)
    best = None
    arg = None
    cnt = 0
    viol = 0
    for k in range(1, 129):
        n = N - k
        if n <= 0:
            break
        S = blocksum(PA, 0, 0, k, n, n)
        nonV = blocksum(PN, 0, 0, k, n, n)
        ii = np.arange(n)[:, None]
        jj = np.arange(n)[None, :]
        # bottom side y = j, x in [i, i+k]: sum_{x=i}^{i+k} B[x, j] = Bx[i+k+1, j] - Bx[i, j]
        bot = Bx[ii + k + 1, jj] - Bx[ii, jj]
        top = Bx[ii + k + 1, jj + k] - Bx[ii, jj + k]
        left = By[ii, jj + k + 1] - By[ii, jj]
        right = By[ii + k, jj + k + 1] - By[ii + k, jj]
        adm = (nonV == 0) & ((bot + top + left + right) > 0)
        cnt += int(adm.sum())
        val = np.where(adm, S - k * k * D, np.iinfo(np.int64).min)
        viol += int((adm & (val > 0)).sum())
        if adm.any():
            t = np.unravel_index(np.argmax(val), val.shape)
            v = Fraction(int(val[t]), D)
            if best is None or v > best:
                best = v
                arg = dict(lower_left=(int(t[0]) - P, int(t[1]) - P), side=k)
    return dict(integer_squares_checked=cnt, violating=viol, max_excess=best, max_excess_float=float(best), argmax=arg)


def main():
    base = '/workspace/targets/uncentered-maximal-dimension/code_B/'
    out = {}
    for name, mode in (('cert_inside_L128_g16_h1.txt', 'inside'), ('cert_cross_L128_g16_h1.txt', 'cross')):
        hdr, mask, w = load(base + name)
        bf = basic_facts(mask, w)
        res = check(mask, w, mode)
        rec = dict(file=name, holes=bf['holes'], area=bf['area'], sum_w_int_on_V=bf['sum_w_int_on_V'],
                   sum_w_int_off_V=bf['sum_w_int_off_V'], w_int_min=bf['w_int_min'],
                   w_int_max_on_V=bf['w_int_max_on_V'], w_max=str(Fraction(bf['w_int_max_on_V'], D)),
                   w_max_float=bf['w_int_max_on_V'] / D,
                   integral=str(bf['integral']), integral_float=float(bf['integral']),
                   margin=str(bf['margin']), margin_float=float(bf['margin']))
        res['max_excess'] = str(res['max_excess'])
        rec['families'] = res
        if mode == 'inside':
            r2 = integer_squares_inside(mask, w)
            r2['max_excess'] = str(r2['max_excess'])
            rec['integer_squares'] = r2
        out[mode] = rec
        print(json.dumps(rec, default=str), flush=True)
    json.dump(out, open('/workspace/targets/uncentered-maximal-dimension/code_blind_B/blind_check_out.txt', 'w'),
              indent=1, default=str)


if __name__ == '__main__':
    main()
