# Curated by Paata Ivanisvili
"""Upper half of (P) for the function U of PLANAR_INTERFACE.md, Section 3:  U(rho0,x) = (bilinear interpolation of U_table in (rho0,t), t=x^2) + 0.01.
Ball arithmetic (python-flint). Theorem U(a) of PLANAR_UPPER.md: a(S) <= u(lam;rho0,x) = lam*pi - 2 rho0 log Sigma(lam,x), if Sigma > 2|x| exp(lam|x|/sqrt(1+x^2)).
Every cell [rho_i,rho_{i+1}] x [t_j,t_{j+1}] that meets the admissible set {t <= rho0^2/mu^2-1} is divided into NS x NT subcells; for each subcell one lam is chosen and
   u(lam;.) - U_bil <= delta
is proved on the subcell: the left side is affine in rho0; in t: values at the ends plus h^2/8 sup(-second derivative),
   -(d/dt)^2 (-2 rho log Sigma) <= 2 rho (Sigma_tt)^+ / Sigma,  Sigma_t = lam (1+t)^(-1/2) Shc(theta),  theta = lam^2 t/(1+t),  Shc(theta) = sum theta^n/(2n+1)!,
   Sigma_tt <= lam^3 (1+t)^(-5/2) Shc'(theta).
usage: interface_upper.py [mu]     (mu = 0.63 as in the interface, or 0.56)"""
import sys, os, numpy as np
from flint import arb, fmpq, ctx
from planar_upper import sigma, sigma0, D, best, Df, uf, PI, MST, Q
from scipy.optimize import brentq
ctx.prec = 110
HERE = os.path.dirname(os.path.abspath(__file__)); TAB = os.path.join(HERE, '..', 'code_A4', 'planar_tables.txt')
mu = sys.argv[1] if len(sys.argv) > 1 else '0.63'
L = [l.split() for l in open(TAB) if not l.startswith('#') and l.strip()]
A = lambda s: arb(fmpq(int(round(float(s) * 10 ** 7)), 10 ** 7))        # all numbers of the file have at most 7 decimals
tn = [A(s) for s in L[0]]; rn = [A(r[0]) for r in L[1:]]; U = [[A(s) for s in r[2:]] for r in L[1:]]; MU = A(mu)
for r in L[1:] + [L[0]]: assert all(abs(float(s) * 10 ** 7 - round(float(s) * 10 ** 7)) < 1e-3 for s in r)
def shcp(th):
    s = arb(0); t = arb(1)
    for n in range(16): s += (n + 1) * t / ((2 * n + 2) * (2 * n + 3)); t = t * th / ((2 * n + 2) * (2 * n + 3))
    return s + arb(0, arb('1e-15'))
def main():
    dmax = None; where = None; cells = 0; gain = 0
    NS_, NT_ = 3, 2; rows = []
    for i in range(len(rn) - 1):
        r0, r1 = rn[i], rn[i + 1]; rowmax = None
        for a in range(NS_):
            ra = r0 + (r1 - r0) * Q(a, NS_); rb = r0 + (r1 - r0) * Q(a + 1, NS_); tadm = rb * rb / (MU * MU) - 1
            if not rb > MU: continue
            for j in range(len(tn) - 1):
                for b in range(NT_):
                    ta = tn[j] + (tn[j + 1] - tn[j]) * Q(b, NT_); tb = tn[j] + (tn[j + 1] - tn[j]) * Q(b + 1, NT_)
                    if ta > tadm: continue
                    te = tb if tb < tadm else tadm; xe = te.sqrt()
                    l = best(.5 * float(ra + rb), .5 * float(ta.sqrt() + te.sqrt()))[0]
                    if Df(l, float(xe)) < 5e-4: l = brentq(lambda z: Df(z, float(xe)) - 5e-4, l, 4.)
                    lam = Q(int(np.ceil(l * 10000)), 10000); assert D(lam, xe) > 0
                    Sa, Sb = sigma(lam, ta.sqrt()), sigma(lam, tb.sqrt()); curv = 2 * lam ** 3 * shcp(lam * lam * tb / (1 + tb)) / (1 + ta) ** Q(5, 2) / Sa; v = None
                    for r in (ra, rb):
                        w = (r - r0) / (r1 - r0)
                        for t, S in ((ta, Sa), (tb, Sb)):
                            z = (t - tn[j]) / (tn[j + 1] - tn[j]); ub = (1 - w) * ((1 - z) * U[i][j] + z * U[i][j + 1]) + w * ((1 - z) * U[i + 1][j] + z * U[i + 1][j + 1])
                            f = (lam * PI - 2 * r * S.log() - ub + r * curv * (tb - ta) ** 2 / 8).upper(); v = f if v is None or arb(f) > arb(v) else v
                    cells += 1
                    if dmax is None or arb(v) > arb(dmax): dmax = v; where = (float(ra), float(ta))
                    rowmax = v if rowmax is None or arb(v) > arb(rowmax) else rowmax
        rows.append((float(r0), float(rowmax) if rowmax is not None else None))
    # the last node of the table is 1.2113637; M_* = 1.21136...: checked here
    assert rn[-1] < MST + Q(1, 10 ** 6); print("M_* - last node =", (MST - rn[-1]).str(5))
    print("mu = %s: %d subcells; proved: a(S) <= U_bil(rho0,x^2) + %s on the admissible set (largest value near rho0=%.4f, t=%.3f)" % (mu, cells, arb(dmax).str(5, radius=False), *where))
    print("largest value for each row of cells:", ' '.join('%.2f:%.4f' % r for r in rows if r[1] is not None))
    print("interface needs 0.01:", "PROVED" if arb(dmax) < Q(1, 100) else "NOT PROVED")
if __name__ == '__main__': main()
