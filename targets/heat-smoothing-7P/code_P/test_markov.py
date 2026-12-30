# Curated by Paata Ivanisvili
# (CVX-M): general reversible Markov generators on K states (measure pi, symmetric conductances c_ij). Minimise normalised J'' (fixed test functions) and M'' over (pi, c, f, sigma).
import numpy as np, sys
from scipy.optimize import minimize
from scipy.linalg import eigh
np.set_printoptions(precision=3, suppress=True, linewidth=200)
class Ch:
    def __init__(s, pi, c, p): s.pi = pi/pi.sum(); K = len(pi); D = np.diag(c.sum(1))-c; q = np.sqrt(s.pi); s.S = D/np.outer(q, q); s.ev, s.Q = np.linalg.eigh(s.S); s.q = q; s.a = 1-2/p; s.p = p; s.K = K       # S symmetric form of N in L2(pi): h -> q h
    def P(s, t): return s.Q @ np.diag(np.exp(-t*s.ev)) @ s.Q.T
    def maxi(s, f, sig, starts):
        PP = s.P(sig); a = s.a; q = s.q
        def fun(y):      # work with uq = u*sqrt(pi) >= 0
            u = y*y; U = PP @ u+1e-300; W = (U/q)**a; G = PP @ (W*f*q); nu = u @ u; ng = G @ G; h = PP @ (G/ng); return -(.5*np.log(ng)-a/2*np.log(nu)), -(PP @ (a*W/U*f*q*h)-a*u/nu)*2*y
        best = (9e9, None)
        for y0 in starts:
            o = minimize(fun, y0, jac=True, method='L-BFGS-B', options=dict(maxiter=2000, ftol=1e-16, gtol=1e-12))
            if o.fun < best[0]: best = (o.fun, o.x)
        return -best[0], best[1]
    def second(s, f, sig, y):
        PP = s.P(sig); a = s.a; q = s.q; u = y*y; u = u/np.sqrt(u @ u); U = PP @ u; g = f*q*(U/q)**a; v = PP @ g; lam = np.sqrt(v @ v); v = v/lam; V = PP @ v; b = g/lam; A = b*V/U
        yu = s.S @ u-(u @ (s.S @ u))*u; yv = s.S @ v-(v @ (s.S @ v))*v; T = PP @ np.diag(b/U) @ PP; C = PP @ np.diag(A/U) @ PP; J = a*yu @ yu+yv @ yv-a*(1-a)*yu @ C @ yu+2*a*yv @ T @ yu; nn = a*yu @ yu+yv @ yv
        K = s.K; B = np.block([[-(1-a)*C, np.sqrt(a)*T], [np.sqrt(a)*T, np.zeros((K, K))]]); e1 = np.concatenate([u, 0*u]); e2 = np.concatenate([0*u, v]); Qp = np.eye(2*K)-np.outer(e1, e1)-np.outer(e2, e2); B = Qp @ B @ Qp; y2 = np.concatenate([np.sqrt(a)*yu, yv]); z = np.linalg.solve(np.eye(2*K)-B+1e-12*np.eye(2*K), y2)
        return J/(nn+1e-300), (2*(y2 @ z)-y2 @ y2)/(nn+1e-300), u.min()
def unpack(z, K, p): pi = np.exp(np.clip(z[:K]-z[:K].max(), -8, 0)); c = np.zeros((K, K)); iu = np.triu_indices(K, 1); m = len(iu[0]); c[iu] = np.exp(np.clip(z[K:K+m], -9, 4)); c = c+c.T; f = z[K+m:K+m+K]; sig = np.exp(np.clip(z[-1], -5, 2)); ch = Ch(pi, c, p); return ch, f/np.abs(f).max(), sig/max(ch.ev[-1], 1e-9)*K
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    for K in (2, 3, 4):
        for p in (2.5, 4, 10):
            bJ = (9,); bM = (9,)
            for which in (0, 1):
                for t in range(6):
                    st = [np.abs(rng.normal(size=K))**e for e in (.3, 1, 3)]
                    def fun(z):
                        try: ch, f, sig = unpack(z, K, p); v0, y = ch.maxi(f, sig, [np.abs(f)**(p/4)*np.sqrt(ch.q)+1e-3]+st); r = ch.second(f, sig, y); return r[which] if r[2] > 1e-4 else 9
                        except Exception: return 9
                    z0 = np.concatenate([rng.normal(size=K), rng.normal(size=K*(K-1)//2)*1.5, rng.normal(size=K), [rng.normal()-1]]); o = minimize(fun, z0, method='Nelder-Mead', options=dict(maxiter=300, maxfev=400))
                    if which == 0 and o.fun < bJ[0]: bJ = (o.fun, o.x)
                    if which == 1 and o.fun < bM[0]: bM = (o.fun, o.x)
            print(f'K={K} p={p}: min J\'\' {bJ[0]:+.5f}, min M\'\' {bM[0]:+.5f}', flush=True)
