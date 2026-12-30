# Curated by Paata Ivanisvili
"""Numerical table (NOT rigorous) of the arcs I_s = [q_s, r_s] for labels s of level <= 2 in the gaps i = 0,1,2,3.
The end points come from arcs.py: the gap between two neighbouring arcs is refined to depth n; the innermost gaps are treated as
suspension bridges between two points.  The columns 'change' compare depth n with depth n-1.
Also printed: L at the ends, the total length of the arcs in every gap, and the largest length of an arc of level n times 8^n / T_i.
Usage: python3 arc_table.py [depth]
"""
import sys, time
from fractions import Fraction as Fr
from arcs import *

def table(depth, imax):
    t = Tree(imax=imax + 1)
    for i in range(imax):
        t.refine(Fr(i), Fr(i + 1), depth)
    return t

def main():
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    t0 = time.time(); imax = 4
    A = table(depth - 1, imax); B = table(depth, imax)
    print("depth %d (%.0f s); log c = %s" % (depth, time.time() - t0, B.logc.str(20, radius=False)))
    print("%-5s %-18s %-18s %-10s %-9s %-9s %-14s %-14s" % ("s", "q_s", "r_s", "length", "change q", "change r", "logc-L(q_s)", "logc-L(r_s)"))
    for s in sorted(B.arcs):
        if s == 0 or s.denominator > 4 or s > imax: continue
        a, b = A.arcs[s], B.arcs[s]
        if not hasattr(b, 'q'): continue
        hasr = hasattr(b, 'r')
        q, r = b.q, (b.r if hasr else None)
        print("%-5s %-18s %-18s %-10s %-9s %-9s %-14s %-14s" % (s, q.str(14, radius=False), r.str(14, radius=False) if hasr else "-", "%.3e" % float(r - q) if hasr else "-",
              "%.0e" % abs(float(q - a.q)), "%.0e" % abs(float(r - a.r)) if hasr else "-", "%.10f" % float(B.logc - b.L(q)), "%.10f" % float(B.logc - b.L(r)) if hasr else "-"))
    print("log c - L(1+) = %.12f" % float(B.logc - B.ends[(Fr(0), Fr(1, 2 ** depth))][2]))
    for i in range(imax):
        T = float(S3 - B.a[i]); lq = float(B.arcs[Fr(i + 1)].q - (B.arcs[Fr(i)].r))
        inner = [(s, v) for s, v in B.arcs.items() if i < s < i + 1]
        tot = sum(float(v.r - v.q) for s, v in inner)
        lev = {}
        for s, v in inner:
            n = s.denominator.bit_length() - 1
            lev[n] = max(lev.get(n, 0), float(v.r - v.q) * 8 ** n / T)
        print("gap %d: length %.8f, arcs of level <= %d cover %.3e (fraction %.4f); max length*8^n/T: %s" % (i, lq, depth, tot, tot / lq, " ".join("%.3f" % lev[n] for n in sorted(lev))))

if __name__ == "__main__":
    main()
