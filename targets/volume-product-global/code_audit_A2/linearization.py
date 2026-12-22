# Curated by Paata Ivanisvili
"""Geometric test of the multipliers and signs used in the last step of constructor_A2.md (no harmonic analysis put in): body of revolution with h = 1 + e P_k(cos theta), P_k the zonal harmonic of degree k in R^n.
Computed directly: f_K = (h+h'')(h+h' cot)^{n-2}, the radial function from the boundary points, A_K = mean of rho^{n-1} over great subspheres.  Printed: the coefficients of P_k in (f_K - mean)/e and in (A_K^{n+1} - mean)/e
against n-1-k(k+n-2) and (n+1)(n-1) lambda_k; for k = 2 they agree (ellipsoids), for k >= 4 their quotient is the contraction factor."""
from revolution import *
from energy import radon
def P(k, n, x):
    p, c, dp, dc, ep, ec = np.ones_like(x), x.copy(), np.zeros_like(x), np.ones_like(x), np.zeros_like(x), np.zeros_like(x)
    for j in range(1, k):
        a, b = (2*j+n-2)/(j+n-2), j/(j+n-2); p, c, dp, dc, ep, ec = c, a*x*c-b*p, dc, a*(c+x*dc)-b*dp, ec, a*(2*dc+x*ec)-b*ep
    return c, dc, ec
for n in (5, 10, 20, 60):
    R = Rev(n, 8001); x = R.cs
    for k in (2, 4, 6):
        c, dc, ec = P(k, n, x); e = 1e-5; h = 1+e*c; h1 = -e*dc*R.sn; h2 = e*(ec*R.sn**2-dc*x); q = np.where(R.sn > 1e-9, -e*dc*x, -e*dc)
        f = (h+h2)*(h+q)**(n-2); X, Y = h*R.sn+h1*x, h*x-h1*R.sn; al, ro = np.arctan2(X, Y), np.hypot(X, Y); A = radon(R, lambda t: np.interp(t, al, ro)**(n-1)); N = R.E(c*c); lam = (-1)**(k//2)
        for i in range(1, k, 2): lam *= i
        for i in range(n-1, n+k-2, 2): lam /= i
        a, b = R.E(f*c)/N/e, R.E(A**(n+1)*c)/N/e; print("n=%2d k=%d: f_K %.4f (theory %d); A_K^(n+1) %.5f (theory %.5f); quotient %.5f" % (n, k, a, n-1-k*(k+n-2), b, (n+1)*(n-1)*lam, b/a))
