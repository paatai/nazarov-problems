# Curated by Paata Ivanisvili
# Sanity check (evidence only, not part of the proof) of Theorems A, B, C of constructor_A.md on random finite state spaces.
# Finite kernels: U(w,z) = k(w,z) mu(z); gauge N = (I-U)^{-1} 1.
import numpy as np
rng = np.random.default_rng(7)

def scale_supersolution(U, mu, Dx, beta, alpha):
    """Psi of Theorem A with xi = beta log Dx, lambda = 1/2, delta = 2 log(alpha), psi = S_alpha f / f, f = Dx^(-beta/2)."""
    n = len(mu); f = Dx**(-beta/2)
    phi = np.linalg.solve(np.eye(n) - alpha*U, f); psi = phi/f
    c = (1 - alpha**(-2/beta))**(-beta)
    nu = psi*c*Dx**(-beta)*mu; xi = beta*np.log(Dx)
    tail = np.array([nu[xi > t].sum() for t in xi])
    logPsi = np.array([np.log(psi[i]) - 0.5*xi[i] + np.min((0.5*xi + tail)[xi >= xi[i]]) for i in range(n)])
    return logPsi, nu.sum(), c

def defects(U, Ux, logPsi, total):
    n = len(logPsi); m = logPsi.max()
    lhs = np.logaddexp(0, np.log(np.maximum(U@np.exp(logPsi - m), 1e-300)) + m)
    N = np.linalg.solve(np.eye(n) - U, np.ones(n))
    return (lhs - logPsi).max(), (np.log(N) - logPsi).max(), np.log(1 + Ux@N) - total

def test_B(trials=3000):
    w = [-np.inf]*3
    for _ in range(trials):
        n = int(rng.integers(1, 25)); dim = int(rng.integers(1, 4)); beta = rng.uniform(.3, 4)
        P = rng.normal(size=(n, dim))*10**rng.uniform(-3, 1, size=(n, 1))
        r = 10**rng.uniform(-3, -.5, size=n)*np.linalg.norm(P, axis=1)
        D = np.maximum(np.linalg.norm(P[:, None]-P[None], axis=2), np.maximum(r[:, None], r[None]))
        Dx = np.maximum(np.linalg.norm(P, axis=1), r)
        mode = rng.integers(3)          # symmetric / non-symmetric comparable / sparse (no lower bound)
        thin = 1 if mode == 0 else rng.uniform(.1, 1, size=(n, n)) if mode == 1 else (rng.uniform(size=(n, n)) < .3)
        k = D**(-beta)*thin; kx = Dx**(-beta)
        mu = 10**rng.uniform(-3, 1, size=n)*Dx**beta; s = np.sqrt(mu)
        rho = rng.uniform(.05, .98); nr = np.linalg.norm(s[:, None]*k*s[None], 2)
        if nr == 0: continue
        mu *= rho/nr; alpha = 1 + (1/rho-1)*rng.uniform(.05, .95)
        U = k*mu[None]; logPsi, tot, c = scale_supersolution(U, mu, Dx, beta, alpha)
        assert tot <= c/(1-alpha*rho)*(kx*mu).sum()*(1+1e-9)
        w = [max(a, b) for a, b in zip(w, defects(U, kx*mu, logPsi, tot))]
    return w

def test_C(trials=1500):
    w = [-np.inf]*4
    for _ in range(trials):
        n = int(rng.integers(3, 22)); dim = int(rng.integers(1, 4)); s = rng.uniform(.3, 3)
        P = rng.normal(size=(n, dim))*10**rng.uniform(-2, 1, size=(n, 1)); r = 10**rng.uniform(-3, -1, size=n)
        rho0 = np.maximum(np.linalg.norm(P[:, None]-P[None], axis=2), np.maximum(r[:, None], r[None]))**s
        pert = rng.uniform(1, 1.7, size=(n, n)); pert = np.maximum(pert, pert.T); vr = rho0*pert
        m = 10**rng.uniform(-2, 2, size=n); G = m[:, None]*m[None]/vr          # quasi-metrically modifiable
        K0 = max((vr/np.maximum(vr[:, [z]], vr[[z], :])).max() for z in range(n))   # = 2 kappa
        x, y = 0, 1; h = G[:, y]; dh = h[:, None]*h[None]/G
        K = max((dh/np.maximum(dh[:, [z]], dh[[z], :])).max() for z in range(n))
        w[3] = max(w[3], K/K0**2 - 1); K = max(K, 2.0)
        beta = 2*np.log2(K); L = dh**(1/beta)
        for z in range(n): L = np.minimum(L, L[:, [z]] + L[[z], :])
        assert (L**beta <= dh*(1+1e-9)).all() and (dh <= K**2*L**beta*(1+1e-9)).all()    # Lemma 3
        om = 10**rng.uniform(-3, 1, size=n)/np.diag(G); om[x] = om[y] = 0; q = np.sqrt(om)
        rho = rng.uniform(.05, .98); om *= rho/np.linalg.norm(q[:, None]*G*q[None], 2)
        alpha = 1 + (1/rho-1)*rng.uniform(.05, .95)
        i = np.arange(2, n); mu = (h**2*om)[i]; U = mu[None]/dh[np.ix_(i, i)]; Ux = mu/dh[x, i]
        logPsi, tot, c = scale_supersolution(U, mu, L[x, i], beta, alpha)
        a, b, _c = defects(U, Ux, logPsi, tot)
        GG = np.linalg.solve(np.eye(n) - G*om[None], G)
        final = np.log(GG[x, y]/G[x, y]) - K**2*c/(1-alpha*rho)*Ux.sum()
        w[:3] = [max(w[0], a), max(w[1], b), max(w[2], final)]
    return w

