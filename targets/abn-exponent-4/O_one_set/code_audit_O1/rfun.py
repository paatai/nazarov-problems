# Curated by Paata Ivanisvili
# Own implementation of the function R(Delta,q,gamma) of one_set.md and of the bounds B_j of Theorem 19.
import numpy as np
def Rfun(D, q, g, n=60, full=False):
    H = D+2*q; A = H+2*g; best = 1+H/(2*g); arg = None
    lo, hi = np.log((A-D)*1e-6), np.log(A-D); l0, l1 = 0., 9.
    for lev in range(5):
        c = D+np.exp(np.linspace(lo, hi, n)); c = np.minimum(c, A)[:, None]; fac = np.exp(np.linspace(l0, l1, n))[None, :]; Lam = np.maximum(4/c, 4/np.pi/np.sqrt(np.maximum(c*c-D*D, 1e-300)))*fac
        s = 4/(np.pi*Lam*c); u = np.sqrt(np.maximum(1-s*s, 0)); PZ = np.maximum(2/np.pi*np.arcsin(np.minimum(s, 1))-Lam*(A-c*u)/2, 0); Pi = 2/np.pi*np.arccos(np.minimum(D/c, 1))-Lam*q; r = np.where(Pi > PZ, (1-PZ)/np.where(Pi > PZ, Pi-PZ, 1), np.inf); i, j = np.unravel_index(np.argmin(r), r.shape)
        if r[i, j] < best: best = float(r[i, j]); arg = (float(c[i, 0]), float(Lam[i, j]))
        dc, dl = (hi-lo)/n*2, (l1-l0)/n*2; cc = np.log(max(c[i, 0]-D, 1e-300)); ll = l0+(l1-l0)*j/(n-1); lo, hi = cc-dc, min(cc+dc, np.log(A-D)); l0, l1 = max(ll-dl, 0), ll+dl
    return (best, arg) if full else best
R0 = lambda h: np.pi/(2*np.arccos(1/(1+h)))
def gfun(Q):                                        # Q = components; returns lengths sorted, g(tau) as list of (upper tau, g) on (0,s2)
    P = sorted(Q); L = sorted(((b-a) for a, b in P), reverse=True); out = []; lev = sorted(set(L[1:])); 
    for t in lev: E = [p for p in P if p[1]-p[0] >= t-1e-13]; out.append((t, min(E[i+1][0]-E[i][1] for i in range(len(E)-1))))
    return L, out
def B(Q, m=40):                                     # B_j for all j >= 2 (upper Riemann sums), and the bound (15.2) for comparison
    L, g = gfun(Q); D = L[0]-L[1]; s2 = L[1]; res = {}; tot = tot2 = 0; lo = 0; vals = []
    for t, gg in g:
        e = np.linspace(lo, t, m+1); f = [Rfun(D, s2-x, gg+x) for x in e[:-1]]; tot += sum(f)*(t-lo)/m/2; tot2 += sum(1+(D+2*(s2-x))/(2*(gg+x)) for x in e[:-1])*(t-lo)/m/2; vals.append((t, tot, tot2)); lo = t
    for j in range(1, len(L)): res[j+1] = [v[1:] for v in vals if abs(v[0]-L[j]) < 1e-12][0]
    return L, res
if __name__ == '__main__':
    for h in (.01, .1, .5, 2.): print(f'q=0, h=2 gamma/H={h}: R = {Rfun(1., 0., h/2):.5f}, R(h) = {R0(h):.5f}, 1+1/h = {1+1/h:.3f}')
    for q in (.01, .05, .2, .5): print(f'Delta=1, q={q}: ', [(g, round(Rfun(1., q, g), 4), round(1+(1+2*q)/(2*g), 3)) for g in (.02, .1, .3, 1.)])
    w = (2/np.pi)*np.arctan(np.sqrt(.3/1.3)); print('(22.4):', [2/np.pi*np.arctan(np.sqrt(g/(1+g)))*R0(2*g) for g in (.001, .1, 1, 10)]); r = [Rfun(1-.2, .2-x, .1+x) for x in np.linspace(0, .19, 20)]; print('monotone in tau:', all(np.diff(r) <= 1e-9))
