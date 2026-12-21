"""Local check of the transition systems of Theorem D (constructor_D.md, section 6.5).

Tricosm, S = {a, a^-1, c, c^-1} with a = e1 t^3 = (e1, 3) and c = t^2 = (0, 2); law (v,n)(w,m) = (v + rho^n w, n + m).
Columns are the c-cosets kappa(v, eps) = {(v, eps + 2j)}, position j.  Phases R^(r), r in Z/4, match (v,n) with (v,n+2)
when n - r = 0 or 1 (mod 4).  For every ordered pair (r_lo, r_hi), r_lo != r_hi, the script builds the matching of the
columns of one pair (and its bridge) that uses phase r_lo below the gadget and r_hi above it (bridges keep their common
phase outside the defect), and checks on a window of positions that it is a perfect matching using edges of S, and that
it agrees with r_lo far below and with r_hi far above.  It also checks that R^(r), R^(r') differ exactly on the active
columns.

Usage: python3 gadget_check.py [break]   (break: wrong hole parity, a negative control that must fail)
"""

import sys

RHO = ((0, -1), (1, -1))
BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'


def rho_pow(k):
    M = ((1, 0), (0, 1))
    for _ in range(k % 3):
        M = ((M[0][0] * RHO[0][0] + M[0][1] * RHO[1][0], M[0][0] * RHO[0][1] + M[0][1] * RHO[1][1]),
             (M[1][0] * RHO[0][0] + M[1][1] * RHO[1][0], M[1][0] * RHO[0][1] + M[1][1] * RHO[1][1]))
    return M


def mul(g, h):
    (v, n), (w, m) = g, h
    M = rho_pow(n)
    return ((v[0] + M[0][0] * w[0] + M[0][1] * w[1], v[1] + M[1][0] * w[0] + M[1][1] * w[1]), n + m)


A = ((1, 0), 3)
C = ((0, 0), 2)
AINV = ((-1, 0), -3)
CINV = ((0, 0), -2)
GENS = [A, AINV, C, CINV]
D = [(1, 0), (0, 1), (-1, -1)]


def adjacent(g, h):
    return any(mul(g, s) == h for s in GENS)


def add(v, w):
    return (v[0] + w[0], v[1] + w[1])


def pt(v, eps, j):
    return (v, eps + 2 * j)


def gadget_parity(r, eps):
    return (phase_parity(r, eps) + BREAK) % 2


def phase_parity(r, eps):
    """Parity of j such that {y(j), y(j+1)} lies in R^(r) on a column of type eps."""
    for j in range(2):
        if (eps + 2 * j - r) % 4 in (0, 1):
            return j
    raise AssertionError


def rung(par, j):
    return j + 1 if (j - par) % 2 == 0 else j - 1


def transition_system(r_lo, r_hi, v):
    """Columns, positions and gadget for the pair based at v.  Returns (active columns, bridge or None, holes)."""
    dr = (r_hi - r_lo) % 4
    if dr == 2:
        if r_lo % 2 == 1:
            k0, k1 = (v, 0), (add(v, D[0]), 1)
            par = gadget_parity(r_lo, 0)
            s = next(s for s in range(0, 60) if s % 3 == 0 and s % 2 == par)
            return [k0, k1], None, [((k0, s), (k1, s + 1))]
        k0, k1 = (v, 1), (add(v, D[0]), 0)
        par = gadget_parity(r_lo, 1)
        s = next(s for s in range(0, 60) if s % 3 == 1 and s % 2 == par)
        return [k0, k1], None, [((k0, s), (k1, s + 2))]
    m = r_lo if dr == 1 else r_hi
    eA = m % 2
    eP = 1 - eA
    piP = phase_parity(m, eP)
    assert piP == phase_parity(m + 1, eP)
    if eA == 0:
        k0, k1, br = (v, 0), (add(add(v, D[0]), D[1]), 0), (add(v, D[0]), 1)
        p0 = gadget_parity(r_lo, 0)
        s = next(s for s in range(0, 60) if s % 3 == 0 and s % 2 == p0)
        tau = (p0 - piP) % 2
        t = s if tau == 0 else s + 6
        return [k0, k1], (br, piP), [((k0, s), (br, s + 1)), ((br, t), (k1, t + 2))]
    k0, k1, br = (v, 1), (add(add(v, D[0]), D[1]), 1), (add(v, D[0]), 0)
    p1 = gadget_parity(r_lo, 1)
    s = next(s for s in range(0, 60) if s % 3 == 1 and s % 2 == p1)
    tau = (p1 - piP) % 2
    t = s + 1 if tau == 1 else s + 7
    return [k0, k1], (br, piP), [((k0, s), (br, s + 2)), ((br, t), (k1, t + 1))]


