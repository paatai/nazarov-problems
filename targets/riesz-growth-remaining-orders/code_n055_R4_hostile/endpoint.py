# Curated by Paata Ivanisvili
# End point gam = s-1 (field |x|^{1-s}x of [R2, Theorem Q]): sign of the form per ring, normalized by the self term: 1 + 2 sum_{n>=1} k(nL)/k(0), infinite comb of rings (positive measure),
# and a finite comb of J rings: J + 2 sum_{n=1}^{J-1} (J-n) k(nL)/k(0).
import numpy as np
from positive_measures import th, dth
def k(d, s, al, t):
    g = s-1; lw = (d-3)*np.log(np.sin(th))+np.log(dth); one = np.sin(al)**2*2*np.sin(th/2)**2; c = 1-one; t = np.atleast_1d(t)[:, None]; D = 4*np.sinh(t/2)**2+2*one; q = (1-s)/2*np.log(D)+lw; q = q-q[0].max()
    ch = lambda a: 0.5*(np.exp(a*t/2+q)+np.exp(-a*t/2+q)); r = ((2*ch(g-2)-2*c*ch(g))/D).sum(1); return r/r[0]
if __name__ == '__main__':
    for d in (20, 30, 34, 36, 40, 60, 100):
        best = min((1+2*k(d, s, al, np.arange(0, 40/L)*L)[1:].sum(), s, al, L) for s in (d/2, d/2+1, .65*d) for al in np.linspace(.3, np.pi/2, 26) for L in np.linspace(.1, 2.5, 49))
        v = k(d, best[1], best[2], np.arange(0, 40/best[3])*best[3]); fin = []
        for J in (10, 100, 1000): n = np.arange(1, min(J, len(v))); fin.append((J+2*((J-n)*v[n]).sum())/J)
        print('d = %3d: min over s, angle, L of 1+2 sum k(nL)/k(0) = %+.4f at s = %.1f, angle %.2f, L = %.2f; finite combs J = 10, 100, 1000: %s' % (d, *best, ' '.join('%+.4f' % x for x in fin)), flush=True)
