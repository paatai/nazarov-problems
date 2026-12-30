# Curated by Paata Ivanisvili
# u_G for finite unions of intervals (Lam u = 1 on G) with Chebyshev polynomials of the second kind.
# (a) Theorem 15 for S = interval: A(S,Sigma) = |S| m(Sigma), so 2 m(Sigma) <= right side with |S| = 1, m(S) = 1/2.
# (b) T4(b): S = (-1/2,1/2) u outer pieces: int u*(x) P_J(0,x) dx over the outer region <= about m/4.
import numpy as np
rng = np.random.default_rng(1)
def solve(iv, n=40):
    N = len(iv); c = np.array([(a+b)/2 for a, b in iv]); h = np.array([(b-a)/2 for a, b in iv])
    s = np.cos((np.arange(n)+0.5)*np.pi/n); A = np.zeros((N*n, N*n)); j = np.arange(n)
    th = np.arccos(s); U = np.sin((j[None]+1)*th[:, None])/np.sin(th)[:, None]
    for i in range(N):
        x = c[i]+h[i]*s
        for k in range(N):
            if i == k: A[i*n:(i+1)*n, k*n:(k+1)*n] = (j+1)*U/h[i]
            else:
                X = (x-c[k])/h[k]; sg = np.sign(X); X = np.abs(X); q = np.sqrt(X*X-1); r = 1/(X+q)
                A[i*n:(i+1)*n, k*n:(k+1)*n] = -(j+1)*r[:, None]**(j+1)/q[:, None]*(sg[:, None]**j)/h[k]
    co = np.linalg.solve(A, np.ones(N*n)).reshape(N, n)
    def u(k, m=400):
        t = (np.arange(m)+0.5)*np.pi/m; return c[k]+h[k]*np.cos(t), (co[k][None]*np.sin((j[None]+1)*t[:, None])).sum(1)
    return u
def rhs(iv):
    L = sorted(iv, key=lambda p: p[0]-p[1]); sg = [b-a for a, b in L]+[0.0]; sb = (sg[0]+sg[1])/2; R = sg[0]-sg[1]
    for m in range(2, len(L)+1):
        M = sorted(L[:m]); g = min(M[i+1][0]-M[i][1] for i in range(m-1)); R += (sg[m-1]-sg[m])*(g+sb)/(g+sg[m])
    return R
worst = 0
for t in range(3000):
    N = rng.integers(2, 6); lens = 10**rng.uniform(-1.5, 0, N); gaps = 10**rng.uniform(-1.5, 1, N-1); x = 0; iv = []
    for i in range(N):
        iv.append((x, x+lens[i])); x += lens[i]+(gaps[i] if i < N-1 else 0)
    u = solve(iv, 30); m = max(u(k)[1].max() for k in range(N)); worst = max(worst, 2*m/rhs(iv))
print('(a) max of 2 m(Sigma)/(right side of Theorem 15):', worst)
w2 = 0
for t in range(400):
    N = rng.integers(1, 6); eps = 10**rng.uniform(-6, -4); Y = np.sort(0.05*10**rng.uniform(0, 3, N)); l = eps*rng.uniform(0.1, 1, N)
    if t % 2: Y = Y[0]+np.cumsum(eps*rng.uniform(0.1, 3, N)+l)
    iv = [(-0.5, 0.5)]+[(0.5+y, 0.5+y+d) for y, d in zip(Y, l)]
    if any(iv[i+1][0] <= iv[i][1] for i in range(N)): continue
    u = solve(iv, 24); tot = 0; pts = []
    for k in range(1, N+1):
        x, v = u(k); pts += list(zip(x, v))
    pts.sort(); x = np.array([p[0] for p in pts]); v = np.maximum.accumulate(np.array([p[1] for p in pts])[::-1])[::-1]
    cdf = lambda x: np.arccos(0.5/x)/np.pi
    e = np.concatenate([[0.5], x]); tot = np.sum(v*(cdf(e[1:])-cdf(e[:-1]))); w2 = max(w2, tot/l.sum())
print('(b) max of (int u* P)/(outer measure):', w2)
