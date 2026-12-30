# Curated by Paata Ivanisvili
# Evidence only (Section 6 of the target, question for n >= 2 without porosity): one-step functional on the torus.
#   v = -grad U_f,  U_f = pi^{-1/2} int_0^infty (u^m - 1) s^{-1/2} ds,  u = e^{s Laplace} f,  mean f = 1,
#   G(f,V0) = mean Re(f^m + i|V0+v|)^{1/m} - Re(1+i|V0|)^{1/m},   entropy = mean f log f.
# Minimize G/entropy over ALL step functions f >= 0 on an N1 x N2 grid (exact periodic heat kernels).
# N2 = 1 is the case n = 1, where G >= 0 follows from (2.4) of the target (test of the program).
import sys
import numpy as np
from scipy.special import erf
from scipy.optimize import minimize
np.seterr(all='ignore')

tau = np.linspace(np.log(1e-7), np.log(0.7), 64)
S = np.exp(tau); wt = np.full(len(S), tau[1] - tau[0]); wt[-1] *= 0.5
WS = S*wt*S**-0.5/np.sqrt(np.pi)


def mats(N, sub):
    if N == 1:
        return np.array([0.5]), np.array([1.0]), np.ones((len(S), 1, 1)), np.zeros((len(S), 1, 1))
    e = np.linspace(0, 1, N + 1); h = 1/N
    gl, wg = np.polynomial.legendre.leggauss(sub)
    X = (e[:-1, None] + h*(gl + 1)/2).ravel(); W = np.tile(wg*h/2, N)
    r = 2*np.sqrt(S)[:, None, None]
    E = 0; D = 0
    for k in range(-6, 7):
        z = (X[None, :, None] - e[None, None, :] - k)/r
        G = 0.5*erf(z); g = np.exp(-z*z)/(np.sqrt(np.pi)*r)
        E = E + G[..., :-1] - G[..., 1:]; D = D + g[..., :-1] - g[..., 1:]
    return X, W, E, D


class OneStep:
    def __init__(self, N1, N2, m, V0, sub=2):
        self.N1, self.N2, self.m, self.V0 = N1, N2, m, V0
        X1, self.W1, self.E1, self.D1 = mats(N1, sub); X2, self.W2, self.E2, self.D2 = mats(N2, sub)
        self.W = np.outer(self.W1, self.W2)
        self.i1 = np.repeat(np.arange(N1), len(X1)//N1); self.i2 = np.repeat(np.arange(N2), len(X2)//N2)

    def __call__(self, z, full=False):
        N1, N2, m = self.N1, self.N2, self.m; q = 1/m
        c = np.exp(z - z.max()); c = c/c.mean(); C = c.reshape(N1, N2)
        E1, D1, E2t, D2t = self.E1, self.D1, self.E2.transpose(0, 2, 1), self.D2.transpose(0, 2, 1)
        EC = E1 @ C
        u = np.maximum(EC @ E2t, 0); u1 = (D1 @ C) @ E2t; u2 = EC @ D2t
        um2 = u**(m - 2) if m > 2 else np.ones_like(u); um1 = um2*u
        v1 = -np.einsum('s,sqr->qr', WS, m*um1*u1) + self.V0; v2 = -np.einsum('s,sqr->qr', WS, m*um1*u2)
        a = np.sqrt(v1**2 + v2**2 + 1e-12)
        fq = C[np.ix_(self.i1, self.i2)]
        zc = fq**m + 1j*a
        val = (self.W*(zc**q).real).sum(); base = ((1 + 1j*abs(self.V0))**q).real
        G = val - base; ent = (c*np.log(np.maximum(c, 1e-300))).mean()
        zz = q*zc**(q - 1)
        ka = -self.W*zz.imag/a; kf = self.W*zz.real*m*fq**(m - 1)
        k1, k2 = ka*v1, ka*v2
        B = -WS[:, None, None]*m*(m - 1)*um2*(k1*u1 + k2*u2)
        B1 = -WS[:, None, None]*m*um1*k1; B2 = -WS[:, None, None]*m*um1*k2
        gG = (E1.transpose(0, 2, 1) @ B @ self.E2 + D1.transpose(0, 2, 1) @ B1 @ self.E2 + E1.transpose(0, 2, 1) @ B2 @ self.D2).sum(0)
        P = np.zeros((N1, len(self.W2))); np.add.at(P, self.i1, kf)
        P2 = np.zeros((N1, N2)); np.add.at(P2.T, self.i2, P.T)
        gG = (gG + P2).ravel()
        gE = (np.log(np.maximum(c, 1e-300)) + 1)/len(c)
        if full: return G, ent, C, np.sqrt(v1**2 + v2**2)
        if ent < 1e-6: return 10.0, 0*c      # f = 1 is excluded: the quotient is 0/0 there (see small_steps)
        g = (gG*ent - G*gE)/ent**2
        gz = c*(g - (g @ c)/len(c))
        return G/ent, gz


def search(N1, N2, m, V0, trials=6, seed=0, maxiter=250):
    F = OneStep(N1, N2, m, V0); rng = np.random.default_rng(seed); best = None
    for t in range(trials):
        z0 = rng.normal(size=N1*N2)*rng.choice([0.3, 1.0, 3.0])
        r = minimize(F, z0, jac=True, method='L-BFGS-B', bounds=[(-40, 40)]*(N1*N2), options=dict(maxiter=maxiter))
        if best is None or r.fun < best[0]: best = (r.fun, r.x)
    G, ent, C, a = F(best[1], full=True)
    print('N=%dx%d m=%d |V0|=%.2f  min G/entropy=%.4f  (G=%.4f, entropy=%.4f, max f=%.2f, share of cells with f<0.01: %.2f)'
          % (N1, N2, m, V0, best[0], G, ent, C.max(), (C < .01).mean()), flush=True)
    return best


def small_steps(m, V0, N=12, trials=200):
    # quotient for f = 1 + small perturbation, random directions
    F = OneStep(N, N, m, V0); rng = np.random.default_rng(2); q = []
    for t in range(trials):
        G, ent, _, _ = F(0.02*rng.normal(size=N*N) if t % 2 else 0.02*np.cos(2*np.pi*(rng.integers(0, 4)*np.repeat(np.arange(N), N) + rng.integers(1, 4)*np.tile(np.arange(N), N))/N), full=True)
        q.append(G/ent)
    print('small steps m=%d |V0|=%.2f: min G/entropy=%.4f' % (m, V0, min(q)), flush=True)


if __name__ == '__main__':
    # gradient test
    F = OneStep(4, 4, 3, 0.8); z = np.random.default_rng(1).normal(size=16); g = F(z)[1]
    num = np.array([(F(z + 1e-5*np.eye(16)[i])[0] - F(z - 1e-5*np.eye(16)[i])[0])/2e-5 for i in range(16)])
    print('gradient test', abs(num - g).max())
    print('n = 1:')
    for m in (2, 4):
        for V0 in (0.0, 0.5, 1.0, 3.0): search(24, 1, m, V0)
    print('n = 2:')
    for m in (2, 4, 8):
        for V0 in (0.0, 0.3, 0.6, 1.0, 1.7, 3.0, 8.0): search(10, 10, m, V0, trials=5)
    for m in (2, 4):
        for V0 in (0.0, 1.0, 3.0, 8.0): small_steps(m, V0)
