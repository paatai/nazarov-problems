# Curated by Paata Ivanisvili
# Audit of constructor_A3.md on polytopes in R^3 close to the ball (second derivatives are not small): (I), the three parts Z, T(psi), T(a), Lemmas 1-3 and the claim in Lemma 3 (ii). Floating point.
import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import sph_harm_y
rng = np.random.default_rng(5)
z, gw = np.polynomial.legendre.leggauss(90); ph = (np.arange(180) + .5)*np.pi/90; ZZ, FF = np.meshgrid(z, ph, indexing='ij'); s = np.sqrt(1 - ZZ*ZZ)
S = np.stack([s*np.cos(FF), s*np.sin(FF), ZZ], -1).reshape(-1, 3); W = np.repeat(gw/2, 180)/180; TH, PH = np.arccos(ZZ).ravel(), FF.ravel()
half = S[:, 2] > 0; YK = {k: np.array([sph_harm_y(k, m, TH, PH) for m in range(-k, k + 1)]) for k in range(2, 25, 2)}
lam = {2: -.5}
for k in range(4, 25, 2): lam[k] = -lam[k - 2]*(k - 1)/k
tt = (np.arange(240) + .5)*np.pi/240
def facets(N, h):
    P = N/h[:, None]; H = ConvexHull(np.vstack([P, -P])); V = -H.equations[:, :3]/H.equations[:, 3:]; return V          # vertices of the body from facets of the polar
def fam(name, N, h):
    N = N/np.linalg.norm(N, axis=1)[:, None]
    for it in range(12):                                          # position: log rho without part of degree 2 (N rows are xi = u/h of facets, transformed by T^{-t})
        X = N/h[:, None]; g = np.abs(S@X.T).max(1); M = np.einsum('i,ij,ik->jk', W*(-np.log(g)), S, S); M -= np.trace(M)/3*np.eye(3); w_, U_ = np.linalg.eigh(-7.5*M); T = U_@np.diag(np.exp(w_))@U_.T
        X = X@np.linalg.inv(T); h = 1/np.linalg.norm(X, axis=1); N = X*h[:, None]
    X = N/h[:, None]; V = facets(N, h); V /= (np.abs(X@V.T).max(0))[:, None]
    dots = np.abs(S@X.T); i = dots.argmax(1); g = dots.max(1); phi = -np.log(g); hs = np.abs(S@V.T).max(1); psi = np.log(hs); sg = np.sign(np.sum(S*N[i], 1)); u = N[i]*sg[:, None]
    ca = np.sum(S*u, 1); t2 = 1/ca**2 - 1; D = np.sum(W*t2); e = np.sum(W*(psi - phi))
    def sec(Q):
        out = np.empty(len(Q))
        for a in range(0, len(Q), 400):
            q = Q[a:a + 400]; b = np.where(np.abs(q[:, 2:3]) < .9, np.cross(q, [0, 0, 1.]), np.cross(q, [1., 0, 0])); b /= np.linalg.norm(b, axis=1)[:, None]; c = np.cross(q, b)
            Y = np.cos(tt)[None, :, None]*b[:, None, :] + np.sin(tt)[None, :, None]*c[:, None, :]; out[a:a + 400] = np.mean(np.abs(Y@X.T).max(2)**-2., axis=1)
        return out
    aS = np.empty(len(S)); aS[half] = np.log(sec(S[half])); k0 = len(S)//2                                              # even function: value at -S
    idx = {tuple(np.round(p, 9)): j for j, p in enumerate(S)}; neg = np.array([idx[tuple(np.round(-p + 0., 9) + 0.)] for p in S[~half]]); aS[~half] = aS[neg]
    aN = np.log(sec(N)); hN = np.abs(N@V.T).max(1); om = np.exp(3*phi); om /= np.sum(W*om); wo = hs**-3.; wo /= np.sum(W*wo)
    wS = psi + aS; wu = (np.log(hN) + aN)[i]; I = np.sum(W*wo*wS) - np.sum(W*om*wu); Zt = np.sum(W*wS*(wo - om)); Tp = np.sum(W*om*(psi - np.log(hN)[i])); Ta = np.sum(W*om*(aS - aN[i]))
    nk = {k: 4*np.pi*np.sum(np.abs(YK[k]@(W*phi))**2) for k in YK}; x = {k: k*(k + 1)*nk[k] for k in nk}; Nn = 12; low = [k for k in x if k <= Nn and k > 2]
    Dl = sum(x[k] for k in low); L1 = -6*sum((1 + 2*lam[k])*nk[k] for k in x if k > 2); L3 = sum(2*lam[k]*x[k] for k in x)
    print('%-22s eps %.3f D %.5f e %.5f | (I) %.6f = %.3f (D+e) | Z/D %.3f (form %.3f) | T(psi)/(e+D/2) %.3f, e/(D_l/2) %.2f | T(a)/D %.3f (sum m_k x_k, k<=24: %.3f) | deg2 %.0e' % (name, np.abs(phi).max(), D, e, I, I/(D + e), Zt/D, L1/D, Tp/(e + D/2), e/(Dl/2) if Dl > 1e-9 else np.inf, Ta/D, L3/D, nk[2]))
    # claim (ii): |theta_s - theta'_s| >= (1-s)|theta-theta'|/2
    A = rng.normal(size=(60000, 3)); A /= np.linalg.norm(A, axis=1)[:, None]; B = A + rng.normal(size=A.shape)*10**rng.uniform(-5, -.3, (len(A), 1)); B /= np.linalg.norm(B, axis=1)[:, None]
    def uh(Q): d = Q@X.T; j = np.abs(d).argmax(1); n = N[j]*np.sign(d[np.arange(len(Q)), j])[:, None]; return n/np.sum(n*Q, 1)[:, None]
    p, q = uh(A), uh(B); worst = min(np.min(np.linalg.norm((y1 := (1 - s_)*A + s_*p)/np.linalg.norm(y1, axis=1)[:, None] - (y2 := (1 - s_)*B + s_*q)/np.linalg.norm(y2, axis=1)[:, None], axis=1)/((1 - s_)*np.linalg.norm(A - B, axis=1))) for s_ in (.1, .5, .9, .98)); print('%22s claim: min |theta_s-theta_s\'|/((1-s)|theta-theta\'|) = %.4f' % ('', worst))
def fib(m): i = np.arange(m) + .5; c = 1 - i/m; f = np.pi*(1 + 5**.5)*i; return np.stack([np.sqrt(1 - c*c)*np.cos(f), np.sqrt(1 - c*c)*np.sin(f), c], 1)
gg = (1 + 5**.5)/2; ico = np.array([(0, 1, gg), (0, -1, gg), (1, gg, 0), (-1, gg, 0), (gg, 0, 1), (gg, 0, -1)])
fam('cube', np.eye(3), np.ones(3)); fam('dodecahedron', ico, np.ones(6))
for m in (12, 40, 150, 500): fam('even points, %d pairs' % m, fib(m), np.ones(m))
for m in (20, 80, 300, 1000): fam('random points, %d pairs' % m, rng.normal(size=(m, 3)), np.ones(m))
for m, c in ((60, .1), (400, .03)): fam('random h, %d pairs' % m, fib(m), 1 + c*rng.uniform(size=m)*.3)
