# Curated by Paata Ivanisvili
# minimization of a[h]/b[h] over continuous nonnegative h; usage: python3 planar_ratio.py s kappa seed nodes trials
from edge_forms import *
import sys, time
from scipy.optimize import minimize
s = float(sys.argv[1]); kap = float(sys.argv[2]); seed = int(sys.argv[3]); K = int(sys.argv[4]); p = s-1; q = p+kap
rng = np.random.default_rng(seed)
U0, U1 = np.log(0.02), np.log(50.); ug = np.linspace(U0, U1, K)
nper = 6; ue = np.linspace(U0, U1, (K-1)*nper+1); nodes = np.exp(ue)
gx, gw = np.polynomial.legendre.leggauss(4)
a_, b_ = nodes[:-1], nodes[1:]
X = (np.outer((b_-a_)/2, gx)+((a_+b_)/2)[:, None]).ravel(); W = np.outer((b_-a_)/2, gw).ravel()
def hat(j):
    def f(y):
        y = np.asarray(y); e = np.zeros(K); e[j] = 1.
        return np.interp(np.log(np.maximum(y, 1e-300)), ug, e, left=0., right=0.)*(y > 0)
    return f
E = np.array([hat(j)(X) for j in range(K)]).T
Pm = np.array([conv(nodes, hat(j), X, p) for j in range(K)]).T
Qm = np.array([conv(nodes, hat(j), X, q) for j in range(K)]).T
# b-form: Var over (x-r,x+r) of h (extended by 0), weight h(x) r^{2(2-s)-kap} dr/r
xf = np.linspace(-120, 120, 48001); dxf = xf[1]-xf[0]
Ef = np.array([hat(j)(xf) for j in range(K)]).T
c1 = np.vstack([np.zeros(K), np.cumsum((Ef[1:]+Ef[:-1])/2*dxf, axis=0)])
rs = np.exp(np.linspace(np.log(0.02), np.log(60), 60)); dlr = np.log(rs[1]/rs[0])
sel = slice(0, len(X), 3)
Xs, Ws, Es = X[sel], W[sel]*3, E[sel]
def interp_rows(M, x): i = np.clip(((x-xf[0])/dxf).astype(int), 0, len(xf)-2); t = ((x-xf[0])/dxf-i)[:, None]; return M[i]*(1-t)+M[i+1]*t
means = np.array([(interp_rows(c1, Xs+r)-interp_rows(c1, Xs-r))/(2*r) for r in rs])      # (nr, nx, K)
EfE = np.einsum('ij,ik->ijk', Ef, Ef).reshape(len(xf), -1)
c2 = np.vstack([np.zeros(K*K), np.cumsum((EfE[1:]+EfE[:-1])/2*dxf, axis=0)])
def interp2(x): i = np.clip(((x-xf[0])/dxf).astype(int), 0, len(xf)-2); t = ((x-xf[0])/dxf-i)[:, None]; return c2[i]*(1-t)+c2[i+1]*t
sq = np.array([((interp2(Xs+r)-interp2(Xs-r))/(2*r)).reshape(len(Xs), K, K) for r in rs])   # (nr,nx,K,K)
wr = rs**(2*(2-s)-kap)*dlr
del c2, EfE
def a(g): h = E@g; return np.sum(W*(Pm@g)*(Qm@g)*h)
def b(g):
    h = Es@g; m = np.einsum('rxk,k->rx', means, g); v = np.einsum('rxjk,j,k->rx', sq, g, g)-m**2
    return np.sum(Ws*h*np.einsum('r,rx->x', wr, np.maximum(v, 0)))
def R(v): g = v**2; g = g.copy(); g[0] = 0; g[-1] = 0; return a(g)/b(g)
if __name__ == '__main__':
    t0 = time.time()
    print('s=%.2f kap=%.2f K=%d setup done' % (s, kap, K), flush=True)
    for tr in range(int(sys.argv[5]) if len(sys.argv) > 5 else 6):
        v0 = np.abs(rng.normal(size=K))*np.exp(-((ug-rng.uniform(-1, 1))/rng.uniform(.6, 2))**2)+.02
        r = minimize(R, v0, method='L-BFGS-B', options={'maxiter': 400, 'maxfun': 60000})
        g = r.x**2; g[0] = 0; g[-1] = 0; g /= g.max()
        print('trial %d: R start %.4f -> min %.5f  (%.0fs)\n   g=%s' % (tr, R(v0), r.fun, time.time()-t0, np.array2string(g, precision=3, max_line_width=150)), flush=True)
