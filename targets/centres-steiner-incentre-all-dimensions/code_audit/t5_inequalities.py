# Curated by Paata Ivanisvili
"""Tests of the inequalities of Section 5 on random bodies with prescribed contact normals (floating point, Monte Carlo; no part of a proof).  Printed: smallest value of (right side - left side)/r.
For bodies with D=|s|<E the constant E in 5.4 (u) is replaced by D (only delta = r/D is used there).   Usage: t5_inequalities.py d seed seconds"""
import sys, time, numpy as np
from math import lgamma, exp, pi, sqrt
from scipy.stats import norm
from scipy.special import betainc
d, seed, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed); m = d-1; unit = lambda v: v/np.linalg.norm(v, axis=-1, keepdims=True)
c = exp(lgamma(m/2)-lgamma((m-1)/2))/sqrt(pi); B = lambda s: .5*betainc((m-1)/2, .5, 1-s*s); T = lambda a: c*np.sin(a)**(m-1)/(m-1)-np.cos(a)*B(np.cos(a)); Em = lambda a: (1+np.cos(a))*(1-B(np.sin(a/2)))+T(a); Ed = lambda a: np.cos(a)*(1-B(np.sin(a)))+T(a)
def mom(N): x = norm.isf(1/N); y = norm.isf(.5/N); f, q = norm.pdf(y), norm.sf(y); return x+N*(norm.pdf(x)-x*norm.sf(x)), y+2*N*(f-y*q), y*y+2*N*((1-y*y)*q+y*f), y**3+2*N*((y*y+2)*f-y**3*q), y**4+2*N*((y**3+3*y)*f+3*q-y**4*q)
low = {}; cnt = {}
def note(k, v): low[k] = min(low.get(k, 9e9), v); cnt[k] = cnt.get(k, 0)+1
NS = 120000; t0 = time.time(); nb = 0
while time.time()-t0 < sec:
    kind = rng.integers(3); N = rng.integers(3, d+2); v = unit(rng.normal(size=d)); A = unit(rng.normal(size=(N-1, d))) if kind == 0 else unit(-v+10**rng.uniform(-2, -.3)*rng.normal(size=(N-1, d))); w = rng.exponential(size=N-1); l = -(w @ A); mu = np.r_[w, np.linalg.norm(l)]; mu /= mu.sum(); nu = np.vstack([A, unit(l)])
    if kind == 2: nu = np.array([v, -v]); mu = np.array([.5, .5])
    N = len(nu); r = 10**rng.uniform(-2.2, -1); size = "RD"[rng.integers(2)]; P = np.eye(d)-np.linalg.pinv(nu[:min(N, d-2)]) @ nu[:min(N, d-2)]; e = unit(P @ rng.normal(size=d)); o = (1-r)*e*(size == "R")
    X = unit(e+rng.uniform(.2, 1.1)*unit(rng.normal(size=(90, d)))); X = o+X if size == "R" else X*.5
    for _ in range(30):
        for q in nu: X = X-np.maximum(X @ q-r, 0)[:, None]*q
        if size == "R": Y = X-o; X = o+Y/np.maximum(1, np.linalg.norm(Y, axis=1))[:, None]
        else: X = X/np.maximum(1, np.linalg.norm(X, axis=1)/(1-r))[:, None]
    X = X/np.maximum(1, (X @ nu.T).max(1)/r)[:, None]
    if size == "D":                                                                       # exact scaling: diam(K) = 1
        dm = max(np.linalg.norm(X[:, None]-X[None], axis=2).max(), np.linalg.norm(X, axis=1).max()+r, 2*r); X, r = X/dm, r/dm
    def sup(G): S = G @ X.T; j = S.argmax(1); h = S[np.arange(len(G)), j]; q = np.linalg.norm(G, axis=1); return np.where((h > r*q)[:, None], X[j], r*G/q[:, None]), np.maximum(h, r*q)
    G = rng.normal(size=(NS, d)); G = np.vstack([G, -G]); y, h = sup(G); s = y.mean(0); D = np.linalg.norm(s); sh = s/D; Xs = G @ sh; dl = r/D; ck = nu @ sh; pk = np.sqrt(np.maximum(0, 1-ck**2)); t = y @ nu.T; g = G @ nu.T; nb += 1
    note("(5.2) sum mu_k t_k = 0", -abs(t @ mu).max()/r); note("(5.2) r - sum mu_k (t_k)_+", (r-np.maximum(t, 0) @ mu).min()/r); note("c_k <= delta", (dl-ck).min()/dl)
    kap, K2, M2, M3, M4 = mom(N); th = rng.uniform(.05, .6); Gam = ck >= -th; a = (mu*np.maximum(-ck, 0))[Gam].sum(); b = (mu*np.abs(ck))[~Gam].sum(); Xp = np.maximum(Xs, 0)
    T1 = sum(mu[k]*(Xp*g[:, k]*t[:, k]).mean() for k in np.flatnonzero(Gam)); T2 = sum(mu[k]*((np.maximum(Xs-ck[k]*g[:, k], 0)-Xp)*g[:, k]*t[:, k]).mean() for k in np.flatnonzero(Gam))
    note("T1 <= r(b/2+theta/2+kappa/sqrt(2 pi))", b/2+th/2+kap/sqrt(2*pi)-T1/r); note("T2 <= r(a+delta M2)", a+dl*M2-T2/r)
    U = (m+1)/(m-1)/sqrt(2*pi)*((kap+1.6/D)/.99+2.3/D); V = (kap/sqrt(2*pi)+.05+dl*(1.5+M2))/sqrt(.99); al = rng.uniform(.1, .9); eO = (d+2)*sqrt(N)*exp(-.107*m); c0 = .1; su = sv = sw = 0
    W = np.tan(al)*(1/(2*sqrt(2*pi*m))+sqrt(3/m)/.99*(K2/2+.8*c0+2*c0*(.8*c0**2+c0*K2+.4*M2)+4*c0**2*(1.6*c0**3+M3))+eO)+(.8/(m*sqrt(2*pi))+3/m/.99**1.5*(1.5*c0+.8*K2+3*c0*(3*c0**2+M2)+3*c0**2*(6*c0**3+1.6*M3)+8*c0**3*(3*c0**4+M4))+eO)/np.cos(al)**2
    for k in range(N):
        if pk[k] < .05: continue
        ek = (sh-ck[k]*nu[k])/pk[k]; Ge = G @ ek; Gp = G-g[:, k:k+1]*nu[k]; hp = sup(Gp)[1] if k < 3 else None; n2 = np.linalg.norm(Gp, axis=1); cth = Ge/n2; vk = (np.maximum(Ge, 0)*g[:, k]*t[:, k]).mean()
        if hp is not None: note("(5.3)", ((hp-h)*Ge+np.maximum(Ge, 0)*g[:, k]*t[:, k]).mean()/r)       # D p_k = E[h_K(G) G.e_k], same sample on both sides
        Q = rng.normal(size=(NS, d)); Q -= (Q @ ek)[:, None]*ek; Q -= (Q @ nu[k])[:, None]*nu[k]; om = unit(Q); xi = rng.normal(size=NS)/np.sqrt(rng.chisquare(m+2, size=NS)); om = np.vstack([om, -om]); xi = np.r_[xi, -xi]; yy = sup(om+xi[:, None]*nu[k])[0]    # law of xi: density const (1+xi^2)^(-(m+3)/2)
        lam = 1 if size == "R" else 1-r; q = ((yy-o)*om).sum(1).mean(); t0_ = (xi*(yy @ nu[k])).mean(); ap = np.arcsin(np.clip(max(q, 0)/lam, 0, 1)); uk = t0_*m*c/(m-1)
        wk = lambda A: (np.maximum(Ge, 0)*(cth*np.tan(A)+(cth/np.cos(A))**2)*g[:, k]*t[:, k]).mean(); rhs = (Em(ap)-r+uk*np.cos(ap/2)**(m-1) if size == "R" else (1-r)*Ed(ap)+uk*np.cos(ap)**(m-1))+(min(vk, wk(ap)) if ap < 1.5 else vk)
        note("(5.7) "+size, (rhs-D*pk[k])/r); note("tau_0 >= 0", t0_/r)
        if abs(ck[k]) <= c0: su += mu[k]*uk; sv += mu[k]*vk; sw += mu[k]*wk(al)
    if dl <= c0: note("(u)", U-su/r); note("(v)", V-sv/r); note("(w)", W-sw/r)
print("d=%d seed %d, %d bodies"%(d, seed, nb)); [print("   %-42s %9.4f   (%d cases)"%(k, v, cnt[k])) for k, v in low.items()]
