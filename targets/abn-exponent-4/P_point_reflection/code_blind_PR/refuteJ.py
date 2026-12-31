# Curated by Paata Ivanisvili
# Attempt to refute Theorem J+ with T' = an interval of length 1: then A_x(T,T') = u_T(x), beta_i = max of u_T on K_i.
# Checks u_T(x) <= u_{T_0}(x_1) + E_{x_1} l(X_tau) for x in N and for 1/6 < x <= 1/2 (x_1 = 1/6, changed l).
import numpy as np, sys
def solve(iv, n=30):
    N = len(iv); c = np.array([(a+b)/2 for a, b in iv]); h = np.array([(b-a)/2 for a, b in iv]); s = np.cos((np.arange(n)+.5)*np.pi/n); j = np.arange(n); A = np.zeros((N*n, N*n))
    U = np.sin((j[None]+1)*np.arccos(s)[:, None])/np.sin(np.arccos(s))[:, None]
    for i in range(N):
        for k in range(N):
            X = (c[i]+h[i]*s-c[k])/h[k]
            if i == k: A[i*n:(i+1)*n, k*n:(k+1)*n] = (j+1)*U/h[i]
            else: q = np.sqrt(X*X-1); A[i*n:(i+1)*n, k*n:(k+1)*n] = -(j+1)*(1/(np.abs(X)+q))[:, None]**(j+1)/q[:, None]*(np.sign(X)[:, None]**j)/h[k]
    co = np.linalg.solve(A, np.ones(N*n)).reshape(N, n)
    def u(k, x): t = np.arccos(np.clip((np.asarray(x)-c[k])/h[k], -1, 1)); return (co[k][None]*np.sin((j[None]+1)*t[..., None])).sum(-1)
    return u
def hm(I, x, y):              # harmonic measure from x in I=(a,b) of (b,y) if y>b, of (y,a) if y<a
    a, b = I; ph = np.arccos(np.clip((2*x-a-b)/(b-a), -1, 1))
    y = np.asarray(y, float)
    if y.mean() >= b: return 2/np.pi*np.arctan(np.sqrt(np.maximum(y-b, 0)/(y-a))/np.tan(ph/2))
    return 2/np.pi*np.arctan(np.sqrt(np.maximum(a-y, 0)/(b-y))*np.tan(ph/2))
