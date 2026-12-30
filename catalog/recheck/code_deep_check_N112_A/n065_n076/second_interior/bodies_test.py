# Curated by Paata Ivanisvili
"""sanity test (Monte Carlo, floats) of constants of the interior position on l_p balls, n=72: by symmetry F=Id, S=Id.  mu-means: E_mu phi(X)=E[|x|^-1 phi(sqrt n x/|x|)]/E|x|^-1 for the law ~exp(-|x|_p^p) (gauge law with Gamma radius)."""
import numpy as np, math, sys
from scipy.special import gammaln
from consts import *
import slices2 as s2, tails2 as t2
n = 72; rng = np.random.default_rng(5); fl = s2.Flow(n)
def gegen(k, x):          # zonal polynomials P_0..P_k in dimension n, P_j(1)=1
    P = [np.ones_like(x), x]
    for j in range(1, k): P.append(((2*j+n-2)*x*P[j]-j*P[j-1])/(j+n-2))
    return P
for p in (1., 1.3, 1.6, 3., 8.):
    # |K| of the unit l_p ball, second moment of the uniform law, a(K)
    lv = n*(math.log(2)+gammaln(1+1/p))-gammaln(1+n/p); m2 = math.exp(gammaln(3/p)-gammaln(1/p)+gammaln(n/p+1)-gammaln((n+2)/p+1))*n/p*0+0
    N = 400000; g = rng.gamma(1/p, 1, (N, n))**(1/p)*rng.choice([-1, 1], (N, n)); nr = (np.abs(g)**p).sum(1)**(1/p); u = g/nr[:, None]          # u on the boundary, cone measure
    rho2 = (u*u).sum(1); ln_kap = n/2*math.log(math.pi)-gammaln(n/2+1); logA = lv-ln_kap; var = (n/(n+2))*(rho2.mean()/n); a = n/2*math.log((n+2)*var)-logA
    w = 1/np.sqrt(rho2); w = w/w.mean(); th = u/np.sqrt(rho2)[:, None]; X = th*math.sqrt(n)          # mu: weight t^{n-1} relative to cone measure t^n
    if a > 11.9: print(p, 'a=%.3f too large' % a); continue
    P = max(a, .01)*1.0001; E = entry(n, arb(P)); sb = s2.slices(n, arb(P), E, fl); A = sb['A']; T, om = t2.tails(n, E)
    t = np.sqrt(rho2)*math.exp(-logA/n)*math.exp(-a/n); b = 1/(w*t).mean(); sig = lambda f: (w*f).mean()
    out = ['a=%.4f' % a, 'b %.5f<=%.5f' % (b, float(E['b'])), 'E V %.5f<=%.5f' % (sig(t*(t*t-1)**2), float(E['Vt'])), 'tmax %.3f<=%.3f' % (t.max(), float(E['tm']))]
    P2 = sig(((X[:, 0]**2-X[:, 1]**2)/math.sqrt(2))**2); out.append('A2 %.3f<=%.3f' % (P2, float(A[4][2])))
    x = th[:, 0]; Z = gegen(12, x)
    for k in (4, 6, 8):
        # Pi=STF(e1^k)/|.|: Pi[X^k]=c P_k(theta_1), <(Pi[X^k])^2>=n^k k!/d_k; <P_k^2>=1/dim H_k
        dim = (2*k+n-2)/(n-2)*math.comb(k+n-3, n-3); d = math.prod(n+2*i for i in range(k)); v = n**k*math.factorial(k)/d*dim*np.mean([sig(gegen(k, th[:, i])[k]**2) for i in range(8)]); out.append('A_%d %.4g<=%.4g' % (k, v, float(A[k][k])))
    # |T_4|: T_4 is parallel to STF(sum e_i^4)
    s4 = (X**4).sum(1)-6*n*n/(n+4)+3*n**3/((n+2)*(n+4)); # STF part: sum x_i^4 -6|x|^2 |x|^2/(n+4)+3 n|x|^4/((n+2)(n+4)) with |x|^2=n
    nrm = math.sqrt(sum([n*(1-1)])+0) if False else None
    d4 = n*(n+2)*(n+4)*(n+6); Y = rng.normal(size=(200000, n)); Y *= math.sqrt(n)/np.linalg.norm(Y, axis=1)[:, None]; q4 = lambda X: (X**4).sum(1)-6*n*n/(n+4)+3*n**3/((n+2)*(n+4)); no = math.sqrt((q4(Y)**2).mean()*d4/(24*n**4)); T4 = sig(q4(X))/no; out.append('|T4| %.3f<=%.3f' % (T4, float(sb['T4']))); out.append('e4 %.4g<=%.4g' % (T4**2/a, float(sb['e'][4])))
    # tails: E_mu|F_k+p| for the direction e_1: T_k>=C_k E|..| ; compare with the bound
    for k in (8, 14):
        Ck = (n-4)*(n-6)*k*k*math.comb(k, k//2)/2**k; m, c, l0, l1 = t2.kernels(n, k)[0]; s = x*x; F = s**(k//2)*(1-.75*s)/(1-s)**2.5+sum(float(ci.p)/float(ci.q)*(n*s)**i for i, ci in enumerate(c))/n**(k//2); out.append('T_%d %.4g<=%.4g' % (k, Ck*sig(np.abs(F)), float(T[k])))
    print('p=%.1f' % p, '; '.join(out), flush=True)
