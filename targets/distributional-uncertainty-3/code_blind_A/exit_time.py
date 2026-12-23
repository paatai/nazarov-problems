# Curated by Paata Ivanisvili
# Blind reconstruction A (N131): test of (1.2) without killing: sup h_G <= |G|/2, h_G = mean exit time of the Cauchy process from G, |D| h_G = 1 on G, h_G = 0 outside.
# Two independent methods for G = union of n intervals (al_k, be_k):
#  (I)  h_G(x) = | int_{al_k}^x P/sqrt|R| dt |, R = prod (t-al)(t-be), P monic of degree n with int_{al_k}^{be_k} P/sqrt|R| dt = 0 for EVERY component of G.
#       (checks.py, item 3, used the integrals over the gaps instead; that condition is wrong, h would not vanish outside G.)
#  (II) collocation: h = sum_k sqrt(1-t^2) sum_m a_km U_m(t) on each component, |D| applied exactly on the own component, by quadrature on the others.
import numpy as np
rng = np.random.default_rng(5); print('Curated by Paata Ivanisvili\n')
def methodI(al, be, m=400):
    n = len(al); th = (np.arange(m)+.5)*np.pi/m
    def others(t, k):
        p = np.ones_like(t)
        for j in range(n):
            if j != k: p = p*np.abs((t-al[j])*(t-be[j]))
        return np.sqrt(p)
    sgn = lambda t, k: (-1.)**(n-1-k)   # sign of the real factor does not matter for the vanishing condition on one component
    M = np.zeros((n, n)); r = np.zeros(n); s = (al+be).mean()/2+0*al[0]
    for k in range(n):
        c, d = (al[k]+be[k])/2, (be[k]-al[k])/2; t = c+d*np.cos(th); w = np.pi/m/others(t, k)   # dt/sqrt((t-al)(be-t)) = d(theta)
        for j in range(n): M[k, j] = np.sum(w*(t-s)**j)
        r[k] = -np.sum(w*(t-s)**n)
    p = np.linalg.solve(M, r); best = 0; vals = []
    for k in range(n):
        c, d = (al[k]+be[k])/2, (be[k]-al[k])/2; t = c+d*np.cos(th); P = (t-s)**n+sum(p[j]*(t-s)**j for j in range(n)); g = np.cumsum(P/others(t, k))*np.pi/m
        vals.append((t, np.abs(g))); best = max(best, np.abs(g).max())
    # coefficient of 1/z in P/sqrt(R) at infinity must vanish: p_{n-1} + sum(endpoints - s)/2
    return best, abs(p[n-1]+np.sum(al-s)/2+np.sum(be-s)/2), max(abs(v[1][-1]) for v in vals)
def methodII(al, be, m=40, Nq=400):
    n = len(al); tc = np.cos((np.arange(m)+1)*np.pi/(m+1)); th = (np.arange(Nq)+.5)*np.pi/Nq; A = np.zeros((n*m, n*m))
    U = lambda t: np.array([np.sin((j+1)*np.arccos(t))/np.sin(np.arccos(t)) for j in range(m)])
    for k in range(n):
        ck, dk = (al[k]+be[k])/2, (be[k]-al[k])/2; x = ck+dk*tc
        A[k*m:(k+1)*m, k*m:(k+1)*m] = (U(tc)*(np.arange(m)+1)[:, None]).T/dk       # |D| sqrt(1-t^2) U_j = (j+1) U_j on (-1,1)
        for l in range(n):
            if l != k:
                cl, dl = (al[l]+be[l])/2, (be[l]-al[l])/2; y = cl+dl*np.cos(th); w = dl*np.sin(th)*np.pi/Nq
                A[k*m:(k+1)*m, l*m:(l+1)*m] = -(1/np.pi)*((1/(x[:, None]-y[None])**2)*w[None]*np.sin(th)[None])@U(np.cos(th)).T
    a = np.linalg.solve(A, np.ones(n*m)); tt = np.cos(np.linspace(.01, np.pi-.01, 800)); return max((np.sqrt(1-tt**2)*(a[k*m:(k+1)*m]@U(tt))).max() for k in range(n))
worst = 0
for trial in range(400):
    n = int(rng.integers(1, 6)); l = rng.uniform(.1, 2, n); g = rng.choice([.03, .2, 1., 5.], n)*rng.uniform(.3, 1, n); al = np.cumsum(np.r_[0, l[:-1]+g[:-1]]); be = al+l
    s1, res, end = methodI(al, be); worst = max(worst, s1/(l.sum()/2))
    if trial < 8: print('n=%d |G|=%.3f  sup h_G/(|G|/2): method I %.5f, method II %.5f;  1/z term %.1e, value at the end points %.1e' % (n, l.sum(), s1/(l.sum()/2), methodII(al, be)/(l.sum()/2), res, end))
print('largest ratio sup h_G/(|G|/2) in 400 random cases (method I): %.5f (1 for one interval)' % worst)
