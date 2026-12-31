# Curated by Paata Ivanisvili
# Numerical check of Lemma E: int_{R\S} min{s,(Delta/2)(X_S-1)} dx <= ((s(s+Delta))^(1/2)-s)|S|, S = 1 to 3 intervals (X_S by a Chebyshev solver).
import numpy as np
rng = np.random.default_rng(2)
def coef(iv, n=40):
    N = len(iv); c = np.array([(a+b)/2 for a, b in iv]); h = np.array([(b-a)/2 for a, b in iv]); s = np.cos((np.arange(n)+.5)*np.pi/n); j = np.arange(n); A = np.zeros((N*n, N*n))
    U = np.sin((j[None]+1)*np.arccos(s)[:, None])/np.sin(np.arccos(s))[:, None]
    for i in range(N):
        for k in range(N):
            X = (c[i]+h[i]*s-c[k])/h[k]
            if i == k: A[i*n:(i+1)*n, k*n:(k+1)*n] = (j+1)*U/h[i]
            else: q = np.sqrt(X*X-1); A[i*n:(i+1)*n, k*n:(k+1)*n] = -(j+1)*(1/(np.abs(X)+q))[:, None]**(j+1)/q[:, None]*(np.sign(X)[:, None]**j)/h[k]
    return c, h, np.linalg.solve(A, np.ones(N*n)).reshape(N, n), j
def excess(iv, x):          # X_S(x)-1 for x outside S
    c, h, co, j = coef(iv); r = 0
    for k in range(len(iv)):
        X = (x-c[k])/h[k]; q = np.sqrt(X*X-1); r = r+((j+1)*co[k]*(1/(np.abs(X)+q))[:, None]**(j+1)/q[:, None]*(np.sign(X)[:, None]**j)/h[k]).sum(1)
    return r
worst = 0
for t in range(300):
    N = rng.integers(1, 4); l = rng.dirichlet(np.ones(N)); x = 0; iv = []
    for i in range(N): iv.append((x, x+l[i])); x += l[i]+10**rng.uniform(-2, 1)
    s = 10**rng.uniform(-1.5, 1.5); D = 10**rng.uniform(-1.5, 1.5); tot = 0; u = (np.arange(4000)+.5)/4000
    for i in range(N+1):                                  # integrate over each complementary interval with end point substitutions
        if i in (0, N):
            e = iv[0][0] if i == 0 else iv[-1][1]; sg = -1 if i == 0 else 1; v = u/(1-u); xx = e+sg*v**2; w = 2*v/(1-u)**2/4000
        else: a, b = iv[i-1][1], iv[i][0]; xx = a+(b-a)*np.sin(np.pi*u/2)**2; w = (b-a)*np.pi/2*np.sin(np.pi*u)/4000
        tot += np.sum(np.minimum(s, D/2*excess(iv, xx))*w)
    worst = max(worst, tot/(np.sqrt(s*(s+D))-s))
print('Lemma E: largest (left side)/(right side) in 300 random cases:', worst)
