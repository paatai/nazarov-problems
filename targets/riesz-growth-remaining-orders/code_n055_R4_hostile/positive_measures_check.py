# Curated by Paata Ivanisvili
# Independent check of the negative values of positive_measures.py.  A ring at angle al has only zonal harmonics, with coefficients P_l(cos al) (Gegenbauer, P_l(1) = 1).
# For the comb of rings at radii exp(jL):  form/energy = (1/(s-1)) * sum_l sum_n w_l Re[(del-i xi_n) G_l(m+i xi_n)] / sum_l sum_n w_l Re G_l(m+i xi_n),
# xi_n = 2 pi n/L, w_l = dim_l P_l(cos al)^2.   Direct side: ratio() of positive_measures.py.
import numpy as np
from positive_measures import ratio
from scipy.special import loggamma, gammaln, eval_gegenbauer
def spectral(d, s, dl, al, L, lmax=150, nmax=600):
    lam = d/2-1; l = np.arange(lmax+1); P = eval_gegenbauer(l, lam, np.cos(al))/eval_gegenbauer(l, lam, 1.0); ldim = np.log(2*l+d-2)-np.log(d-2)+gammaln(l+d-2)-gammaln(l+1)-gammaln(d-2)
    xi = 2*np.pi*np.arange(0, nmax+1)/L; e = xi/2; mult = np.where(np.arange(nmax+1) == 0, 1, 2)
    num = den = 0.
    for i in range(lmax+1):
        a, M, N = (i+dl)/2, (s-1)/2, (d-s+1)/2
        G = np.exp(loggamma(a+M-dl+1j*e)+loggamma(a-1j*e)-loggamma(a+N-1j*e)-loggamma(a+M-dl+N+1j*e)+ldim[i])*P[i]**2
        num += (((dl-1j*xi)*G).real*mult).sum(); den += (G.real*mult).sum()
    return num/den/(s-1)
if __name__ == '__main__':
    for d, s, al, L in ((20, 10., .75, .53), (30, 15., .75, .53), (36, 18., .75, .53), (40, 20., .75, .53), (40, 21., .75, .51), (60, 30., .75, .65)):
        a = ratio(d, s, .01, al, L); b = spectral(d, s, .01, al, L)
        print('d = %d, s = %.0f, angle %.2f, L = %.2f: direct %+.6f, multipliers %+.6f' % (d, s, al, L, a, b), flush=True)
