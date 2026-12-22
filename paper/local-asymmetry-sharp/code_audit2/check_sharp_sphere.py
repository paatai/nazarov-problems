"""Independent check of the sharpness example on the round sphere at the wavelength scale (Theorem B_k of the companion paper, k = 1),
which is the 'if' part of Corollary D(ii).  Own construction of the jump function: for a = pi let
  S = erf(Z) - C   for |Im zeta| < a,     S = sgn(Im zeta) - C   for |Im zeta| > a,     Z = -2 i A sinh(zeta/2),
with C the Cauchy integral of the jump erf(Z)-sgn over the two lines Im w = +-a.  S is entire.  p(t) = i zeta S(zeta), zeta = rho t/eps, eps = tan(c/2n), rho = (log n)/2,
u = T_n[p_n] = 2 Re sum_{j<=n} p_j z^j F(-n,n+1;1+j; |z|^2/(1+|z|^2)) is a spherical harmonic of degree n with u(north pole) = 0.
Runs are limited to parameters for which the Taylor polynomial of degree <= n resolves S on |zeta| <= rho.
Prints the positivity fraction of the cap of radius c/n, times log(lambda_n)."""
import sys, time
import gmpy2
from gmpy2 import mpfr, mpc
import numpy as np
from mpmath import mp, mpf, quad, erfc as mperfc, sinh as mpsinh, mpc as MPC, pi as MPI

def coeffs(A, J, prec, rho=np.pi):
    """Taylor coefficients of S (purely imaginary, odd): returns list sig_j = Im S_j."""
    gmpy2.get_context().precision = prec
    # erf(Z)' = (2/sqrt pi) exp(-Z^2) Z',  -Z^2 = 2A^2 (cosh zeta - 1), Z' = -i A cosh(zeta/2)
    A = mpfr(A); fact = [mpfr(1)]
    for j in range(1, J+2): fact.append(fact[-1]*j)
    sh = [mpfr(0) if j % 2 == 0 else 1/fact[j] for j in range(J+1)]          # sinh
    E = [mpfr(1)]                                                            # exp(2A^2(cosh-1)): E' = 2A^2 sinh E
    odd = [j for j in range(1, J+1, 2)]
    for m in range(0, J):
        if (m+1) % 2 == 1: E.append(mpfr(0)); continue
        s = mpfr(0)
        for i in odd:
            if i > m: break
            s += sh[i]*E[m-i]
        E.append(2*A*A*s/(m+1))
    ch2 = [mpfr(0) if j % 2 else 1/(fact[j]*mpfr(2)**j) for j in range(J+1)]
    c = 2/gmpy2.sqrt(gmpy2.const_pi())*A
    out = [mpfr(0)]
    for m in range(J):
        s = mpfr(0)
        if m % 2 == 0:
            for i in range(0, m+1, 2):
                s += ch2[i]*E[m-i]
        out.append(-c*s/(m+1))                                               # Im part, (-i) factor
    # Cauchy integral C(zeta) = (1/2 pi i) int (erf Z - sgn)/(w-zeta) dw over the boundary of the strip; by the symmetries of erf Z its odd
    # Taylor coefficients are i corr_j, corr_j = -(1/pi) Re int erfc(Z(w)) w^{-j-1} dx, w = x + i pi, Z = 2A cosh(x/2) (trapezoidal rule, high precision)
    mp.prec = prec+20; h = mpf('6.28')/(J*(0.383+max(0.0, float(np.log(rho/np.pi))))+150); corr = [mpfr(0)]*(J+1); X = 0; hh = mpfr(str(h)); k = 0
    gpi = gmpy2.const_pi()
    while True:
        x = k*h; e = mperfc(2*mpf(float(A))*mp.cosh(x/2))
        if e < mpf(2)**(-prec): break
        w = mpc(hh*k, gpi); wi = 1/w; wi2 = wi*wi; pw = wi2; f = mpfr(mp.nstr(e, int(prec*0.302)+5))*(1 if k == 0 else 2)
        for j in range(1, J+1, 2): corr[j] -= f*pw.real; pw *= wi2
        k += 1
    corr = [c_*hh/gpi for c_ in corr]
    return [out[j] - mpfr(corr[j]) for j in range(J+1)]

def fraction(n, c, A, prec, J, nr, nth):
    gmpy2.get_context().precision = prec
    ln = np.log(float(n)); rho = ln/2; sig = coeffs(A, J, prec, rho); eps = np.tan(c/(2*n)); lam = float(n)*(n+1)
    pos = tot = 0; worst_out = -1e300; posin = 0
    for ir in range(nr):
        r1 = rho*np.sqrt((ir+.5)/nr)                                         # equal-area radii in the zeta plane
        zabs = eps*r1/rho; xi = zabs**2/(1+zabs**2)
        # p_j z^j = i * (i sig_{j-1}) zeta1^j = - sig_{j-1} zeta1^j;  F_{n,j}(xi) by its series (few terms: lambda_n xi ~ c^2/4)
        R = mpfr(r1); terms = []; pw = mpfr(1)
        for j in range(1, min(J+1, n)+1):
            pw *= R
            if (j-1) % 2 == 0 or sig[j-1] == 0: terms.append(None); continue
            F = mpfr(1); tk = mpfr(1); k = 0; tol = mpfr(2)**(-min(prec, 60+int(8*np.exp(rho)))); X_ = mpfr(xi)
            while abs(tk) > tol:
                tk = -tk*(n*(n+1)-k*(k+1))*X_/((k+1)*(1+j+k)); F += tk; k += 1
            terms.append(-2*sig[j-1]*pw*F)
        m = [i for i, t in enumerate(terms) if t is not None]
        for it in range(nth):
            th = (it+.5)*(np.pi/2)/nth                                       # u is even in both symmetries: quarter disc suffices
            c1 = gmpy2.cos(mpfr(th)*2); s = mpfr(0)
            # sum t_j cos(j th), j even only -> Chebyshev recurrence in 2 th
            T0, T1 = mpfr(1), c1; idx = 2
            for i in m:                                                      # i = j-1 odd -> j = 2,4,6,...
                j = i+1
                while idx < j: T0, T1 = T1, 2*c1*T1-T0; idx += 2
                s += terms[i]*T1
            inside = abs(r1*np.sin(th)) < np.pi/2
            tot += 1
            if s > 0:
                pos += 1; posin += inside
            if not inside: worst_out = max(worst_out, float(s)/r1**0)
    return pos/tot, posin/tot, worst_out, np.log(lam)

if __name__ == '__main__':
    for n, c, A, prec, J, nr, nth in [(10**3, 2.0, 1.0, 900, 500, 32, 64), (10**3, 3.5, 1.4, 1100, 900, 32, 64), (10**4, 2.0, 1.0, 1600, 1400, 24, 64)]:
        t0 = time.time(); f, fi, wo, L = fraction(n, c, A, prec, J, nr, nth)
        print(f"n={n:7d} c={c} A={A}: positive fraction {f:.4f} (all of it in the strip: {abs(f-fi)<1e-12}); max of u outside the strip {wo:.3f}; fraction*log(lambda) = {f*L:.3f}; bound 8.1  [{time.time()-t0:.0f}s]", flush=True)
