# Curated by Paata Ivanisvili
# Independent sanity test: Theorem A with general data (ties in xi = atoms, delta = 0 or > 0, psi solving (H2) with equality), Theorem B with non-symmetric d,
# and the supermartingale property as a generator inequality for a continuous-time chain started at a point x outside E_0.
import numpy as np
rng = np.random.default_rng(174)
def Psi_of(psi, xi, pi, lam):
    nu = psi*pi; n = len(xi); out = np.empty(n)
    lev = np.unique(xi); Pi = lambda s: nu[xi > s].sum()
    for i in range(n):
        # inf over s >= xi_i of lam*(s-xi_i)+Pi(s): Pi is a decreasing right-continuous step function, so the inf is attained at levels
        out[i] = psi[i]*np.exp(min(lam*(s-xi[i])+Pi(s) for s in lev if s >= xi[i]))
    return out
worst = [-9.]*4; cnt = 0
for t in range(6000):
    n = int(rng.integers(1, 14)); lam = rng.choice([0., .5, 1., rng.uniform(0, 2)]); delta = rng.choice([0., rng.uniform(0, 2)])
    xi = rng.choice(rng.uniform(-3, 3, size=max(1, n//2)), size=n)                       # many ties
    U = rng.exponential(size=(n, n))*(rng.uniform(size=(n, n)) < rng.uniform(.2, 1))*10**rng.uniform(-3, .5)
    ker = np.exp(lam*delta)*U*np.exp(-lam*(xi[None]-xi[:, None]))
    r = max(abs(np.linalg.eigvals(ker)));
    if r > 0: U *= rng.uniform(.05, .97)/r; ker = np.exp(lam*delta)*U*np.exp(-lam*(xi[None]-xi[:, None]))
    psi = np.linalg.solve(np.eye(n)-ker, np.ones(n))                                     # (H2) with equality
    far = xi[None] > xi[:, None]+delta
    pi = np.where(far, U, 0).max(axis=0); Ux = pi*rng.uniform(0, 1, size=n)              # smallest pi in (H1); (H0) by domination
    assert (psi >= 1-1e-9).all()
    P = Psi_of(psi, xi, pi, lam); tot = (psi*pi).sum()
    if tot > 200: continue
    cnt += 1
    worst[0] = max(worst[0], ((1+U@P)/P-1).max()); worst[1] = max(worst[1], np.log(1+Ux@P)-tot)
    if max(abs(np.linalg.eigvals(U))) < 1:
        N = np.linalg.solve(np.eye(n)-U, np.ones(n)); worst[2] = max(worst[2], (N/P-1).max()); worst[3] = max(worst[3], np.log(1+Ux@N)-tot)
    else: raise SystemExit("rho(U)>=1 but Psi finite: contradiction with Lemma 1")
print("Theorem A, general data:", cnt, "cases; max (1+U Psi)/Psi-1, log Phi(x)-int psi dpi, N/Psi-1, log N(x)-int psi dpi:", ["%.2e" % w for w in worst])

# generator form of the supermartingale: chain with rates Q (killing), functional q; Phi=1+G(q Psi), L Phi + q Phi = q(Phi-Psi) + (killing) terms: check (Q+diag q)Phi + kill*1 <= 0
w = -9.; w2 = -9.; c2 = 0
for t in range(1500):
    n = int(rng.integers(4, 16)); pts = rng.normal(size=(n, 2))*10**rng.uniform(-1.5, 1, size=(n, 1)); s = rng.uniform(.5, 2)
    L = np.linalg.norm(pts[:, None]-pts[None], axis=2)+np.eye(n)
    c = L**(-2-s)*(1-np.eye(n)); kill = 10**rng.uniform(-3, 0, size=n); Q = c-np.diag(c.sum(1)+kill); G = np.linalg.inv(-Q); G = (G+G.T)/2
    x, y = 0, 1; h = G[:, y]; d = h[:, None]*h[None]/G
    K = max(2., max((d/np.maximum(d[:, [z]], d[[z], :])).max() for z in range(n))); beta = 2*np.log2(K); D = d**(1/beta)
    for z in range(n): D = np.minimum(D, D[:, [z]]+D[[z], :])
    assert (D**beta <= d*(1+1e-9)).all() and (d <= K*K*D**beta*(1+1e-9)).all()
    q = 10**rng.uniform(-2, 1, size=n)*(rng.uniform(size=n) < .7); sq = np.sqrt(q); nr = np.linalg.norm(sq[:, None]*G*sq[None], 2)
    if nr == 0: continue
    rho = rng.uniform(.1, .95); q *= rho/nr; gam = rho**-.5
    mu = h**2*q; U = mu[None]/d; f = D[x]**(-beta/2); phi = np.linalg.solve(np.eye(n)-gam*U, f); psi = phi/f
    cc = (1-gam**(-2/beta))**(-beta); pi = cc*f*f*mu; xi = beta*np.log(D[x])
    if (psi*pi).sum() > 300: continue
    P = Psi_of(psi, xi, pi, .5); Phi = 1+U@P
    Qh = Q*h[None]/h[:, None]; killh = -Qh.sum(1)                                        # Doob transform; killed only at y (h is harmonic off y)
    assert abs(killh[[i for i in range(n) if i != y]]).max() < 1e-6*abs(Q).max()
    gen = Qh@Phi+q*Phi+killh                                                             # drift of M (after killing M becomes e^A * 1)
    w = max(w, (gen/(abs(Qh)@Phi+1)).max()); w2 = max(w2, np.log(Phi[x])-K*K*cc/(1-gam*rho)*(U[x].sum())); c2 += 1
print("Chains, conditioned to die at y:", c2, "cases; max relative drift of M:", "%.2e" % w, " max log Phi(x)-C E A:", "%.2e" % w2)
