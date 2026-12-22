# Curated by Paata Ivanisvili
"""Optional addition of audit 1: direct test of the new Lemma 5.2 on band-limited functions.
phi = sum_j c_j sinc(s-j) (type pi, a = 1), ||phi||_2 = 1, extremal for |phi(x0)| under a penalty on R_- minus Sigma; for many M let
D_- = {s<0: |phi| > e^{-M}}, b = |D_-|.  Test: log|phi(xi)| <= A(xi) + pi a G_b(xi*) - M h_b(xi*) at many points."""
import numpy as np
rng = np.random.default_rng(3)
J = np.arange(-45, 46); g = np.arange(-45, 45, .01)+.005; dg = .01
S = np.sinc(g[:, None]-J[None, :])
def csinc(z): z = np.asarray(z, complex); return np.where(abs(z) < 1e-9, 1, np.sin(np.pi*z)/np.where(abs(z) < 1e-9, 1, np.pi*z))
def A(z): q = np.sqrt(-z+0j); im = q.real; return 1+np.maximum(0, -np.log(im))+np.log(1+abs(z)**-.5)     # sqrt(z) = i sqrt(-z), imaginary part = Re sqrt(-z)
worst = 1e9; near = []; cnt = 0
for trial in range(60):
    m = rng.integers(1, 4); L = rng.dirichlet(np.ones(m))*rng.uniform(1, 9); r = 0; Sig = np.zeros_like(g, bool)
    for l in L: r -= rng.uniform(0, 1.5)*(rng.random() < .7); Sig |= (g > r-l) & (g < r); r -= l
    out = (g < 0) & ~Sig; pen = 10**rng.uniform(1, 9)
    Q = np.eye(len(J))+pen*(S[out].T@S[out])*dg
    x0 = rng.uniform(-6, 2); c = np.linalg.solve(Q, np.sinc(x0-J)); c /= np.linalg.norm(c)
    ph = np.abs(S@c)
    for M in rng.uniform(.5, 12, 4):
        D = (g < 0) & (ph > np.exp(-M)); b = D.sum()*dg
        if b < .05: continue
        x = rng.uniform(-12, 8, 60); y = np.where(rng.random(60) < .5, rng.uniform(.01, 4, 60), 10**rng.uniform(-3, 0, 60)); z = x+1j*y
        cum = np.cumsum(D[::-1])[::-1]*dg; xs = np.where(x >= 0, x, -np.interp(x, g, np.where(g < 0, cum, 0)))
        i = rng.choice(np.flatnonzero(D), 20); z = np.concatenate([z, g[i]+0j]); xs = np.concatenate([xs, -cum[i]+dg/2]); zs = xs+1j*z.imag
        t = -zs/b; G = b*(np.sqrt(t)*np.sqrt(1-t)).real; h = 2/np.pi*np.arcsin(np.sqrt(t)).real
        lhs = np.log(np.abs((csinc(z[:, None]-J[None, :])*c).sum(1))+1e-300); rhs0 = np.pi*G-M*h
        d = A(z)+rhs0-lhs; cnt += len(z); worst = min(worst, d.min()); near.append((rhs0-lhs).min())
print('points %d, min of (right side - left side) = %.3f ; min without the term A = %.3f' % (cnt, worst, min(near)))
