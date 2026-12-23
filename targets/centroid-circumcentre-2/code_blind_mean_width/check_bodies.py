# Curated by Paata Ivanisvili
# Floating point sanity checks on random polytopes with circumball B(0,1); no proof uses them.
#  (a) Theorem 2(a);  (b) E[(T-G)R+tau R+(1-kappa)tau^2-1] >= 0;  (c) W >= E_lambda H_d(tau;s), W = mean width/(2 gamma_d);  (d) Theorem 1.
import numpy as np, math
from scipy.optimize import linprog
from scipy.spatial import Delaunay
rng = np.random.default_rng(121)
def H(t, s, d):
    e, h = 1-1/d, 1+1/d; m, p = np.sqrt(np.maximum(1+s*s-2*s*t, 0)), np.sqrt(np.maximum(1+s*s+2*s*t, 0)); w = np.sqrt(np.maximum(1-t*t, 1e-300))
    L = (t*(np.arcsinh((s-t)/w)+np.arcsinh((s+t)/w))-np.arcsinh((s*t-1)/(s*w))-np.arcsinh((1+s*t)/(s*w)))/4; L = np.where(np.abs(t) > 1-1e-12, np.sign(t)*.5*max(np.log(s), 0), L); return h/2+e/4*(m+p)+h*L
def body(X):
    D = Delaunay(X); V = X[D.simplices]; d = X.shape[1]; vol = np.abs(np.linalg.det(V[:, 1:]-V[:, :1])); c = V.mean(1); W = vol/vol.sum(); g = W@c
    S = V.sum(1); M = (np.einsum('ski,skj->sij', V, V)+np.einsum('si,sj->sij', S, S))/((d+1)*(d+2)); return g, np.einsum('s,sij->ij', W, M)-np.outer(g, g)
def test(P, X, N=200000):
    d = P.shape[1]; g, C = body(X); G = np.linalg.norm(g); v = g/G; tau = P@v; U = rng.normal(size=(N, d)); U /= np.linalg.norm(U, axis=1)[:, None]; wid = np.zeros(N); 
    for a in range(0, N, 20000): Q = U[a:a+20000]@X.T; wid[a:a+20000] = Q.max(1)-Q.min(1)
    gam = math.gamma(d/2)/(math.sqrt(math.pi)*math.gamma((d+1)/2)); W = wid.mean()/(2*gam); er = wid.std()/math.sqrt(N)/(2*gam); s = G*(d+1)/(d-1); T = np.sqrt(d*(d+2)*np.trace(C))
    r = linprog(rng.normal(size=len(P)), A_eq=np.r_[P.T, np.ones((1, len(P)))], b_eq=np.r_[np.zeros(d), 1.], bounds=(0, None)); lam = r.x; t = -tau[lam > 1e-12].min()
    A = (d+1)**2*G*G+2*(1+d*t)*G-(d*d-1); B = min(lam@((T-G+tau)*np.sqrt(1-(1-k*k)*tau**2)+(1-k)*tau**2-1) for k in np.linspace(0, 1, 11)); return A, B, W-lam@H(tau, s, d), 3*er, s/W, t
if __name__ == '__main__':
    for d in (3, 4, 5):
        out = []
        for _ in range(260):
            while True:
                m = rng.integers(2, d+3); P = rng.normal(size=(m, d)); q = rng.random()
                if q < .4: P[:, 1:] *= np.exp(rng.uniform(-3.5, 0)); P[: m//2, 0] = -np.abs(P[: m//2, 0]); P[m//2:, 0] = np.abs(P[m//2:, 0])
                P /= np.linalg.norm(P, axis=1)[:, None]
                if q > .8: P = np.r_[P, -P[:1]]
                if linprog(np.zeros(len(P)), A_eq=np.r_[P.T, np.ones((1, len(P)))], b_eq=np.r_[np.zeros(d), 1.], bounds=(0, None)).status == 0: break
            v = rng.normal(size=d); v /= np.linalg.norm(v); E = rng.normal(size=(rng.integers(d+1, 3*d), d))*np.exp(rng.uniform(-3, 0)); E = v*rng.uniform(0, .95)+E*.5; E /= np.maximum(1, np.linalg.norm(E, axis=1))[:, None]*1.0000001; out.append(test(P, np.r_[P, E], 40000))
        o = np.array(out); print('d=%d: %d bodies; max of Theorem 2(a), left-right: %.4f [<=0]; min of the covariance inequality %.4f [>=0]; min of W-E H: %.4f (3 std %.4f) [>=0]; max |g|/(kappa_d w) = %.4f [<1]' % (d, len(o), o[:, 0].max(), o[:, 1].min(), (o[:, 2]).min(), o[(o[:, 2]).argmin(), 3], o[:, 4].max()))
        for eps in (.3, .1, .02):       # thin cones with apex -e1 and base near e1
            X = rng.normal(size=(40, d-1)); X /= np.linalg.norm(X, axis=1)[:, None]; b = np.sqrt(1-eps*eps); Y = np.c_[np.full(40, b), eps*X]; P = np.r_[[-np.eye(d)[0]], Y]; r = test(P, P, 100000); print('    thin cone, eps=%.2f: |g|/(kappa_d w) = %.4f' % (eps, r[4]))
