"""Fast version of explore_spur (exploration only)."""
import sys
import numpy as np
from fastms import QexpPField, morse_smale
from explore_spur import spur_P

def describe(F, zeros, B=3.0, h=0.05):
    ms = morse_smale(F, B, B + 0.5, zeros=zeros, h=h, ds=0.005, nmax=4000, rz=0.01, rc=0.01)
    crit, Lp = ms["crit"], ms["Lp"]
    for z, w in zip(crit, Lp):
        print("  %s %s U=%.5f |w|=%.4f" % ("saddle" if abs(w) > 1 else "max   ", np.round(z, 4), F.U(np.array([z]))[0], abs(w)))
    for s, d, a in zip(ms["S"], ms["desc"], ms["asc"]):
        dd = [("zero" if e[0] == "z" else ("crit %s" % np.round(crit[e[1]], 3) if e[0] == "c" else e[0])) for e in d]
        aa = [("crit %s" % np.round(crit[e[1]], 3) if e[0] == "c" else e[0]) for e in a]
        print("  saddle", np.round(s, 4), "desc->", dd, "asc->", aa)
    return ms

if __name__ == "__main__":
    rm, rs, gam = map(float, sys.argv[1:4])
    pc = spur_P(rm, rs, gam)
    print("P coeffs", np.round(pc, 4))
    describe(QexpPField([0, 1], pc), [0j])
