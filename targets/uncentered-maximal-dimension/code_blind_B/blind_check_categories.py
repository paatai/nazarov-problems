"""Maxima of F = int_Q w - |Q| over non-degenerate admissible squares, by category (exact, int64 + Fraction).

Categories for a lattice-corner family (p, o, m), theta in (0,1) (constant in theta):
  'inV'   : (m+1)-block inside V              (square inside V touching dV through a side at p)
  'hole'  : (m+1)-block contains a grid hole  (square crosses a hole)
  'out'   : (m+1)-block leaves [0,128]^2      (square leaves the big square)
The degenerate endpoint (m = 0, theta = 0) is excluded; for m = 0 the maximum is max(0, c - 1) theta^2 -> report c - 1.
"""
import json
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, '/workspace/targets/uncentered-maximal-dimension/code_blind_B')
import blind_check as bc  # noqa: E402

D = bc.D
BASE = '/workspace/targets/uncentered-maximal-dimension/code_B/'


def run(name, mode, P=130, mmax=128):
    hdr, mask, w = bc.load(BASE + name)
    A, NV = bc.pad(mask, w, P)
    OUT = np.ones_like(NV)
    OUT[P:P + 128, P:P + 128] = 0  # 1 = cell outside the big square
    HOLE = NV * (1 - OUT)          # 1 = grid hole
    N = A.shape[0]
    res = {}
    for (fx, fy), A2, N2 in bc.orient_views(A, NV):
        O2 = OUT[::-1, :] if fx else OUT
        O2 = O2[:, ::-1] if fy else O2
        H2 = HOLE[::-1, :] if fx else HOLE
        H2 = H2[:, ::-1] if fy else H2
        PA, PN, PO, PH = bc.prefix(A2), bc.prefix(N2), bc.prefix(np.ascontiguousarray(O2)), \
            bc.prefix(np.ascontiguousarray(H2))
        if mode == 'inside':
            B = bc.lattice_boundary(N2)
        for m in range(0, mmax + 1):
            n = N - m - 2
            if n <= 0:
                break
            i0 = 1
            S = bc.blocksum(PA, i0, i0, m, n, n) if m > 0 else np.zeros((n, n), dtype=np.int64)
            S1 = bc.blocksum(PA, i0, i0, m + 1, n, n)
            c = A2[i0 + m:i0 + m + n, i0 + m:i0 + m + n]
            nonV2 = bc.blocksum(PN, i0 - 1, i0 - 1, m + 2, n, n)
            out1 = bc.blocksum(PO, i0, i0, m + 1, n, n)
            hole1 = bc.blocksum(PH, i0, i0, m + 1, n, n)
            nonV1 = bc.blocksum(PN, i0, i0, m + 1, n, n)
            adm = nonV2 > 0  # crossing admissibility; for 'inside' also requires (m+1)-block in V (same rim test)
            cats = {'inV': adm & (nonV1 == 0), 'hole': adm & (hole1 > 0) & (out1 == 0), 'out': adm & (out1 > 0)}
            if mode == 'inside':
                cats = {'inV': cats['inV']}
            q0, q1, vert, num, den = bc.family_max(S, S1, c, m)
            for cat, msk in cats.items():
                if not msk.any():
                    continue
                r = res.setdefault(cat, dict(families=0, best=None, at=None))
                r['families'] += int(msk.sum())
                cand = []
                if m >= 1:
                    v = np.where(msk, q0, np.iinfo(np.int64).min)
                    t = np.unravel_index(np.argmax(v), v.shape)
                    cand.append((Fraction(int(v[t])), t, 'theta=0'))
                v = np.where(msk, q1, np.iinfo(np.int64).min)
                t = np.unravel_index(np.argmax(v), v.shape)
                cand.append((Fraction(int(v[t])), t, 'theta=1' if m >= 1 else 'theta=1 (unit square; side<1 max is c-1)'))
                vm = msk & vert
                if vm.any():
                    fl = np.where(vm, num // den, np.iinfo(np.int64).min)
                    top = fl.max()
                    for t in np.argwhere(vm & (fl == top)):
                        t = tuple(int(u) for u in t)
                        cand.append((Fraction(int(num[t]), int(den[t])), t, 'vertex'))
                for v, t, kind in cand:
                    if r['best'] is None or v > r['best']:
                        x, y = t[0] + i0, t[1] + i0
                        ox, oy = bc.to_orig_corner(fx, fy, x, y, N, P)
                        r['best'] = v
                        r['at'] = dict(corner=(int(ox), int(oy)), orientation=('R' if fx else 'L') + ('U' if fy else 'D'),
                                       m=m, kind=kind)
    for cat, r in res.items():
        r['best_value'] = str(r['best'] / D)
        r['best_float'] = float(r['best'] / D)
        del r['best']
    return res


def main():
    out = {}
    for name, mode in (('cert_inside_L128_g16_h1.txt', 'inside'), ('cert_cross_L128_g16_h1.txt', 'cross')):
        out[mode] = run(name, mode)
        print(mode, json.dumps(out[mode], default=str), flush=True)
    json.dump(out, open('/workspace/targets/uncentered-maximal-dimension/code_blind_B/blind_check_categories_out.txt',
                        'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
