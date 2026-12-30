# Curated by Paata Ivanisvili
"""Evidence only (no proof uses this file): Question 1.6 for fixed shapes and growing |E||Sigma|, 96 digits (needs python-flint).

The shapes are given with |E| = |Sigma| = 1.  For T = 7, 14, 21, 28, 35 the table shows, for the sets 2E and (T/2)Sigma (so |E| = 2 as in
pw_test.py; the quantity depends on this normalization), the largest value over a grid that contains the end points of
    log K(x)/(2 pi) - |Sigma| u_E(x),   K(x) = sup |f(x)|^2 / int_{R minus E} |f|^2 = <v_x, (1-A)^{-1} v_x>,  f in PW_Sigma
(notation of pw_test.py), then the slope of this value against log T between T = 21 and T = 35 (1/pi = 0.318), and the largest difference
between two computations with different numbers of quadrature nodes.
The shapes have to be fixed: if a gap of E shrinks to a point p, then u_E vanishes at p, but f hardly notices the gap; so the constant C
in the inequality of Question 1.6 must depend on E."""
import numpy as np
from flint import acb_mat, acb, arb, ctx
from pw_test import martin
ctx.dps = 96
PI = arb.pi()

def e(x): return acb(0, 2*PI*x).exp()

def excess(E, S, T, extra, step=13):
    E = [(arb(a)*2, arb(b)*2) for a, b in E]; S = [(arb(a)*T/2, arb(b)*T/2) for a, b in S]
    hull = float(E[-1][1]-E[0][0]); xi = []; q = []
    for a, b in S:
        n = int(3.3*float(b-a)*hull)+extra
        for k in range(n):
            x, w = arb.legendre_p_root(n, k, weight=True); xi.append((a+b)/2+(b-a)/2*x); q.append(((b-a)/2*w).sqrt())
    n = len(xi); two = acb(0, 2*PI)
    pa = [[e(-x*a) for x in xi] for a, b in E]; pb = [[e(-x*b) for x in xi] for a, b in E]
    M = acb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            if i == j: z = acb(sum(b-a for a, b in E))
            else:
                z = acb(0)
                for l in range(len(E)): z += pb[l][i]*pb[l][j].conjugate()-pa[l][i]*pa[l][j].conjugate()
                z = z/(two*(xi[j]-xi[i]))
            z = -q[i]*q[j]*z
            M[i, j] = 1+z if i == j else z
            if i != j: M[j, i] = z.conjugate()
    fl = [(float(a), float(b)) for a, b in E]; X = []; U = []
    for (x, u), (a, b) in zip(martin(fl), fl): X += [a]+list(x[2::step])+[b]; U += [0.]+list(u[2::step])+[0.]
    V = acb_mat(n, len(X))
    for i in range(n):
        for j, x in enumerate(X): V[i, j] = q[i]*e(-xi[i]*arb(float(x)))
    W = M.solve(V, algorithm="approx"); out = []
    for j in range(len(X)):
        k = sum((V[i, j].conjugate()*W[i, j] for i in range(n)), acb(0)).real
        out.append(float(k.log())/(2*np.pi)-T/2*U[j])
    return max(out)

SHAPES = [("one interval each (proved case)", [(-.5, .5)], [(-.5, .5)]),
          ("E .3 .7 gap .2; S .4 .6 gap .3", [(0, .3), (.5, 1.2)], [(0, .4), (.7, 1.3)]),
          ("E .5 .5 gap .02; S .45 .55 gap .05", [(0, .5), (.52, 1.02)], [(0, .45), (.5, 1.05)]),
          ("E .2 .5 .3 gaps .1 .3; S .6 .1 .3 gaps .2 .3", [(0, .2), (.3, .8), (1.1, 1.4)], [(0, .6), (.8, .9), (1.2, 1.5)]),
          ("E .4 .2 .4 gaps .1 .1; S .1 .8 .1 gaps .1 .1", [(0, .4), (.5, .7), (.8, 1.2)], [(0, .1), (.2, 1.), (1.1, 1.2)])]

def centre(S): c = (S[0][0]+S[-1][1])/2; return [(a-c, b-c) for a, b in S]

if __name__ == "__main__":
    TT = (7, 14, 21, 28, 35); print("%-46s %s" % ("T =", "  ".join("%5d" % T for T in TT)))
    for name, E, S in SHAPES:
        E, S = centre(E), centre(S); r1, r2 = ([excess(E, S, T, m) for T in TT] for m in (60, 75))
        print("%-46s %s   slope %.3f   (%.0e)" % (name, "  ".join("%.3f" % x for x in r2), (r2[4]-r2[2])/np.log(35/21), max(abs(a-b) for a, b in zip(r1, r2))), flush=True)
