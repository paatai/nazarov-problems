# Curated by Paata Ivanisvili
"""Constructive check of Theorem A (N026).

Input: a random dyadic weight on a tree with N generations, a random step function phi and random multipliers |eps_J|<=1,
psi = y0 + sum eps_J (phi,h_J) h_J.  The script follows the proof and builds an explicit +-1 martingale pair on a stretched copy
of the weight (steps with constant mean of the weight are inserted, depth KWAIT per insertion), and verifies

  * every step of the new pair has |d psi| = |d phi| exactly (one of the coordinates p,q does not move),
  * midpoints are respected, every node of the new tree carries (mean, minimum) of w of some node of the old tree,
    children of a split node are the two children of the old node, children of a waiting node are copies of the node itself,
  * cost <|phi~| w~> <= cost <|phi| w> + error,   w~{psi~>=1} >= w{psi>=1} - error,  errors -> 0 geometrically in KWAIT.

Coordinates: x = value of phi, y = value of psi, p=(1-y-x)/2, q=(1-y+x)/2 ; psi>=1 <=> p+q<=0.
"""
import random, sys, math

KWAIT = 26
TOL = 1e-9


class Node:                       # node of the original tree
    __slots__ = ('w', 'm', 'ch', 'P', 'target', 'arg')


def build(depth, w, x, y, rnd, spread):
    n = Node(); n.P = ((1 - y - x) / 2, (1 - y + x) / 2); n.w = w; n.ch = None
    if depth == 0:
        n.m = w; n.target = (y >= 1); return n
    d = w * rnd.uniform(0, 0.9) * rnd.choice([-1, 1]); a = rnd.gauss(0, 1) * spread; e = rnd.uniform(-1, 1) if rnd.random() < .8 else rnd.choice([-1, 1])
    if rnd.random() < .15: a = -x if rnd.random() < .5 else a      # let phi vanish on one half sometimes
    n.ch = (build(depth - 1, w + d, x + a, y + e * a, rnd, spread * .8), build(depth - 1, w - d, x - a, y - e * a, rnd, spread * .8))
    n.m = min(n.ch[0].m, n.ch[1].m); n.target = None
    return n


def cost(n):                      # <|phi| w>, w{psi>=1}
    if n.ch is None: return abs(n.P[1] - n.P[0]) * n.w, (n.w if n.target else 0.0)
    a, b = cost(n.ch[0]), cost(n.ch[1]); return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


stats = {'nodes': 0, 'maxdev': 0.0}


def check(P, Pa, Pb):
    """+-1 step: midpoint and one coordinate fixed"""
    stats['nodes'] += 1; s = 1 + max(map(abs, P + Pa + Pb))
    dev = max(abs(P[0] - (Pa[0] + Pb[0]) / 2), abs(P[1] - (Pa[1] + Pb[1]) / 2), min(abs(Pa[0] - Pb[0]), abs(Pa[1] - Pb[1]))) / s
    stats['maxdev'] = max(stats['maxdev'], dev)
    assert dev < TOL, (P, Pa, Pb)


def inR(P): return P[0] <= 1e-13 or P[1] <= 1e-13


def scale(t, P): return (t * P[0], t * P[1])


# every plan returns (cost, w-measure of {label in target set and psi~ >= 1})
def concentrate(n, P):
    """P in R (or target ignored): move only one coordinate, phi~ = 0 except on a tiny part of the lightest leaf. cost m|x|"""
    x = P[1] - P[0]
    axis = 1 if x >= 0 else 0     # x>=0: move q only ; x<0: move p only
    return conc(n, P, axis)


def conc(n, P, axis):
    # current point P; the coordinate 'axis' moves; phi must become 0 outside a small set: other coordinate c fixed, phi=0 <=> P=(c,c)
    c = P[1 - axis]
    if n.ch is None:
        # leaf: waiting steps, one half goes to (c,c), KWAIT times
        if abs(P[axis] - c) < 1e-300: return 0.0, (n.w if (n.target and 2 * c <= 1e-12) else 0.0)
        tot, meas, prob, Z = 0.0, 0.0, 1.0, P
        for _ in range(KWAIT):
            far = 2 * Z[axis] - c; A = (c, c); Bp = (far, c) if axis == 0 else (c, far); check(Z, A, Bp)
            prob /= 2; meas += prob * (n.w if (n.target and 2 * c <= 1e-12) else 0.0); Z = Bp
        x = Z[1] - Z[0]; return prob * abs(x) * n.w, meas + prob * (n.w if (n.target and Z[0] + Z[1] <= 0) else 0.0)
    k = 0 if n.ch[0].m <= n.ch[1].m else 1                                      # child containing the minimum
    far = 2 * P[axis] - c; A = (c, c); Bp = (far, c) if axis == 0 else (c, far)
    pts = [None, None]; pts[k] = Bp; pts[1 - k] = A; check(P, pts[0], pts[1])
    a = conc(n.ch[0], pts[0], axis); b = conc(n.ch[1], pts[1], axis); return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2