def check(r_lo, r_hi, v, J=40):
    act, bridge, edges = transition_system(r_lo, r_hi, v)
    M = {}
    holes = {}
    for (ka, ja), (kb, jb) in edges:
        ga, gb = pt(ka[0], ka[1], ja), pt(kb[0], kb[1], jb)
        assert adjacent(ga, gb), ('not an edge', ga, gb)
        holes[ga], holes[gb] = gb, ga
    for (w, eps) in act:
        hs = [j for (k, j) in [e[0] for e in edges] + [e[1] for e in edges] if k == (w, eps)]
        assert len(hs) == 1
        s = hs[0]
        plo, phi = phase_parity(r_lo, eps), phase_parity(r_hi, eps)
        assert plo != phi
        for j in range(-J, J + 1):
            g = pt(w, eps, j)
            if j == s:
                M[g] = holes[g]
            else:
                M[g] = pt(w, eps, rung(plo if j < s else phi, j))
    if bridge is not None:
        (w, eps), piP = bridge
        assert phase_parity(r_lo, eps) == phase_parity(r_hi, eps) == piP
        hs = sorted(j for (k, j) in [e[0] for e in edges] + [e[1] for e in edges] if k == (w, eps))
        assert len(hs) == 2
        t1, t2 = hs
        for j in range(-J, J + 1):
            g = pt(w, eps, j)
            if j in (t1, t2):
                M[g] = holes[g]
            else:
                M[g] = pt(w, eps, rung(1 - piP if t1 < j < t2 else piP, j))
    bad = 0
    for g, h in M.items():
        j = (g[1] - (g[1] % 2)) // 2
        if abs(j) > J - 3:
            continue
        if not adjacent(g, h) or M.get(h) != g:
            bad += 1
    for (w, eps) in act:
        for j in (-J + 4, -J + 6):
            g = pt(w, eps, j)
            bad += M[g] != pt(w, eps, rung(phase_parity(r_lo, eps), j))
        for j in (J - 6, J - 4):
            g = pt(w, eps, j)
            bad += M[g] != pt(w, eps, rung(phase_parity(r_hi, eps), j))
    return bad, act, bridge


def main():
    total = 0
    for r_lo in range(4):
        for r_hi in range(4):
            if r_lo == r_hi:
                continue
            pair_bad = 0
            for v in [(0, 0), (2, 0), (0, 2), (3, -5), (-4, 7)]:
                bad, act, bridge = check(r_lo, r_hi, v)
                pair_bad += bad
            total += pair_bad
            act_types = sorted(e for (_, e) in act)
            print('r_lo=%d r_hi=%d active types=%s bridge=%s bad=%d' % (
                r_lo, r_hi, act_types, None if bridge is None else bridge[0][1], pair_bad))
    for r in range(4):
        for r2 in range(4):
            dr = (r2 - r) % 4
            diff = [phase_parity(r, e) != phase_parity(r2, e) for e in (0, 1)]
            if dr == 0:
                assert diff == [False, False]
            elif dr == 2:
                assert diff == [True, True]
            else:
                m = r if dr == 1 else r2
                assert diff == [m % 2 == 0, m % 2 == 1]
    print('TOTAL bad = %d' % total)


if __name__ == '__main__':
    main()
