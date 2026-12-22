# Curated by Paata Ivanisvili
# Third reading of blind_reconstruction_A.md (evidence only; no proof depends on it): the comparison of vertex sums in the form used on the sheet N056.
# For s > 3, b = s-2, F(th) = f(cos th), ||f|| = sup |F| (sin th)^b + |F'| (sin th)^(b+1), p = the shortest side:
#   (4)  |sum_v (l_v l_v')^(-s) f(cos th_v)| <= C ||f|| (pq)^(-s) (p/q) (sin th_x)^(-b);
#   and ||g - P_n|| -> 0 for the partial sums P_n of the power series of g(c) = c (1-c^2)^(-(s-3)/2).
# (1) constant C in (4), over a grid of triangles down to angles 1e-6 and ratios q/p up to 1e4, for f = g-P_n, n = 0,...;  (2) the norms.
import numpy as np
def parts(s, N):                      # tails g - P_n as functions of th, computed from sin and cos without cancellation where possible
    e = (s-3)/2; c = np.ones(N+1)
    for k in range(1, N+1): c[k] = c[k-1]*(e+k-1)/k
    return e, c
def tail(s, n, th):                   # F and F' for f = g - P_n, P_n = sum_{k<=n} c_k c^(2k+1)
    e, ck = parts(s, max(n, 1)); C, S = np.cos(th), np.sin(th)
    F = C*S**(-2*e); dF = -S**(1-2*e)-2*e*C*C*S**(-2*e-1)
    w = np.ones_like(C)
    for k in range(n+1): F = F-ck[k]*w*C; dF = dF+ck[k]*(2*k+1)*w*S; w = w*C*C
    return F, dF
half = np.concatenate([np.geomspace(1e-6, .3, 260), np.linspace(.3, np.pi/2, 240)])
grid = np.concatenate([half, np.pi-half])
def norm(s, n):
    F, dF = tail(s, n, half); S = np.sin(half); return np.max(np.abs(F)*S**(s-2)+np.abs(dF)*S**(s-1))
print('constant in (4) and the norm ||g-P_n||, b = s-2')
q = np.concatenate([np.linspace(1, 8, 90), np.geomspace(8, 1e4, 50)]); T, Q = np.meshgrid(grid, q)
R = np.sqrt((1-Q)**2+4*Q*np.sin(T/2)**2); ok = R >= 1
sx = np.sin(T); sz = sx/R; sy = Q*sx/R; thz = np.arcsin(np.minimum(sz, 1)); thz = np.where(Q*Q+R*R-1 < 0, np.pi-thz, thz)
thy = np.pi-T-thz                                          # p = 1 shortest, so the angle at z is at most pi/3
for s in (3.5, 4.5, 6.5, 9.5, 20.5):
    row = []
    for n in (0, 4, 16, 64, 256):
        def F(a):                                          # odd about pi/2: evaluate at min(a, pi-a)
            m = np.minimum(a, np.pi-a); v, _ = tail(s, n, np.maximum(m, 1e-300)); return np.where(a <= np.pi/2, v, -v)
        with np.errstate(all='ignore'):
            tot = Q**-s*F(T)+R**-s*F(thy)+(Q*R)**-s*F(thz); nn = norm(s, n)
            ratio = np.where(ok, np.abs(tot)/(nn*Q**(-s-1)*sx**(-(s-2))), 0)
        row.append('n=%d: C=%.2f, norm %.3g' % (n, np.nanmax(ratio), nn))
    print('  s=%4.1f  ' % s+';  '.join(row), flush=True)