def test_B_directed(trials=1500):
    """Theorem B with a non-symmetric d = D^beta, D = directed shortest-path distance; kernel k <= 1/d with random thinning; near-critical norms included."""
    w = [-np.inf]*3
    for _ in range(trials):
        n = int(rng.integers(2, 22)); beta = rng.uniform(.5, 5)
        D = 10**rng.uniform(-3, 1, size=(n + 1, n + 1))
        for z in range(n + 1): D = np.minimum(D, D[:, [z]] + D[[z], :])
        Dx = D[0, 1:]; k = D[1:, 1:]**(-beta)*(rng.uniform(size=(n, n)) < rng.uniform(.2, 1)); kx = Dx**(-beta)
        mu = 10**rng.uniform(-3, 1, size=n)*Dx**beta; s = np.sqrt(mu); nr = np.linalg.norm(s[:, None]*k*s[None], 2)
        if nr == 0: continue
        rho = 1 - 10**rng.uniform(-3, -.05); mu *= rho/nr; alpha = 1 + (1/rho - 1)*rng.uniform(.02, .98)
        U = k*mu[None]; logPsi, tot, c = scale_supersolution(U, mu, Dx, beta, alpha)
        assert tot <= c/(1 - alpha*rho)*(kx*mu).sum()*(1 + 1e-7)
        w = [max(a, b) for a, b in zip(w, defects(U, kx*mu, logPsi, tot))]
    return w

def test_E1(trials=800):
    """Corollary E1: full Green function G on E (quasi-metric), process killed outside V; only the killed operator T_V has norm rho < 1."""
    w = -np.inf; big = 0
    for _ in range(trials):
        n = int(rng.integers(5, 26)); s = rng.uniform(.5, 2); P = rng.normal(size=(n, 3))*10**rng.uniform(-1, 1, size=(n, 1))
        L = np.linalg.norm(P[:, None] - P[None], axis=2); c0 = 1/(L + np.eye(n))**(1 + s)*(1 - np.eye(n))       # symmetric jump rates
        Q = c0 - np.diag(c0.sum(1) + 10**rng.uniform(-3, 0, size=n)); G = np.linalg.inv(-Q)
        y = n - 1; h = G[:, y]; dh = h[:, None]*h[None]/G
        K = max(2.0, max((dh/np.maximum(dh[:, [z]], dh[[z], :])).max() for z in range(n)))
        beta = 2*np.log2(K); Dm = dh**(1/beta)
        for z in range(n): Dm = np.minimum(Dm, Dm[:, [z]] + Dm[[z], :])
        V = np.flatnonzero(rng.uniform(size=n) < .6); V = V[V != 0]
        if len(V) == 0: continue
        VV = np.concatenate([[0], V]); GV = np.linalg.inv(-Q[np.ix_(VV, VV)])          # x = state 0, om(x) = 0
        om = np.zeros(n); om[V] = 10**rng.uniform(-2, 1, size=len(V)); r = np.sqrt(om[V]); rho = rng.uniform(.3, .97)
        om *= rho/np.linalg.norm(r[:, None]*GV[1:, 1:]*r[None], 2)
        big += np.linalg.norm(np.sqrt(om)[:, None]*G*np.sqrt(om)[None], 2) > 1
        alpha = rho**-.5; mu = h**2*om
        UV = GV*h[VV][None]/h[VV][:, None]*om[VV][None]
        assert (UV <= mu[VV][None]/dh[np.ix_(VV, VV)]*(1 + 1e-9)).all()
        gauge = np.linalg.solve(np.eye(len(VV)) - UV, np.ones(len(VV)))[0]
        C = K**2*(1 - alpha**(-2/beta))**(-beta)/(1 - alpha*rho)
        w = max(w, np.log(gauge) - C*(mu[V]/dh[0, V]).sum())
    return w, big

print("Theorem B: max of log(1+U Psi)-log Psi, log N - log Psi, log E_x e^A - int psi dpi :", test_B())
print("Theorem C: same two, then log(calG/G) - C G2/G, then K/(2 kappa)^2 - 1 :", test_C())
print("Theorem B, directed d :", test_B_directed())
print("Corollary E1: max of log(gauge up to exit) - C * mean occupation of V, and number of cases with ||T|| > 1 :", test_E1())
