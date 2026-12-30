# Curated by Paata Ivanisvili
# A9, 9.3: the reduction to d=8, floating point test: smallest reserve of max_k J_k+max(A,D)-(right side of (9.5)) for several d, with the region of that d;
# monotonicity of both sides in d at random points; the two numerical facts used for N_d.
import numpy as np
from math import sqrt, pi, lgamma, exp
from scipy.optimize import minimize
N = 2500; ph = (np.arange(N) + .5)/N*pi/2; S, C = np.sin(ph), np.cos(ph); KS = np.linspace(0, 1, 21); mu = np.linspace(0, .4, 4001); g = lambda d: exp(lgamma(d/2) - lgamma((d + 1)/2))/sqrt(pi); rng = np.random.default_rng(2)
def sides(c, t, y, h, d, reg=1):
    n = d - 1; th = t*y; m = h*t*sqrt(1 - y*y); P = lambda x: np.sqrt(np.maximum(0, x)); I = lambda f: .5*f.mean(-1)*pi/2; k = KS[:, None]
    J = I(np.maximum(t*C, k*th*C + P((1 - th + k*th*(y - t) - k*k*m*m)*S*S - (th - k*th*(y - t) - k*k*th*th)*C*C))).max(); A = I(np.maximum(c*C, P(S*S - th))); D = I(np.maximum(np.maximum(c*C, P(m*m/th*S*S - th*C*C)), .5*((c + y)*C + (m/t - sqrt(1 - t*t)/n)*S)))
    z = (n*c - t)/(d - 2)
    if reg == 2: return J + max(A, D), z + 2*(1 - t)/(d - 2)
    X = 1 - (1 + 1/d)*mu + (n*c - t)*t/d; N2 = (d/(d - 2))**2*(1 - mu**2 - 2/(d + 1)*X); return J + max(A, D), min(z/(1 - g(d)/(d - 2)), np.minimum(z + mu/(d - 2), np.sqrt(np.maximum(0, N2))).max())
c0 = lambda t, d: 1 - (1 + g(d) - t)/(d - 1); bad = 0
for _ in range(3000):
    t = rng.uniform(.001, .9); c = rng.uniform(c0(t, 8), 1); y, h = rng.uniform(.001, 1), rng.uniform(); p = [sides(c, t, y, h, d) for d in (8, 9, 12, 30, 1000)]; bad += any(p[i + 1][0] < p[i][0] - 1e-12 or p[i + 1][1] > p[i][1] + 1e-12 for i in range(4))
print('3000 random points: left side not increasing or right side not decreasing in d: %d cases' % bad)
for d in (6, 7, 8, 9, 10, 12, 20, 100, 10**6):
    out = []
    for reg in (1, 2):
        f = lambda x: 9 if not (c0(x[1], d) <= x[0] <= 1 and (1e-4 <= x[1] <= .9 if reg == 1 else .9 <= x[1] <= .9875) and 1e-6 <= x[2] <= 1 and 0 <= x[3] <= 1) else np.subtract(*sides(*x, d, reg)); best = (9, None)
        for _ in range(8 if reg == 1 else 4): t = rng.uniform(.02, .9) if reg == 1 else rng.uniform(.9, .98); r = minimize(f, [rng.uniform(.5*(1 + c0(t, d)), 1), t, rng.uniform(.2, .95), rng.uniform(.1, .9)], method='Nelder-Mead', options=dict(maxiter=220, xatol=1e-4, fatol=1e-7)); best = min(best, (r.fun, tuple(float(round(v, 3)) for v in r.x)))
        out.append('region %d: %.4f at %s' % (reg, *best))
    print('d=%d: smallest reserve found: ' % d + ';  '.join(out), flush=True)
