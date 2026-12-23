# Curated by Paata Ivanisvili
"""Facts (Q2), (Q3) = Lemmas 3-5 and Theorem 2 of constructor_A.md.
(a) Bodies of revolution K, |x'|^q+|a x_n|^q <= 1 (q = 1: double cone, q = 60: almost a cylinder), a chosen such that r = rho^{n-1}/E rho^{n-1} has no part of degree 2 (condition (P)); G = Rr, h_M = 1/G,
    d = log h_M - log rho_M, b = E d, S = E|grad G|^2.  Printed: n^3 S, b/S, b/(nS), n b, min over the sphere of <grad psi, grad phi> - (1-e^{-d}) (Lemma 5(a): >= 0), and the volume product of M.
(b) Cube and cross-polytope (condition (P) holds by symmetry): G(u) = const int prod sin(u_i t)/(u_i t) dt, const int prod 1/(1+u_i^2 t^2) dt; Monte Carlo value of n^2 S; prediction from the 4th cumulant: 2.16 and 13.5."""
from revolution import *
from scipy.optimize import brentq
def radon(R, F, m=1500):                            # mean over great subspheres of a function F(angle) of the angle to the axis
    x = (np.arange(m)+.5)/m*np.pi/2; w = np.exp((R.n-3)*np.log(np.cos(x))); w /= w.sum(); t = np.sin(x); out = np.empty(len(R.th))
    for i in range(0, len(R.th), 400): out[i:i+400] = (F(np.arccos(np.clip(np.outer(R.sn[i:i+400], t), 0, 1)))*w).sum(1)
    return out
def one(n, q, N=8001, where=False):
    R = Rev(n, N); L = lambda al, a: -np.logaddexp(q*np.log(np.maximum(np.sin(al), 1e-300)), q*np.log(np.maximum(a*np.cos(al), 1e-300)))/q
    def dens(a): v = (n-1)*L(R.th, a); r = np.exp(v-v.max()); return r/R.E(r)
    a = np.exp(brentq(lambda s: R.E(dens(np.exp(s))*R.cs**2)-1/n, -3, 2.5)); v = (n-1)*L(R.th, a); c = v.max()+np.log(R.E(np.exp(v-v.max()))); G = radon(R, lambda al: np.exp((n-1)*L(al, a)-c)); G /= R.E(G)
    h = 1/G; dh = np.gradient(h, R.th, edge_order=2); dh[0] = dh[-1] = 0; S = R.E((dh/h**2)**2); X, Y = h*R.sn+dh*R.cs, h*R.cs-dh*R.sn; al, ro = np.arctan2(X, Y), np.hypot(X, Y); o = np.argsort(al); lr = np.interp(R.th, al[o], np.log(ro[o])); d = np.log(h)-lr; b = R.E(d)
    gp = np.gradient(lr, R.th, edge_order=2); gp[0] = gp[-1] = 0; diff = (dh/h*gp-(1-np.exp(-d)))[5:-5].min(); vp = R.E(np.exp(n*(lr-lr.max())))*R.E(np.exp(-n*(np.log(h)-lr.max())))
    if where: k = 5+int((dh/h*gp-(1-np.exp(-d)))[5:-5].argmin()); print("n=%d q=%.1f grid %d: Lemma 5(a) minimum %.2e at theta = %.5f (grid step %.1e), d = %.2e" % (n, q, N, diff, R.th[k], R.th[1], d[k]), flush=True); return
    print("n=%3d q=%4.1f a=%.3f | n^3 S %.4f | b/S %.3f  b/(nS) %.4f | n b %.2e | Lemma 5(a) min %.1e | |M||M^o|/kappa^2 = %.8f >= exp(-nb) = %.8f | min, max G %.3f %.3f" % (n, q, a, n**3*S, b/S, b/(n*S), n*b, diff, vp, np.exp(-n*b), G.min(), G.max()), flush=True)
def product(n, kind, rng, M=600):
    U = rng.normal(size=(M, n)); U /= np.linalg.norm(U, axis=1)[:, None]; T = 14*(3**.5 if kind == "cube" else 1.0); t = (np.arange(3000)+.5)/3000*T; g = np.empty(M); gr = np.empty((M, n))
    for i in range(M):
        x = np.outer(U[i], t)
        if kind == "cube": s = np.sinc(x/np.pi); p = s.prod(0); g[i] = p.sum(); ds = (np.cos(x)-s)/U[i][:, None]; gr[i] = (p*ds/np.where(abs(s) > 1e-12, s, 1e-12)).sum(1)
        else: p = np.exp(-np.log1p(x*x).sum(0)); g[i] = p.sum(); gr[i] = (p*(-2*x*t/(1+x*x))).sum(1)
    gr = gr-(gr*U).sum(1)[:, None]*U; m = g.mean(); s2 = ((gr/m)**2).sum(1); print("%-14s n=%3d  n^2 S = %.2f +- %.2f" % (kind, n, n*n*s2.mean(), n*n*s2.std()/M**.5), flush=True)
if __name__ == "__main__":
    for N in (2001, 4001, 8001, 16001, 32001): one(16, 1.5, N, True)                             # is a small negative minimum in (a) a discretization error?
    for n in (5, 8, 16, 32, 100, 200):
        for q in (1.0, 1.5, 4.0, 60.0): one(n, q)
    rng = np.random.default_rng(2)
    for n in (10, 20, 40, 80, 160):
        for k in ("cube", "cross-polytope"): product(n, k, rng)
