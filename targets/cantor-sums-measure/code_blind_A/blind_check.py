#!/usr/bin/env python3
"""Blind exact-rational checker of the cell form (CF) of the recurrent-family criterion R1.

Cell form checked (see blind_reconstruction_A.md, R1):
  edges e_0<...<e_N with [e_0,e_N]=I, cells Q_i=[e_i,e_{i+1}], F_i = finite union of closed intervals.
  For a cell i and a move mu=(n,m) with c=b^m/a^n we need c*Q_i inside I (else the move is skipped);
  G(i,mu) = intersection of F_j over all cells j with Q_j meeting c*Q_i (touching counts);
  for every component [p,q] of G(i,mu) and words u,v the rho-robust child image is
      [ t_u + e_{i+1} s_v + a^n p ,  t_u + e_i s_v + a^n q ]      (kept if non-empty).
  Condition CF(i): every component of F_i lies in the union of these child images.

Box mode (R5): (a,b) range over [a0-d,a0+d] x [b0-d,b0+d]; every parameter-dependent quantity is
replaced by an exact enclosure (termwise monotonicity of (1-a)a^j, monotonicity of a^n, b^m, c) and the
child image becomes [max_box(left), min_box(right)].

All decisions use fractions.Fraction; floats from the JSON are converted exactly
('dec': exact value of the decimal string; 'bin': exact value of the IEEE double).
"""
import argparse
import bisect
import itertools
import json
import sys
import time
from fractions import Fraction as Fr


def load(path, mode):
    if mode == 'dec':
        d = json.load(open(path), parse_float=Fr)
        conv = lambda x: Fr(x)
    else:
        d = json.load(open(path))
        conv = lambda x: Fr(x)  # exact binary value for floats, exact for ints
    a = Fr(d['a']); b = Fr(d['b'])
    rho = [Fr(s) for s in d['rho_range']]
    moves = [(int(n), int(m)) for n, m in d['moves']]
    edges = [conv(x) for x in d['edges']]
    cells = [[(conv(p), conv(q)) for p, q in c] for c in d['cells']]
    return a, b, rho, moves, edges, cells


def normalize(ivs):
    """Sort and merge a list of closed intervals (same union)."""
    ivs = sorted(ivs)
    out = []
    for lo, hi in ivs:
        if lo > hi:
            raise ValueError('empty interval in data')
        if out and lo <= out[-1][1]:
            if hi > out[-1][1]:
                out[-1] = (out[-1][0], hi)
        else:
            out.append((lo, hi))
    return out


def intersect(A, B):
    out = []
    i = j = 0
    while i < len(A) and j < len(B):
        lo = max(A[i][0], B[j][0]); hi = min(A[i][1], B[j][1])
        if lo <= hi:
            out.append((lo, hi))
        if A[i][1] < B[j][1]:
            i += 1
        else:
            j += 1
    return out


def cover_gap(lo, hi, ivs):
    """ivs sorted by left end. None if [lo,hi] is inside the union, else a witness of non-coverage."""
    k = 0; N = len(ivs); best = None
    while k < N and ivs[k][0] <= lo:
        if best is None or ivs[k][1] > best:
            best = ivs[k][1]
        k += 1
    if best is None or best < lo:
        return ('point_uncovered', lo)
    reach = best
    while reach < hi:
        best = reach
        while k < N and ivs[k][0] <= reach:
            if ivs[k][1] > best:
                best = ivs[k][1]
            k += 1
        if best == reach:
            nxt = ivs[k][0] if k < N else None
            return ('gap_right_of', reach, nxt)
        reach = best
    return None


def words(n):
    return list(itertools.product((0, 1), repeat=n))


def word_val(w, r):
    return sum(((1 - r) * r ** j for j, wj in enumerate(w) if wj), Fr(0))


