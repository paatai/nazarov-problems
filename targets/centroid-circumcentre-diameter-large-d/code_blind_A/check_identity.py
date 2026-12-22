"""Curated by Paata Ivanisvili
(1) The identity of Section 3.4: sum_I w_i <x_i-p, grad psi_i> = 2 rho H L + H X + Y, with grad psi_i from central differences,
    for random contact simplices, random axes e, random thresholds theta (so that J is not empty) and random points p of the unit ball.
(2) Lemma 1 for the functions psi_i on random simplices K = conv(x_1..x_{d+1}) with the uniform measure (Dirichlet sampling).
(3) The two inequalities for |sum_I w_i V_i z_i| and |sum_I w_i V_i^2 z_i| used for the last group of Y.   Evidence only."""
import numpy as np
rng = np.random.default_rng(23)
def eta(L, c): return np.where(L >= c/2, L, np.where(L >= c/4, 2*L-c/2, 0.0))
def deta(L, c): return np.where(L >= c/2, 1.0, np.where(L >= c/4, 2.0, 0.0))
def simplex(d):
    X = rng.normal(size=(d+1, d)); X /= np.linalg.norm(X, axis=1)[:, None]; w = np.linalg.svd(X.T)[2][-1]
    X = X*np.sign(w)[:, None]; return X, np.abs(w)/np.abs(w).sum()
worst = 0; nJ = 0; used = 0; w3 = 0; viol = 0; tests = 0; smallest = 9
for trial in range(3000):
    d = rng.integers(2, 9); X, w = simplex(d); e = rng.normal(size=d); e /= np.linalg.norm(e); tau = -(X@X.T).min()
    z = X@e; th = np.quantile(z, rng.uniform(0.4, 1)); I = z <= th; nJ += (~I).any(); c = tau*rng.uniform(0.5, 2)
    def V(p): q = p-(p@e)*e; return X[I]@q+c
    def H(p):
        v = V(p); L = w[I]@v; x = w[I]@(v*v); h = eta(L, c); return h/x**2 if h > 0 else 0.0
    def psi(p): return V(p)**2*(1-p@p)/2*H(p)
    p = rng.normal(size=d); p *= rng.random()**(1/d)/np.linalg.norm(p)*0.98
    v = V(p); L = w[I]@v
    if min(abs(L-c/2), abs(L-c/4)) > 1e-3*c and L > c/4:
        used += 1; s = 1e-6; G = np.array([(psi(p+s*u)-psi(p-s*u))/(2*s) for u in np.eye(d)])          # G[j,i] = d psi_i / d p_j
        left = sum(w[I][i]*(X[I][i]-p)@G[:, i] for i in range(I.sum()))
        x = w[I]@(v*v); rho = (1-p@p)/2; t = p@e; q = p-t*e; Z = X[I]-np.outer(z[I], e); h = H(p)
        gH = deta(L, c)*(w[I]@Z)/x**2-2*eta(L, c)/x**3*2*((w[I]*v)@Z)
        Y = 2*rho*h*(c*L-w[I]@(z[I]**2*v)-x)+h*((c-2*rho)*x-t*(w[I]@(z[I]*v*v))-w[I]@v**3)+rho*sum(w[I][i]*v[i]**2*(Z[i]-q)@gH for i in range(I.sum()))
        right = 2*rho*h*L+h*x+Y; worst = max(worst, abs(left-right)/(abs(left)+abs(right)+1e-9))
        w3 = max(w3, np.linalg.norm((w[I]*v)@Z)/np.sqrt(tau*x), np.linalg.norm((w[I]*v**2)@Z)/((np.linalg.norm(q)+c)*np.sqrt(tau*x)))
    if trial % 10 == 0:
        P = rng.dirichlet(np.ones(d+1), 20000)@X; g = P.mean(0); s = 1e-5
        for i in range(I.sum()):
            f0 = np.array([psi(y)[i] for y in P[:1500]]); f1 = np.array([psi(y+s*(X[I][i]-y))[i] for y in P[:1500]])
            D = (f1-f0)/s; m = np.mean(d*f0-D); se = np.std(d*f0-D)/np.sqrt(1500); tests += 1; viol += (m < -4*se-1e-9); smallest = min(smallest, m/(se+1e-12))
print(f"(1) {used} points tested, J not empty in {nJ} of 3000 configurations; largest relative error {worst:.1e}")
print(f"(2) Lemma 1: {tests} tests, violations beyond 4 standard errors: {viol}; smallest value of (d E psi - E<x-p,grad psi>)/standard error: {smallest:.2f}")
print(f"(3) largest quotient of the two bounds: {w3:.4f} (claim <= 1)")
