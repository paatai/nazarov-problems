# Curated by Paata Ivanisvili
# (SC) for symmetric f in T_d on {-1,1}^m: min of [<NR,R>+alpha<NR_+,R_+>]/(d||R||^2).
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln
def kraw(m):
    # orthonormal Krawtchouk functions psi_l(j) = K_l(j) sqrt(w_j) (symmetric tridiagonal eigenproblem of the multiplication by m-2j in the degree basis)
    b = np.sqrt((np.arange(1, m+1))*(m-np.arange(m)))/1.0; J = np.diag(b, 1)+np.diag(b, -1); lam, Q = np.linalg.eigh(J); order = np.argsort(-lam); Q = Q[:, order]     # column j <-> x = m-2j, row l <-> degree
    Q = Q*np.sign(Q[0]); return Q.T       # Q.T[j,l]
def run(m, d, p, starts=12, seed=0):
    j = np.arange(m+1); lw = gammaln(m+1)-gammaln(j+1)-gammaln(m-j+1)-m*np.log(2); Psi = kraw(m); B = Psi[:, d:]          # f sqrt(w) = B c
    a = 1-2/p; sc = np.exp(lw*(1/p-1/2)); A = B*sc[:, None]                                                         # g = f w^{1/p} = A c, R sqrt(w) = |g|^{p/2} sgn g =: h
    q, r = np.linalg.qr(A/np.linalg.norm(A, axis=0)); A = q
    up = .5*np.sqrt((m-j[:-1])*(j[1:]))                       # <NR,R> = m/2 sum h^2 - sum_j sqrt((m-j)(j+1)) h_j h_{j+1}
    rng = np.random.default_rng(seed); best = (9e9, None)
    def fun(c):
        g = A @ c; u = g*g+1e-15*np.mean(g*g); hp = u**(p/4); s = np.sign(g); h = s*hp; S = (hp**2).sum()
        Nh = m/2*h; Nh[:-1] -= up*h[1:]; Nh[1:] -= up*h[:-1]; Np = m/2*hp; Np[:-1] -= up*hp[1:]; Np[1:] -= up*hp[:-1]
        Q = (h @ Nh+a*hp @ Np)/(d*S); G = 2*(s*Nh+a*Np-Q*d*hp)*(p/2)*u**(p/4-1)*g/(d*S); return Q, A.T @ G
    for t in range(starts):
        if t % 3 == 0: c0 = rng.normal(size=A.shape[1])
        elif t % 3 == 1: x0 = rng.uniform(0, m/2); g0 = np.exp(-((j-x0)/rng.uniform(1, 2+m/8))**2); c0 = A.T @ g0
        else: x0 = rng.uniform(0, m/2); g0 = np.exp(-((j-x0)/rng.uniform(1, 2+m/8))**2)*np.cos(rng.uniform(0, 3)*j+rng.uniform(0, 6)); c0 = A.T @ g0
        o = minimize(fun, c0, jac=True, method='L-BFGS-B', options=dict(maxiter=5000, maxcor=40, ftol=1e-15, gtol=1e-11))
        if o.fun < best[0]: g = A @ o.x; best = (o.fun, g/np.abs(g).max())
    return best
if __name__ == '__main__':
    for p in (2.5, 3, 4, 8):
        for m in (8, 16, 32, 64):
            out = []
            for d in sorted({1, 2, 3, m//8, m//4, m//2, 3*m//4}):
                v, g = run(m, d, p, 12 if m < 64 else 8); z = np.abs(g)**p; out.append(f'd={d}: {v:.4f} (peak {z.argmax()}, sc {(np.diff(np.sign(g[z > 1e-6])) != 0).sum()})')
            print(f'p={p} m={m}: '+'; '.join(out), flush=True)
