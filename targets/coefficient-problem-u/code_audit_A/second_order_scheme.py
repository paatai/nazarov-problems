# Curated by Paata Ivanisvili
# Check (evidence only) of the refined scheme of the second proof (blind_reconstruction_A.md, Section 7: every cost A delta^(-theta), theta > 0):
# parameters r_k = 2^-k, t_k = c2 (k+1)^(-1/2-tau), lambda_k = 160 r_k/(beta t_k), kappa_k = c1 k^(-1-tau), eps_k = beta^2 kappa_k r_k/160, tau = 1/4.
# The errors have relative size eps_{k+1}/lambda_k ~ k^(-2) only.  Exact maximum points (signs enumerated, truncation), adversarial errors.
# Checked: (a) |h_k| <= r_k, (b), (c) |(S_k+H_k,psi_j)| >= beta^2 a_j/20 for all j, the measure bound, and the inequality (7.1) on random triples.
import itertools, numpy as np
rng = np.random.default_rng(20261222)
tau = 0.25; K = 24
c1 = 1/(2*sum(k**(-1-tau) for k in range(1, 200000)) + 2*(200000**(-tau))/tau); c2 = (sum((k+1)**(-1-2*tau) for k in range(200000)) + 200000**(-2*tau)/(2*tau))**-.5
print('Curated by Paata Ivanisvili'); print('c1 = %.4f, c2 = %.4f' % (c1, c2))
worst = dict(a=0., b=np.inf, c=np.inf, bad=0., act=0.); viol = 0; spoiled = 0; runs = 0
for run in range(240):
    n = int(rng.integers(1, 9)); N = int(rng.integers(4, 40)); kind = run % 4
    P = np.exp(rng.normal(size=N)*rng.choice([0., 1., 3.])); P /= P.sum()
    psi = rng.standard_normal((n, N))
    if kind == 1: psi = psi/np.sqrt(P)*(rng.uniform(size=(n, N)) < .3) + np.sign(rng.standard_normal((n, N)))      # tall spikes
    if kind == 2: psi = 1 + .2*psi                                                                                # almost parallel
    if kind == 3 and n <= N: q, _ = np.linalg.qr((psi*np.sqrt(P)).T); psi = q.T/np.sqrt(P)                          # orthonormal
    psi /= np.sqrt(np.linalg.eigvalsh((psi*P) @ psi.T)[-1])*(1+1e-12)
    beta = float((np.abs(psi) @ P).min())
    if beta < 1e-3: continue
    runs += 1
    a = np.exp(-rng.uniform(0, 14, n)); a /= np.sqrt((a**2).sum())
    r = lambda k: 2.**-k; t = lambda k: c2*(k+1)**(-.5-tau); lam = lambda k: 160*r(k)/(beta*t(k)); kap = lambda k: c1*k**(-1-tau); eps = lambda k: beta**2*kap(k)*r(k)/160
    sg = np.array(list(itertools.product([1., -1.], repeat=n))); fe = sg @ (a[:, None]*psi)
    nrm = lambda f: np.sqrt((f*f) @ P)
    Hs = [np.zeros(N)]; S = np.zeros(N)
    for k in range(K):
        q = 1 + 2*sum(kap(i) for i in range(1, k+1)); c = 2*sum((kap(i)*Hs[i] for i in range(1, k+1)), np.zeros(N))   # Hs[i] = H_{i-1}
        lo = np.max([Hs[i]-lam(i) for i in range(k+1)], axis=0); hi = np.min([Hs[i]+lam(i) for i in range(k+1)], axis=0)
        cand = np.clip((fe + c)/q, lo, hi)
        val = np.abs(((S+cand)*P) @ psi.T) @ a - .5*(cand**2 @ P) - sum(kap(i)*((cand-Hs[i])**2 @ P) for i in range(1, k+1))
        H = cand[int(np.argmax(val))]; h = H - Hs[-1]
        worst['a'] = max(worst['a'], nrm(h)/r(k)); x = np.abs(psi @ ((S+H)*P)); sm = a <= 2*lam(k)/beta
        if sm.any(): worst['b'] = min(worst['b'], (x[sm]/a[sm]).min()*16/beta**2)
        worst['c'] = min(worst['c'], (x/a).min()*20/beta**2)
        E = np.ones(N, bool)
        for i in range(k+1): E &= np.abs(H-Hs[i]) <= lam(i)/2
        worst['bad'] = max(worst['bad'], P[~E].sum()/(beta**2/4))
        mode = rng.integers(3); e = rng.standard_normal(N)
        if mode == 1: e = np.zeros(N); e[np.argmin(P)] = 1.
        if mode == 2:                                                                                                # destroy the smallest coefficients
            y = psi @ ((S+H)*P); o = np.argsort(np.abs(y)); e = None
            for m in range(n, 0, -1):
                Q = psi[o[:m]]; G = (Q*P) @ Q.T
                if np.linalg.cond(G) > 1e8: continue
                z = -np.linalg.solve(G, y[o[:m]]) @ Q
                if nrm(z) <= eps(k+1): e = z; spoiled += m; break
            if e is None: e = -np.sign(y[o[0]])*psi[o[0]]; mode = 0
        if mode != 2: e = e*eps(k+1)/nrm(e)
        S = S + e; Hs.append(H)
print('runs %d, stages %d' % (runs, K))
print('(a) max |h_k|/r_k = %.3f (<= 1);  (b) min ratio to beta^2 a_j/16 = %.3f (>= 1);  (c) min ratio to beta^2 a_j/20 = %.3f (>= 1);  bad set/(beta^2/4) = %.2e;  coefficients set to zero by the errors: %d' % (worst['a'], worst['b'], worst['c'], worst['bad'], spoiled))
z = lambda s: s*np.exp(rng.normal(size=400000)*2)*np.exp(2j*np.pi*rng.uniform(size=400000)); x, y, e = z(1.), z(1.), z(1.)
print('(7.1) max |x| |second difference|/(|y||e|) on random complex triples: %.3f (<= 8)' % (np.abs(np.abs(x+y+e)-np.abs(x+y)-np.abs(x+e)+np.abs(x))*np.abs(x)/(np.abs(y)*np.abs(e))).max())
print('all inequalities hold:', worst['a'] <= 1+1e-9 and worst['b'] >= 1 and worst['c'] >= 1 and worst['bad'] <= 1)
