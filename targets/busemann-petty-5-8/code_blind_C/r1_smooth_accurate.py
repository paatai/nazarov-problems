"""R1 on smooth bodies with tangencies, with an accurate radial function.

Same families as r1_smooth_and_crosscheck.py, but rho(phi) is computed by solving phi = t + atan2(h'(t), h(t)) for t with
Newton's method on the analytic support function (d phi/dt = h (h + h'') / (h^2 + h'^2) > 0), then rho = sqrt(h^2 + h'^2).
Residuals of the inversion are ~1e-15.  The support-function difference is analytic.  A sign is counted only if
|value| > tol; we report the counts for tol in {1e-13, 1e-11} and, for any mismatch, the smallest |value| among the samples
that produce the extra sign changes.
"""
import math
import random

import numpy as np


class Smooth:
    def __init__(self, c, a, b, eps=0.0, p=0, q=0, cph=0.0, kind="none"):
        self.c, self.a, self.b = c, list(a), list(b)
        self.eps, self.p, self.q, self.cph, self.kind = eps, p, q, cph, kind

    def h_all(self, t):
        h = np.full_like(t, self.c)
        hp = np.zeros_like(t)
        hpp = np.zeros_like(t)
        for j, (aj, bj) in enumerate(zip(self.a, self.b), start=1):
            cj, sj = np.cos(j * t), np.sin(j * t)
            h += aj * cj + bj * sj
            hp += j * (-aj * sj + bj * cj)
            hpp += -j * j * (aj * cj + bj * sj)
        if self.kind != "none":
            p, q, c, e = self.p, self.q, self.cph, self.eps
            if self.kind == "tangent":
                f = np.sin(p * t + c) * (1 + np.cos(q * t))
                fp = p * np.cos(p * t + c) * (1 + np.cos(q * t)) - q * np.sin(p * t + c) * np.sin(q * t)
                fpp = (-p * p * np.sin(p * t + c) * (1 + np.cos(q * t)) - 2 * p * q * np.cos(p * t + c) * np.sin(q * t)
                       - q * q * np.sin(p * t + c) * np.cos(q * t))
            else:
                f = (1 + np.cos(q * t)) ** 2
                fp = -2 * q * (1 + np.cos(q * t)) * np.sin(q * t)
                fpp = 2 * q * q * np.sin(q * t) ** 2 - 2 * q * q * (1 + np.cos(q * t)) * np.cos(q * t)
            h, hp, hpp = h + e * f, hp + e * fp, hpp + e * fpp
        return h, hp, hpp

    def rho(self, phis, mgrid=1 << 14):
        tg = np.linspace(0, 2 * np.pi, mgrid, endpoint=False)
        h, hp, _ = self.h_all(tg)
        ang = np.unwrap(tg + np.arctan2(hp, h))
        # ang is increasing; extend periodically and invert by interpolation for the initial guess
        ang_ext = np.concatenate([ang - 2 * np.pi, ang, ang + 2 * np.pi])
        tg_ext = np.concatenate([tg - 2 * np.pi, tg, tg + 2 * np.pi])
        # reduce phis to the range of the lift
        base = ang[0]
        ph = base + np.mod(phis - base, 2 * np.pi)
        t = np.interp(ph, ang_ext, tg_ext)
        for _ in range(8):
            h, hp, hpp = self.h_all(t)
            F = t + np.arctan2(hp, h) - ph
            # bring F to (-pi, pi]
            F = np.mod(F + np.pi, 2 * np.pi) - np.pi
            dF = h * (h + hpp) / (h * h + hp * hp)
            t = t - F / dF
        h, hp, hpp = self.h_all(t)
        res = np.abs(np.mod(t + np.arctan2(hp, h) - ph + np.pi, 2 * np.pi) - np.pi).max()
        return np.sqrt(h * h + hp * hp), res


def cyc(vals, tol):
    s = np.sign(np.where(np.abs(vals) <= tol, 0.0, vals))
    s = s[s != 0]
    if len(s) < 2:
        return 0
    return int(np.sum(s != np.roll(s, -1)))


def random_coeffs(rng, J, amp, shift):
    while True:
        a = [rng.uniform(-shift, shift)] + [rng.uniform(-amp, amp) / j ** 2 for j in range(2, J + 1)]
        b = [rng.uniform(-shift, shift)] + [rng.uniform(-amp, amp) / j ** 2 for j in range(2, J + 1)]
        S = Smooth(1.0, a, b)
        t = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
        h, hp, hpp = S.h_all(t)
        if (h + hpp).min() > 0.05 and h.min() > 0.05:
            return a, b


def main(ntests=900, seed=2026, m=1 << 15):
    rng = random.Random(seed)
    phis = np.linspace(0, 2 * np.pi, m, endpoint=False) + 1e-9
    summary = {}
    worst_res = 0.0
    mismatches = []
    for i in range(ntests):
        J = rng.randint(2, 9)
        aM, bM = random_coeffs(rng, J, 0.6, 0.15)
        M = Smooth(1.0, aM, bM)
        kind = ["generic", "tangent", "nested"][i % 3]
        if kind == "generic":
            aN, bN = random_coeffs(rng, J, 0.6, 0.15)
            N = Smooth(1.0 + rng.uniform(-0.05, 0.05), aN, bN)
        else:
            p, q, c = rng.randint(1, 6), rng.randint(1, 7), rng.uniform(0, 2 * math.pi)
            eps = 0.02 / (1 + p + q) ** 2
            N = Smooth(1.0, aM, bM, eps, p, q, c, kind)
            tt = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
            h, hp, hpp = N.h_all(tt)
            if (h + hpp).min() <= 0:
                continue
        hM, _, _ = M.h_all(phis)
        hN, _, _ = N.h_all(phis)
        rM, r1 = M.rho(phis)
        rN, r2 = N.rho(phis)
        worst_res = max(worst_res, r1, r2)
        out = []
        for tol in (1e-13, 1e-11):
            out.append((cyc(hM - hN, tol), cyc(rM - rN, tol)))
        key = (kind,) + out[-1]
        summary[key] = summary.get(key, 0) + 1
        if any(a != b for a, b in out):
            d = rM - rN
            mismatches.append((i, kind, out, float(np.min(np.abs(d[np.abs(d) > 1e-13]))) if np.any(np.abs(d) > 1e-13) else 0.0))
    print("max Newton residual (radians):", worst_res)
    print("summary {(kind, S-(h), S-(rho)) at tol 1e-11: count}:")
    for k in sorted(summary):
        print("  ", k, summary[k])
    print("mismatches:", len(mismatches))
    for mm in mismatches[:10]:
        print("  ", mm)


if __name__ == "__main__":
    main()
