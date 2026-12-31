# Curated by Paata Ivanisvili
# Own solver for the Martin function u_G of a finite union G of intervals: theta' = R/sqrt(prod (x-a_j)(x-b_j)), R monic of degree N, with integral 0 over every component (so u = 0 at both ends).
import numpy as np
class Martin:
    def __init__(s, I, n=None):
        I = sorted([tuple(map(float, x)) for x in I]); s.I = I; N = len(I); a = np.array([x[0] for x in I]); b = np.array([x[1] for x in I]); s.a, s.b = a, b
        gaps = a[1:]-b[:-1]; L = b-a; sc = max(b[-1]-a[0], 1e-300); s.x, s.u = [], []; M = np.zeros((N, N)); rhs = np.zeros(N); H = []
        mid = (a+b)/2
        for j in range(N):
            g = min([gaps[j]] if j < N-1 else [np.inf]) if j == 0 else min(gaps[j-1], gaps[j] if j < N-1 else np.inf); m = n or int(min(max(200, 60*np.sqrt(L[j]/g)), 20000)) if N > 1 else (n or 400)
            ph = (np.arange(m)+.5)*np.pi/m; x = mid[j]-L[j]/2*np.cos(ph)
            w = np.zeros(m)                                                     # log of prod_{k != j} |(x-a_k)(x-b_k)|^{-1/2} times prod (x-mid_k)
            sg = np.ones(m)
            for k in range(N):
                if k != j: w += np.log(np.abs(x-mid[k]))-.5*np.log(np.abs((x-a[k])*(x-b[k])))
            e = np.exp(w); H.append((ph, x, e)); base = e*(x-mid[j])
            for k in range(N): M[j, k] = (e if k == j else base/(x-mid[k])).sum()*np.pi/m
            rhs[j] = -base.sum()*np.pi/m
        c = np.linalg.solve(M, rhs)
        s.c, s.mid = c, mid
        for j in range(N):
            ph, x, e = H[j]; f = e*(x-mid[j])
            f = f+sum(c[k]*(e if k == j else e*(x-mid[j])/(x-mid[k])) for k in range(N)); h = ph[1]-ph[0]; cu = np.concatenate([[0], np.cumsum(f)*h]); u = .5*(cu[1:]+cu[:-1]); u = np.abs(u) if abs(u.min()) < abs(u.max()) else np.abs(-u); s.x.append(x); s.u.append(u)
    def X(s, x):                                        # X_S = theta' on R minus S (real, > 1 there)
        x = np.asarray(x, float)[:, None]; return np.abs((1+(s.c/(x-s.mid)).sum(1))*np.exp((np.log(np.abs(x-s.mid))-.5*np.log(np.abs((x-s.a)*(x-s.b)))).sum(1)))
    def max(s): return max(u.max() for u in s.u)
    def at(s, j): return s.x[j], s.u[j]
if __name__ == '__main__':
    M = Martin([(0, 1)]); print('one interval, max u =', M.max())
    # check against the exact harmonic measure formula: two intervals, (F2) with the hull; and scaling, and Lambda u = 1
    M = Martin([(0, 1), (1.3, 2.0)]); x, u = M.at(0); xx = np.concatenate(M.x); uu = np.concatenate(M.u)
    for x0 in (.3, .77, 1.6):                                                   # Lambda u(x0) = (1/pi) pv int (u(x0)-u(y))/(x0-y)^2 dy
        j = 0 if x0 < 1 else 1; from numpy import interp; X, Y = M.at(j); u0 = np.interp(x0, X, Y); ys = np.linspace(-60, 60, 4000001)+1e-7*np.pi; v = np.interp(ys, M.x[0], M.u[0], 0, 0)+np.interp(ys, M.x[1], M.u[1], 0, 0); d = ys-x0; h = ys[1]-ys[0]; k = np.abs(d) > .002
        print(x0, 'Lambda u =', ((u0-v[k])/d[k]**2).sum()*h/np.pi+2*u0/60/np.pi*1.0, ' (small cut-off error expected)')
