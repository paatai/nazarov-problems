#!/usr/bin/env python3
"""Paper audit 1: slab ratios R_p/sqrt(n+2) of Section 7.1 recomputed with Gauss-Legendre quadrature in L = -log t
(audit1_checks.slab_ratio), against the trapezoid values quoted in the paper.  Output: slab_quadrature_check.txt."""
import importlib.util, math, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("a", os.path.join(HERE, "audit1_checks.py"))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
paper = {10: (2.2115, 1.4063, 0.8377), 100: (2.2242, 1.4054, 0.8226), 800: (2.2264, 1.4059, 0.8211)}
out = []
t0 = time.time()
for n, ref in paper.items():
    got = [A.slab_ratio(p, n) / math.sqrt(n + 2) for p in (1.5, 2, 4)]
    line = (f"n={n}: R_p/sqrt(n+2) at p=1.5,2,4 = " + ", ".join(f"{g:.4f}" for g in got)
            + f"   paper " + ", ".join(f"{r}" for r in ref)
            + "   rel. diff " + ", ".join(f"{(r - g) / g:+.1e}" for g, r in zip(got, ref)))
    print(line, flush=True); out.append(line)
out.append("C(p) = 2.2278, 1.4065, 0.8186 (audit1_checks.txt [4])")
out.append(f"time {time.time() - t0:.0f} s")
open(os.path.join(HERE, "slab_quadrature_check.txt"), "w").write("\n".join(out) + "\n")


def slab_ratio_refined(p, n, Lmax=60.0, m=40):
    import numpy as np
    xg, wg = np.polynomial.legendre.leggauss(m)
    edges = [0, 1e-6, 1e-4, 1e-2, 0.1, 0.5, 1, 2, 5, 10, 20, 35, Lmax]
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        for x, w in zip(xg, wg):
            L = 0.5 * (b - a) * x + 0.5 * (a + b)
            tot += 0.5 * (b - a) * w * p * math.exp(-p * L) * A.slab_R(math.exp(-L), n)
    Aend = math.exp(-Lmax) * A.slab_R(math.exp(-Lmax), n)
    tot += p * Aend * math.exp(-(p - 1) * Lmax) / (p - 1)
    return 2 * tot


if __name__ == "__main__":
    extra = []
    for n in (1, 10, 800):
        vals = [slab_ratio_refined(p, n) / math.sqrt(n + 2) for p in (1.5, 2, 4)]
        line = f"refined quadrature (12 panels x 40 nodes), n={n}: R_p/sqrt(n+2) = " + ", ".join(f"{v:.5f}" for v in vals)
        print(line, flush=True); extra.append(line)
    open(os.path.join(HERE, "slab_quadrature_check.txt"), "a").write("\n".join(extra) + "\n")
