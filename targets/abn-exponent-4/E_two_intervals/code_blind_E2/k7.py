# Curated by Paata Ivanisvili
# Test of the final inequalities K7 (level 2): Sigma = (0,1-q) u (1-q+k,1+k), n = max_{Sigma_2} u_Sigma by elliptic quadrature,
# H_N, z(d), one level (K4) and two levels (K6).  margin = min over d in [0,k/(1+k)] of (right side - d), relative to the right side.
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(120)
def quadr(f, a, b): x = (a+b)/2+(b-a)/2*xg; return (b-a)/2*np.sum(wg*f(x))
def nval(q, k):
    s1 = 1-q
    if q < 1e-3*k: return q/2*(k+q/2+s1/2)/np.sqrt((k+q/2)*(k+q/2+s1))      # relative error O((q/k)^2)
    # variable s = distance to the gap; Sigma_1: x = -s, Sigma_2: x = k+s;  P(x) = x^2+al*x+be  (x = 0 at the right end of Sigma_1)
    def I1(j, top=None):      # int over Sigma_1 of x^j / sqrt(...)
        th = np.arcsinh(np.sqrt(s1/2/k)); g = lambda t: 2*(-k*np.sinh(t)**2)**j/np.sqrt((s1-k*np.sinh(t)**2)*(k+q+k*np.sinh(t)**2))
        h = lambda r: 2*(-(s1-r*r))**j/np.sqrt((s1-r*r)*(k+s1-r*r)*(k+q+s1-r*r)); return quadr(g, 0, th)+quadr(h, 0, np.sqrt(s1/2))
    def I2(j, S=None):        # int over the part s<S of Sigma_2 (S<=q/2) or all
        g = lambda t: 2*(k+k*np.sinh(t)**2)**j/np.sqrt((q-k*np.sinh(t)**2)*(s1+k+k*np.sinh(t)**2))
        h = lambda r: 2*(k+q-r*r)**j/np.sqrt((q-r*r)*(k+q-r*r)*(s1+k+q-r*r))
        if S is None: return quadr(g, 0, np.arcsinh(np.sqrt(q/2/k)))+quadr(h, 0, np.sqrt(q/2))
        if S <= q/2: return quadr(g, 0, np.arcsinh(np.sqrt(S/k)))
        return quadr(g, 0, np.arcsinh(np.sqrt(q/2/k)))+quadr(h, np.sqrt(q-S), np.sqrt(q/2))
    A = np.array([[I1(1), I1(0)], [I2(1), I2(0)]]); al, be = np.linalg.solve(A, [-I1(2), -I2(2)])
    x = (-al+np.sqrt(al*al-4*be))/2; S = x-k
    return abs(I2(2, S)+al*I2(1, S)+be*I2(0, S))
def HN(q, k):
    a0 = (1-q)/2; rho = np.sqrt((q+k)/(1+k)); w = np.concatenate([np.linspace(1e-4, np.pi-1e-3, 3000), np.pi/2+np.sqrt(q)*np.linspace(-6, 6, 3001)])
    w = w[(w > 0) & (w < np.pi-1e-4)]; om = 2/np.pi*np.arctan(rho/np.tan(w/2)); num = q/2+2*a0*np.sin((w-np.pi/2)/2)**2   # = 1/2-a0 sin w
    return (num/om).min()
a = lambda D: 2*np.sqrt(np.maximum(D, 0)*(1+np.maximum(D, 0)))/(1+2*np.maximum(D, 0))
def margins(q, k, nd=60):
    """ratio min over d in (0,k/B] of max(R1,R2,R5)/d, with R1 (one level, K4), R2 (two levels, K6), R5 (K5)."""
    n = nval(q, k); H = HN(q, k); B = 1+k; dst = (H-q)/(1-q)
    ds = np.concatenate([np.linspace(0, k/B, nd)[1:], [dst] if 0 < dst < k/B else []]); out = 1e9; wd = None
    for d in ds:
        z = max(H, q+(1-q)*d)/n-1
        if z <= 0: return n, H, 0, d
        R1 = R2 = 0
        if z > .2: D = np.linspace(0.2, min(z, 6), 300); R1 = 2*n/B*((z-D)*a(D-.1)).max()
        D = np.linspace(0, z, 200); R5 = 8*(n/B)**2*(np.minimum(D/2, .1)*(z-D)**2).max()
        if d <= 1/21 and z > .48:
            D1 = np.linspace(.24, min(z, 3)-.24, 70)[:, None]; D2 = np.linspace(.48, min(z, 3), 70)[None]
            ok = D2 >= D1+.24; l1 = (z-D1)*n/B; l2 = (z-D2)*n/B
            R2 = 2*(1-2.6*d-20*d*d)*np.where(ok, np.minimum(l1*a(D1-.24)+l2*a(D2-D1-.24), l1*a(D2-.48)), -1).max()
        r = max(R1, R2, R5)/d
        if r < out: out = r; wd = d
    return n, H, out, wd
if __name__ == '__main__':
    worst = []
    for k in np.concatenate([np.linspace(.05, .25, 21), 10**np.linspace(-9, -1.31, 90)]):
        for r in 10**np.linspace(-9, 6, 121):
            q = r*k
            if q > .5: q = .5
            n, H, m, wd = margins(q, k, 25); worst.append((m, k, q, wd/n, H/n))
            if q == .5: break
    worst.sort(); print('smallest ratios max(R1,R2,R5)/d  (needed > 1);  k, q, q/k, d/n, H_N/n')
    for w in worst[:12]: print('%.4f  k=%.3e q=%.3e q/k=%.2e d/n=%.3f H_N/n=%.3f' % (w[0], w[1], w[2], w[2]/w[1], w[3], w[4]))
    print('number of grid points', len(worst))
