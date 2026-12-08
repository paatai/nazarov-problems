"""Audit B, test 4: the wall Pi_60 (configurations symmetric under g(w) = omega conj(w)), Proposition 10.1(c).
c = (w_c, rho) in upper half-space coordinates with w_c = t e^{i pi/3}, t^2 + rho^2 > 1 (the side x3 > 0).
For every grid point with five critical points: positions of m', s', m0 on the ray at 60 degrees and endpoints of
delta(s') ({1, omega}: theta; {omega^2, omega^2}: map (5)). Evidence only.
The axis t = 0 (dipoles, with the maximum at infinity) is excluded.
Usage: python3 t4_wall60.py nt nrho [tmin tmax rhomin rhomax]   (geometric grids)"""
import sys
import numpy as np
from t3_wplane import crit_w, desc_seps

E60 = np.exp(1j * np.pi / 3)


def main():
    nt = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    nr = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    lim = [float(x) for x in sys.argv[3:7]] if len(sys.argv) > 6 else [1e-2, 30.0, 5e-3, 30.0]
    ts = np.geomspace(lim[0], lim[1], nt)
    rs = np.geomspace(lim[2], lim[3], nr)
    tally, nM2, nM1, other, order_fail = {}, 0, 0, {}, 0
    box = [np.inf, 0.0, np.inf, 0.0]
    for t in ts:
        for rho in rs:
            if t * t + rho * rho <= 1.0 + 1e-9:
                continue
            wc = t * E60
            cps = crit_w(wc, rho)
            rec = [("max" if hd > 0 else "sad", complex(w)) for w, hd, _ in cps]
            if len(rec) == 3:
                nM1 += 1
                continue
            if len(rec) != 5:
                other[len(rec)] = other.get(len(rec), 0) + 1
                continue
            nM2 += 1
            box = [min(box[0], t), max(box[1], t), min(box[2], rho), max(box[3], rho)]
            on_ray = [(typ, w) for typ, w in rec if abs(np.angle(w) - np.pi / 3) < 1e-8]
            typs = [typ for typ, w in sorted(on_ray, key=lambda r: abs(r[1]))]
            mods = sorted(abs(w) for _, w in on_ray)
            if typs != ["max", "sad", "max"] or not (mods[1] < 1 < mods[2]):
                order_fail += 1
                continue
            sp = sorted(on_ray, key=lambda r: abs(r[1]))[1][1]
            ends = desc_seps(sp, [w for _, w in rec], wc, rho)
            tally[ends] = tally.get(ends, 0) + 1
    print("Pi_60 scan: grid %d x %d" % (len(ts), len(rs)))
    print("t in [%g, %g], rho in [%g, %g]" % tuple(lim))
    print("three critical points:", nM1, " five critical points:", nM2, " other counts:", other)
    print("range of the five-point set: t in [%g, %g], rho in [%g, %g]" % tuple(box))
    print("order m', s', m0 on the 60-degree ray violated:", order_fail)
    print("endpoints of delta(s'):", tally)


if __name__ == "__main__":
    main()