def word_enclosure(w, lo, hi):
    """Exact [min,max] of (1-r) sum_j w_j r^j over r in [lo,hi] subset (0,1/2), termwise:
    j=0 term (1-r) is decreasing, j>=1 terms (1-r) r^j increasing on (0, j/(j+1)) which contains (0,1/2)."""
    assert 0 < lo <= hi < Fr(1, 2)
    mn = Fr(0); mx = Fr(0)
    for j, wj in enumerate(w):
        if not wj:
            continue
        if j == 0:
            mn += 1 - hi; mx += 1 - lo
        else:
            mn += (1 - lo) * lo ** j; mx += (1 - hi) * hi ** j
    return mn, mx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cert')
    ap.add_argument('--mode', choices=['dec', 'bin'], default='dec')
    ap.add_argument('--box', default=None, help='half-width d (exact rational string) for the parameter box')
    ap.add_argument('--target', default='0.01,1.98997', help='interval claimed inside C_a+C_b')
    args = ap.parse_args()
    t0 = time.time()
    a0, b0, rho, moves, edges, cells = load(args.cert, args.mode)
    N = len(cells)
    print(f'cert={args.cert} mode={args.mode} box={args.box}')
    print(f'a={a0} b={b0} rho_range={rho[0]},{rho[1]} moves={moves} cells={N} edges={len(edges)}')

    # ---- structural checks -------------------------------------------------------------------
    assert len(edges) == N + 1
    assert edges[0] == rho[0] and edges[-1] == rho[1], 'edges do not span rho_range exactly'
    assert all(edges[i] < edges[i + 1] for i in range(N)), 'edges not increasing'
    assert edges[0] > 0
    assert all((n, m) != (0, 0) and n >= 0 and m >= 0 for n, m in moves)
    F = [normalize(c) for c in cells]
    merged = sum(1 for c, f in zip(cells, F) if len(c) != len(f))
    print(f'structure ok: edges strictly increasing, e_0={edges[0]}, e_N={edges[-1]}; '
          f'cells whose interval list needed merging: {merged}; empty cells: {sum(1 for f in F if not f)}')

    if args.box is None:
        d = Fr(0)
    else:
        d = Fr(args.box)
    a_lo, a_hi, b_lo, b_hi = a0 - d, a0 + d, b0 - d, b0 + d
    assert 0 < a_lo and a_hi < Fr(1, 2) and 0 < b_lo and b_hi < Fr(1, 2)

    # ---- per-move data (exact enclosures; degenerate when d=0) -------------------------------
    mv = {}
    for n, m in moves:
        c_lo = b_lo ** m / a_hi ** n
        c_hi = b_hi ** m / a_lo ** n
        an_lo, an_hi = a_lo ** n, a_hi ** n
        T = [word_enclosure(u, a_lo, a_hi) for u in words(n)]
        S = [word_enclosure(v, b_lo, b_hi) for v in words(m)]
        if d == 0:
            assert all(lo == hi == word_val(u, a0) for (lo, hi), u in zip(T, words(n)))
            assert all(lo == hi == word_val(v, b0) for (lo, hi), v in zip(S, words(m)))
            assert c_lo == c_hi == b0 ** m / a0 ** n
        mv[(n, m)] = dict(c_lo=c_lo, c_hi=c_hi, an_lo=an_lo, an_hi=an_hi, T=T, S=S)

    e0, eN = edges[0], edges[-1]
    n_children = 0
    n_children_used = 0
    failures = []
    move_admissible = {mu: 0 for mu in moves}
    move_used = {mu: 0 for mu in moves}
    min_slack = None  # minimum over cells of (max reach beyond each component end), diagnostic only
    for i in range(N):
        ei, ei1 = edges[i], edges[i + 1]
        child = []
        for mu in moves:
            D = mv[mu]
            lo_img = D['c_lo'] * ei; hi_img = D['c_hi'] * ei1
            if lo_img < e0 or hi_img > eN:
                continue
            move_admissible[mu] += 1
            j1 = max(0, bisect.bisect_left(edges, lo_img) - 1)
            j2 = min(N - 1, bisect.bisect_right(edges, hi_img) - 1)
            # sanity of the index range (exact)
            assert edges[j1 + 1] >= lo_img and (j1 == 0 or edges[j1] < lo_img)
            assert edges[j2] <= hi_img and (j2 == N - 1 or edges[j2 + 1] > hi_img)
            G = F[j1]
            for j in range(j1 + 1, j2 + 1):
                G = intersect(G, F[j])
            for p, q in G:
                pa = D['an_hi'] * p if p >= 0 else D['an_lo'] * p
                qa = D['an_lo'] * q if q >= 0 else D['an_hi'] * q
                for s_lo, s_hi in D['S']:
                    BL = ei1 * s_hi + pa
                    BR = ei * s_lo + qa
                    for t_lo, t_hi in D['T']:
                        L = t_hi + BL; R = t_lo + BR
                        if L <= R:
                            child.append((L, R, mu))
        n_children += len(child)
        child.sort(key=lambda z: (z[0], z[1]))
        ivs = [(L, R) for L, R, _ in child]
        for P, Q in F[i]:
            g = cover_gap(P, Q, ivs)
            if g is not None:
                failures.append((i, (P, Q), g))
        # usage statistics (which child images meet F_i)
        used = set()
        for L, R, mu in child:
            for P, Q in F[i]:
                if L <= Q and R >= P:
                    used.add(mu); n_children_used += 1
                    break
        for mu in used:
            move_used[mu] += 1
        if i % 200 == 0:
            print(f'  cell {i}/{N}  children so far {n_children}  failures so far {len(failures)}  '
                  f'{time.time() - t0:.1f}s', flush=True)

    print(f'cells checked: {N}')
    print(f'child images generated: {n_children}  (meeting F_i: {n_children_used})')
    print('cells where move admissible:', {f'{k}': v for k, v in move_admissible.items()})
    print('cells where move contributes an image meeting F_i:', {f'{k}': v for k, v in move_used.items()})
    print(f'failures: {len(failures)} (uncovered components), in {len(set(f[0] for f in failures))} distinct cells')
    for f in failures[:50]:
        i, comp, g = f
        print(f'  FAIL cell {i} [{float(edges[i]):.12f},{float(edges[i+1]):.12f}] comp '
              f'[{float(comp[0]):.12f},{float(comp[1]):.12f}] witness {g[0]} '
              + ' '.join(f'{float(x):.15g}' for x in g[1:] if x is not None))

    # ---- consequence for rho = 1 -------------------------------------------------------------
    lo_t, hi_t = (Fr(s) for s in args.target.split(','))
    one = Fr(1)
    idx = [i for i in range(N) if edges[i] <= one <= edges[i + 1]]
    for i in idx:
        inside = any(P <= lo_t and hi_t <= Q for P, Q in F[i])
        print(f'rho=1 lies in cell {i} = [{edges[i]}, {edges[i+1]}] ~ [{float(edges[i]):.15f}, '
              f'{float(edges[i+1]):.15f}]; F_i = ' + ', '.join(f'[{float(P):.15f},{float(Q):.15f}]' for P, Q in F[i])
              + f';  [{lo_t},{hi_t}] inside F_i: {inside}')
    print(f'time {time.time() - t0:.1f}s')
    print('RESULT:', 'PASS' if not failures else 'FAIL')


if __name__ == '__main__':
    main()
