# Curated by Paata Ivanisvili
# exploratory: correlation of the fields R^s rho and K_W*rho in L^2(rho) for rho = sum of Gaussian blobs in R^3 (rho>=0); minimize over masses, widths, positions
import numpy as np, sys, time
from scipy.optimize import minimize
d = 3
def mix(expo_small, expo_large, n=36, lo=-16., hi=16.):
    """weights c_a, nodes a with W'(r)/r ~ sum c_a exp(-a r^2): density a^{(e+1)/2-1}: e = exponent of W' (W'(r)=r^{-e}); variable exponent: e_large for a<1, e_small for a>1"""
    u = np.linspace(lo, hi, n); a = np.exp(u); el, es = expo_large, expo_small
    lam = np.where(u < 0, (el+1)/2*u, (es+1)/2*u); lam = lam if el == es else (el+1)/2*u-(el-es)/2*np.logaddexp(0, 2*u)/2
    return a, np.exp(lam)*(u[1]-u[0])
def fields_corr(p, N, As, Cs, Aw, Cw):
    m = np.exp(p[:N]); h2 = np.exp(2*p[N:2*N]); X = p[2*N:].reshape(N, 3)
    # field of blob j: grad-type field F_j(x) = sum_a c_a int (x-y)exp(-a|x-y|^2) G_{h_j}(y-x_j)dy = sum_a c_a (1+2 a h2)^{-5/2} (x-x_j) exp(-a/(1+2a h2)|x-x_j|^2)
    def comb(A, C): al = A[None, :]/(1+2*A[None, :]*h2[:, None]); ce = C[None, :]*(1+2*A[None, :]*h2[:, None])**(-2.5)*m[:, None]; return al, ce
    a1, c1 = comb(As, Cs); a2, c2 = comb(Aw, Cw)
    def pair(al, cl, be, cb):
        # sum_{i,j,k} m_i int G_{h_i}(x-x_i) F_j(x).F_k(x) dx
        tot = 0.0; D = X[:, None, :]-X[None, :, :]                                        # D[i,j]=x_i-x_j
        for i in range(N):
            v = 1/(2*h2[i])
            for j in range(N):
                for k in range(N):
                    A = al[j][:, None]; B = be[k][None, :]; S = v+A+B; dj, dk = D[i, j], D[i, k]
                    # x=x_i+t: weight exp(-v t^2-A|t+dj|^2-B|t+dk|^2)
                    b2 = A*A*(dj@dj)+B*B*(dk@dk)+2*A*B*(dj@dk); E = np.exp(b2/S-A*(dj@dj)-B*(dk@dk))*(v/S)**1.5
                    # mean t = -(A dj+B dk)/S, variance 1/(2S) per coordinate
                    t_dj = -(A*(dj@dj)+B*(dj@dk))/S; t_dk = -(A*(dj@dk)+B*(dk@dk))/S; t2 = b2/S**2+1.5/S
                    tot += m[i]*(cl[j]@(E*(t2+t_dj+t_dk+dj@dk))@cb[k])
        return tot
    return pair(a1, c1, a2, c2)/np.sqrt(pair(a1, c1, a1, c1)*pair(a2, c2, a2, c2))
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); t0 = time.time()
    for s, k1, k2 in ((1.45, 1.5, 1.5), (1.45, 0.9, 1.5), (1.45, 0.1, 1.9), (1.45, 0.1, 3.5)):
        As, Cs = mix(s, s); Aw, Cw = mix(s+k1, s+k2); best = 9
        for tr in range(4):
            N = 3; p0 = np.concatenate([rng.normal(size=N)*1.5, rng.normal(size=N)*1.0-1, rng.normal(size=3*N)*2])
            r = minimize(fields_corr, p0, args=(N, As, Cs, Aw, Cw), method='L-BFGS-B', options=dict(maxiter=60), bounds=[(-8, 8)]*N+[(-4, 4)]*N+[(-60, 60)]*(3*N)); 
            if r.fun < best: best, bp = r.fun, r.x
        print('s=%.2f kappa_1=%.1f kappa_2=%.1f: smallest correlation %.4f' % (s, k1, k2, best), 'log m', np.round(bp[:3], 2), 'log h', np.round(bp[3:6], 2), 'time %.0f' % (time.time()-t0), flush=True)
