# Curated by Paata Ivanisvili
"""Optional addition of audit 1 (constant pi^2 in Theorem 3): numerical test of the comparison at complex points.
Walk with the step density k_c = S_c * P_ic, started from the Poisson distribution of xi (or from a real xi in D_-), stopped outside D_-, a union of intervals in R_-.
W_D(xi)  = pi a |y| + pi a c E N - M P{X_N < 0}      (c small)
W*(xi*)  = pi a G_b(xi*) - M h_b(xi*),  G_b = Re sqrt(-xi(xi+b)),  h_b = (2/pi) Re arcsin sqrt(-xi/b),  b = |D_-|,
xi* = x* + iy,  x* = x (x >= 0),  x* = -|D_- cap (x,0)| (x < 0).     Claim: W_D(xi) <= W*(xi*) as c -> 0."""
import numpy as np
rng = np.random.default_rng(11)
def cumk(c):
    # distribution function of k_c on a fine grid
    t = np.arange(-6000, 6001)*(c/300); S = 1/np.cosh(np.pi*t/(2*c)); S /= S.sum()
    u = np.concatenate([-np.geomspace(4000, 1e-4, 3000), [0.], np.geomspace(1e-4, 4000, 3000)])
    F = np.zeros_like(u)
    for tj, wj in zip(t[::5], S[::5]*5): F += wj*(0.5+np.arctan((u-tj)/c)/np.pi)
    return u, F
def run(D, c, h, pts, a, M):
    cells = np.concatenate([np.arange(p+h/2, q, h) for p, q in D]); n = len(cells)
    u, F = cumk(c); cdf = lambda r: np.interp(r, u, F)
    dif = cells[None, :]-cells[:, None]
    P = cdf(dif+h/2)-cdf(dif-h/2); q = 1-cdf(-cells)          # step to [0,inf)
    A = np.eye(n)-P; EN = np.linalg.solve(A, np.ones(n)); PR = np.linalg.solve(A, q)
    out = []
    for x, y in pts:
        if y == 0:
            i = np.argmin(abs(cells-x)); en, pr, x = EN[i], PR[i], cells[i]
        else:
            w = (np.arctan((cells+h/2-x)/y)-np.arctan((cells-h/2-x)/y))/np.pi
            en = (w*EN).sum(); pr = (w*PR).sum()+0.5+np.arctan(x/y)/np.pi
        out.append((x, y, np.pi*a*y+np.pi*a*c*en-M*(1-pr)))
    return out
def Wstar(x, y, D, a, M):
    b = sum(q-p for p, q in D); xs = x if x >= 0 else -sum(max(0, min(q, 0)-max(p, x)) for p, q in D)
    z = complex(xs, y); t = -z/b
    r = np.sqrt(t)*np.sqrt(1-t)                               # positive on (0,1), real part >= 0
    return np.pi*a*b*r.real-M*2/np.pi*np.arcsin(np.sqrt(t)).real
worst = {}
for trial in range(14):
    m = rng.integers(1, 5); L = rng.dirichlet(np.ones(m))*4; gaps = rng.uniform(0, 1.5, m)*(rng.random(m) < .8)
    D = []; r = 0.
    for l, g in zip(L, gaps): r -= g; D.append((r-l, r)); r -= l
    D = [(p, q) for p, q in D if q-p > .1][::-1]; b = sum(q-p for p, q in D); a = 1.; M = rng.uniform(.6, 1.6)*np.pi**2*a*b/2
    pts = [(x, y) for x in (-5., -2.2, -.6, 0., .7, 3.) for y in (.15, .8, 2.5)]+[(rng.uniform(p+.05, q-.05), 0.) for p, q in D]
    r1 = run(D, .06, .01, pts, a, M); r2 = run(D, .03, .01, pts, a, M)
    for (x, y, v1), (_, _, v2) in zip(r1, r2):
        w = Wstar(x, y, D, a, M); worst.setdefault('real' if y == 0 else 'complex', []).append((2*v2-v1)-w)
for k, v in worst.items(): print(k, 'points: %d,  max of W_D - W* (extrapolated to c = 0) = %.4f,  min = %.3f' % (len(v), max(v), min(v)))
# equality for D = (-b,0)
D = [(-4., 0.)]; a = 1.; M = np.pi**2*2; pts = [(-3., .5), (-1., 1.), (2., .4), (-2., 0.), (-.5, 0.)]
r1 = run(D, .06, .01, pts, a, M); r2 = run(D, .03, .01, pts, a, M)
print('interval: W_D - W* =', ['%.4f' % (2*v2-v1-Wstar(x, y, D, a, M)) for (x, y, v1), (_, _, v2) in zip(r1, r2)])