def exit_mean(T0, l, x1, L, m=30, cells=1500):   # E_{x1} l(X_tau), exit from T0, l evaluated at mid points of cells in [-L,L]
    s = np.cos((np.arange(m)+.5)*np.pi/m); X = []; own = []
    for i, (a, b) in enumerate(T0): X += list((a+b)/2+(b-a)/2*s); own += [i]*m
    X = np.array(X+[x1]); own = np.array(own+[[i for i, (a, b) in enumerate(T0) if a < x1 < b][0]]); n = len(X)-1
    pts = sorted(T0); edges = [(-L, pts[0][0])]+[(pts[i][1], pts[i+1][0]) for i in range(len(pts)-1)]+[(pts[-1][1], L)]
    E = [np.unique(np.concatenate([np.linspace(a, b, cells//len(edges)), a+(b-a)*np.linspace(0, 1, 60)**3, b-(b-a)*np.linspace(0, 1, 60)**3])) for a, b in edges if b > a]
    lv = [l((e[1:]+e[:-1])/2) for e in E]; A = np.eye(n+1); rhs = np.zeros(n+1)
    for r in range(n+1):
        I = T0[own[r]]; x = X[r]
        for e, v in zip(E, lv): rhs[r] += np.sum(np.abs(np.diff(hm(I, x, e)))*v)
        for i, (a, b) in enumerate(T0):
            if i == own[r]: continue
            y = X[i*m:(i+1)*m]; w = np.pi/m*np.sqrt(1-s*s)*(b-a)/2; A[r, i*m:(i+1)*m] -= w*np.sqrt((I[1]-x)*(x-I[0])/((y-I[0])*(y-I[1])))/np.abs(y-x)/np.pi
    return np.linalg.solve(A, rhs)[-1]
def step(pq, be):
    b = lambda s: max([v for (p, q), v in zip(pq, be) if p <= s <= q]+[0.]); B = lambda s: max([v for (p, q), v in zip(pq, be) if q >= s]+[0.]); return b, B
def efun(b, Ks):             # smallest e with e(k-s) >= max{b(s),e(s)}, k/2 <= s < k; memoised (K equally spaced, so few different points)
    memo = {}
    def e(s):
        key = round(s, 9)
        if key not in memo: memo[key] = max([max(b(k-s), e(k-s) if k-s > s+1e-9 else 0.) for k in Ks if k/2 >= s-1e-12]+[0.])
        return memo[key]
    return e
def Kset(d, qmax, rng):
    Ks = [2/3]; f = d*rng.uniform(.6, 1)
    while Ks[-1] < 2*qmax: Ks.append(Ks[-1]+f)
    return Ks
def side(rng):                 # components on one side as [p,q]: near ones inside [0,1/3], far ones anywhere behind them
    out = []; x = 0.; near = []
    for _ in range(rng.integers(0, 3)):
        p = x+rng.uniform(.005, .15); q = p+rng.uniform(.01, .15)
        if q < 1/3-.005: near.append((p, q)); x = q
    x = max(x, 0.)+rng.uniform(.01, .3)
    for _ in range(rng.integers(0, 4)):
        p = x+10**rng.uniform(-2, .3); q = p+10**rng.uniform(-1.7, .3)
        if q > 1/3: out.append((p, q)); x = q
    return near, out
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); best = {'N': (-9, None), 'x>1/6': (-9, None), 'x1': (-9, None)}
    for tr in range(int(sys.argv[2])):
        nR, fR = side(rng); nL, fL = side(rng)
        if not (fR or fL): trivial = globals().get('trivial', 0)+1; continue      # no far components: l = 0 and equality at x = x_1
        T0 = [(-.5, .5)]+[(.5+p, .5+q) for p, q in nR]+[(-.5-q, -.5-p) for p, q in nL]
        T = T0+[(.5+p, .5+q) for p, q in fR]+[(-.5-q, -.5-p) for p, q in fL]; u = solve(T); u0 = solve(T0); m = len(T0); mx = lambda i: u(i, np.linspace(T[i][0], T[i][1], 400)).max()
        bR = [mx(m+i) for i in range(len(fR))]; bL = [mx(m+len(fR)+i) for i in range(len(fL))]
        b_R, B_R = step(fR, bR); b_L, B_L = step(fL, bL); qR = max([q for p, q in fR]+[0]); qL = max([q for p, q in fL]+[0]); L = 1+qR+qL+3
        for mode in ['N', 'x>1/6']:
            x1 = rng.uniform(-1/6, 1/6) if mode == 'N' else 1/6
            KR = Kset(.5-x1, qR, rng); KL = Kset(.5+x1, qL, rng); eR = efun(b_R, KR); eL = efun(b_L, KL)
            def l(y):
                r = []
                for z in y:
                    if z > .5:
                        s = z-.5; r.append(max(b_R(s), eR(s), B_R(s+1) if mode == 'N' else B_R(s+2/3), B_L(s+.5-x1)))
                    else:
                        w = -.5-z; r.append(max(b_L(w), eL(w), B_L(w+1) if mode == 'N' else B_L(w+2/3), B_R(w+.5+x1) if mode == 'N' else B_R(w+1/3)))
                return np.array(r)
            bound = float(u0(0, np.array([x1]))[0])+exit_mean(T0, l, x1, L, cells=400)
            if mode == 'N':
                v = float(u(0, np.array([x1]))[0])/bound
                if v > best['x1'][0]: best['x1'] = (v, x1)
                w = max([mx(i) for i in range(1, m)]+[0.])/bound
            else: w = u(0, np.linspace(1/6, .5, 300)).max()/bound
            if w > best[mode][0]: best[mode] = (w, (round(x1, 3), [tuple(np.round(p, 3)) for p in T]))
    print('configurations without far components (skipped):', globals().get('trivial', 0))
    for k in best: print(k, 'largest ratio (left side)/(bound):', best[k])