def mix(n, P, R1, S1, th, planR, planS):
    """constant-weight steps on the line q=const: P = th R1 + (1-th) S1; reach R1 with prob th, S1 with prob 1-th (binary expansion)"""
    tot = meas = 0.0; prob = 1.0; Z, t = P, th
    cR = cS = None; pR = pS = 0.0
    for _ in range(KWAIT):
        if t <= 0 or t >= 1: break
        if t < .5: A, Bp, tn, who = S1, None, 2 * t, 'S'
        else: A, Bp, tn, who = R1, None, 2 * t - 1, 'R'
        Bp = (tn * R1[0] + (1 - tn) * S1[0], tn * R1[1] + (1 - tn) * S1[1]); check(Z, A, Bp); prob /= 2
        if who == 'S': pS += prob
        else: pR += prob
        Z, t = Bp, tn
    if t >= 1: pR += prob; prob = 0
    elif t <= 0: pS += prob; prob = 0
    if pR > 0: a = planR(); tot += pR * a[0]; meas += pR * a[1]
    if pS > 0: a = planS(); tot += pS * a[0]; meas += pS * a[1]
    if prob > 0: a = concentrate(n, Z); tot += prob * a[0]                       # error term of probability 2^-KWAIT, target ignored
    return tot, meas


def plan(n, rho, P=None):
    """+-1 plan at node n started at rho*P_n (homogeneity: all original positions below are multiplied by rho)"""
    P = scale(rho, n.P)
    if n.ch is None: return abs(P[1] - P[0]) * n.w, (n.w if n.target else 0.0)
    if inR(P): return concentrate(n, P)
    a, b = n.ch; Pa, Pb = scale(rho, a.P), scale(rho, b.P)
    if Pa[0] > Pb[0] or (Pa[0] == Pb[0] and Pa[1] < Pb[1]): a, b, Pa, Pb = b, a, Pb, Pa   # now p_a <= p_b, q_a >= q_b

    def split(ra, rb):                                                        # split node: children at ra*Pa, rb*Pb
        Qa, Qb = scale(ra, Pa), scale(rb, Pb); M = ((Qa[0] + Qb[0]) / 2, (Qa[1] + Qb[1]) / 2); check(M, Qa, Qb)
        u, v = plan(a, rho * ra), plan(b, rho * rb); return (u[0] + v[0]) / 2, (u[1] + v[1]) / 2
    if abs(Pa[0] - Pb[0]) < 1e-12 or abs(Pa[1] - Pb[1]) < 1e-12: return split(1.0, 1.0)
    p, q = P; Ra, Rb = inR(Pa), inR(Pb)
    if Ra and Rb:                                                             # Case 1: waiting steps p -> 0 or 2p
        tot = meas = 0.0; prob = 1.0; Z = P
        c = concentrate(n, (0.0, q))
        for _ in range(KWAIT):
            check(Z, (0.0, q), (2 * Z[0], q)); prob /= 2; tot += prob * c[0]; meas += prob * c[1]; Z = (2 * Z[0], q)
        return tot + prob * concentrate(n, Z)[0], meas
    if Ra and not Rb:                                                         # Case 2, p_a <= 0
        th = Pb[1] / q; R1 = (q * (Pa[0] / Pa[1] + Pb[0] / Pb[1]) / 2, q); S1 = scale(q / Pa[1], Pa)
        return mix(n, P, R1, S1, th, lambda: split(q / Pa[1], q / Pb[1]), lambda: concentrate(n, S1))
    if Rb and not Ra:                                                         # mirror image: q_b <= 0; work on the line p=const
        th = Pa[0] / p; R1 = (p, p * (Pa[1] / Pa[0] + Pb[1] / Pb[0]) / 2); S1 = scale(p / Pb[0], Pb)
        return mix(n, P, R1, S1, th, lambda: split(p / Pa[0], p / Pb[0]), lambda: concentrate(n, S1))
    u, v = Pb[0] / Pa[0], Pa[1] / Pb[1]                                       # Case 3
    al = Pa[1] * (u - 1) / (u * v - 1); be = Pa[0] * u * (v - 1) / (u * v - 1)
    qS = (Pa[1] / Pa[0] + Pb[1] / Pb[0]) / 2; R1 = (q * (Pa[0] / Pa[1] + Pb[0] / Pb[1]) / 2, q); S1 = (q / qS, q); th = al / q
    assert abs(al + be * qS - q) < 1e-9 * (1 + q) and -1e-12 <= th <= 1 + 1e-12
    return mix(n, P, R1, S1, th, lambda: split(q / Pa[1], q / Pb[1]), lambda: split(q / qS / Pa[0], q / qS / Pb[0]))


if __name__ == '__main__':
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    worst_c = worst_m = -1e9; nontriv = 0; used = 0
    for s in range(runs):
        rnd = random.Random(s); depth = rnd.choice([1, 2, 3]); y0 = rnd.uniform(-.5, .9); x0 = rnd.gauss(0, .5)
        t = build(depth, 1.0, x0, y0, rnd, .9); c, T = cost(t); cc, TT = plan(t, 1.0)
        if T > 0: nontriv += 1
        worst_c = max(worst_c, (cc - c) / (1 + c)); worst_m = max(worst_m, T - TT)
    print('runs %d (with nonempty level set: %d), +-1 steps checked: %d, largest relative deviation of a step: %.1e' % (runs, nontriv, stats['nodes'], stats['maxdev']))
    print('max over runs of (cost of +-1 plan - cost of eps-plan)/(1+cost) = %.3e' % worst_c)
    print('max over runs of w{psi>=1} - w~{psi~>=1}                     = %.3e' % worst_m)
    assert worst_c < 1e-5 and worst_m < 1e-5
    print('OK')
