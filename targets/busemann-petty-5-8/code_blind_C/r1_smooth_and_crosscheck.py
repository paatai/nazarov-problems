"""R1 checks, floating point.

(1) Cross-validation of the exact polygon counter (r1_polygons_exact.py) against dense sampling (2*10^5 directions):
    dense sampling can only miss sign changes, so it must give <= the exact count, and equality in almost all cases.
(2) Smooth bodies given by support functions h(t) = c0 + sum_j (a_j cos jt + b_j sin jt) with h + h'' > 0 and h > 0
    (0 in the interior).  rho is computed from the boundary parametrization x(t) = h u(t) + h' u'(t) (polar angle
    t + atan(h'/h), radius sqrt(h^2 + h'^2)), which is a monotone reparametrization because h + h'' > 0.
    Families: generic random pairs; pairs with built-in tangencies h_N = h_M + eps*f, f = sin(p t + c)*(1 + cos(q t)),
    where f has double zeros at which h_N - h_M does not change sign; and pairs with f >= 0 (nested, touching).
Counts use a threshold tol: values with |.| <= tol are treated as 0.  Numerics are evidence, not proof.
"""
import math
import random
import sys

import numpy as np

sys.path.insert(0, ".")
from r1_polygons_exact import Polygon, counts, rand_poly, perturb, share  # noqa: E402


def cyc_changes(vals, tol):
    s = np.sign(np.where(np.abs(vals) <= tol, 0.0, vals))
    s = s[s != 0]
    if len(s) < 2:
        return 0
    return int(np.sum(s != np.roll(s, -1)))


def poly_dense(P, U):
    V = np.array(P.v, dtype=float)
    h = (U @ V.T).max(axis=1)
    Nn = np.array(P.n, dtype=float)
    Hh = np.array(P.h, dtype=float)
    d = U @ Nn.T
    with np.errstate(divide="ignore", invalid="ignore"):
        q = np.where(d > 0, Hh[None, :] / d, np.inf)
    return h, q.min(axis=1)


def crosscheck(ntests, rng):
    m = 200000
    t = np.linspace(0, 2 * np.pi, m, endpoint=False) + 1e-7
    U = np.stack([np.cos(t), np.sin(t)], axis=1)
    less, equal, more = 0, 0, 0
    for i in range(ntests):
        if i % 3 == 0:
            M, N = rand_poly(rng, 12, rng.randint(3, 12)), rand_poly(rng, 12, rng.randint(3, 12))
        elif i % 3 == 1:
            M = rand_poly(rng, 15, rng.randint(5, 14))
            N = perturb(rng, M, rng.randint(1, 4), 3)
        else:
            M = rand_poly(rng, 15, rng.randint(5, 14))
            N = share(rng, M, rng.randint(0, 4), 15)
        if not (M.ok and N.ok):
            continue
        ex = counts(M, N)
        hM, rM = poly_dense(M, U)
        hN, rN = poly_dense(N, U)
        de = (cyc_changes(hM - hN, 1e-9), cyc_changes(rM - rN, 1e-9))
        for a, b in zip(de, ex):
            if a < b:
                less += 1
            elif a == b:
                equal += 1
            else:
                more += 1
    return less, equal, more


def smooth_body(c, a, b, m):
    t = np.linspace(0, 2 * np.pi, m, endpoint=False)
    h = np.full(m, c)
    hp = np.zeros(m)
    hpp = np.zeros(m)
    for j, (aj, bj) in enumerate(zip(a, b), start=1):
        h += aj * np.cos(j * t) + bj * np.sin(j * t)
        hp += j * (-aj * np.sin(j * t) + bj * np.cos(j * t))
        hpp += -j * j * (aj * np.cos(j * t) + bj * np.sin(j * t))
    return t, h, hp, hpp


def rho_from_h(t, h, hp, phis):
    ang = t + np.arctan2(hp, h)
    r = np.sqrt(h * h + hp * hp)
    # unwrap to a monotone lift and interpolate periodically
    ang = np.unwrap(ang)
    k = np.argsort(ang)
    ang, r = ang[k], r[k]
    ang_ext = np.concatenate([ang - 2 * np.pi, ang, ang + 2 * np.pi])
    r_ext = np.concatenate([r, r, r])
    return np.interp(phis, ang_ext, r_ext)


def random_smooth(rng, J, amp, shift):
    while True:
        a = [rng.uniform(-shift, shift)] + [rng.uniform(-amp, amp) / j ** 2 for j in range(2, J + 1)]
        b = [rng.uniform(-shift, shift)] + [rng.uniform(-amp, amp) / j ** 2 for j in range(2, J + 1)]
        t, h, hp, hpp = smooth_body(1.0, a, b, 4096)
        if (h + hpp).min() > 0.05 and h.min() > 0.05:
            return a, b


def smooth_tests(ntests, rng):
    m = 1 << 16
    results = {"generic": [0, 0], "tangent": [0, 0], "nested": [0, 0]}
    hist = {}
    for i in range(ntests):
        J = rng.randint(2, 9)
        aM, bM = random_smooth(rng, J, 0.6, 0.15)
        tM, hM, hpM, hppM = smooth_body(1.0, aM, bM, m)
        kind = ["generic", "tangent", "nested"][i % 3]
        if kind == "generic":
            aN, bN = random_smooth(rng, J, 0.6, 0.15)
            tN, hN, hpN, hppN = smooth_body(1.0 + rng.uniform(-0.05, 0.05), aN, bN, m)
        else:
            p, q, c = rng.randint(1, 6), rng.randint(1, 7), rng.uniform(0, 2 * math.pi)
            eps = 0.02 / (1 + p + q) ** 2
            tt = tM
            if kind == "tangent":
                f = np.sin(p * tt + c) * (1 + np.cos(q * tt))
                fp = p * np.cos(p * tt + c) * (1 + np.cos(q * tt)) - q * np.sin(p * tt + c) * np.sin(q * tt)
                fpp = (-p * p * np.sin(p * tt + c) * (1 + np.cos(q * tt)) - 2 * p * q * np.cos(p * tt + c) * np.sin(q * tt)
                       - q * q * np.sin(p * tt + c) * np.cos(q * tt))
            else:
                f = (1 + np.cos(q * tt)) ** 2
                fp = -2 * q * (1 + np.cos(q * tt)) * np.sin(q * tt)
                fpp = 2 * q * q * np.sin(q * tt) ** 2 - 2 * q * q * (1 + np.cos(q * tt)) * np.cos(q * tt)
            hN, hpN, hppN = hM + eps * f, hpM + eps * fp, hppM + eps * fpp
            tN = tM
            if (hN + hppN).min() <= 0:
                continue
        phis = tM
        rM = rho_from_h(tM, hM, hpM, phis)
        rN = rho_from_h(tN, hN, hpN, phis)
        tol = 1e-10
        ch = cyc_changes(hM - hN, tol)
        cr = cyc_changes(rM - rN, tol)
        results[kind][0] += 1
        results[kind][1] += int(ch == cr)
        hist[(kind, ch, cr)] = hist.get((kind, ch, cr), 0) + 1
    return results, hist


if __name__ == "__main__":
    rng = random.Random(2026)
    less, equal, more = crosscheck(300, rng)
    print("cross-check dense sampling vs exact counts (dense<exact, equal, dense>exact):", less, equal, more)
    res, hist = smooth_tests(900, rng)
    print("smooth tests {kind: [tests, equal counts]}:", res)
    for key in sorted(hist):
        print("  ", key, hist[key])
