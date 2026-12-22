# Curated by Paata Ivanisvili
# Lemma 3(b) of constructor_A.md: search for a counterexample on finite probability spaces.
# The global maximum of  sum_j a_j|(F,psi_j)| - sum_l kappa_l |F-G_l|^2  over |F-H| <= w is computed exactly: for fixed signs the
# problem separates in x (truncation); all signs are enumerated.  The inputs (atoms, psi, a, H, w, G, kappa) are random and are then
# moved by a random hill climbing that tries to make  min_j |(F_*,psi_j)|/a_j  over the admissible j as small as possible.
# Control runs with weakened hypotheses show that the test can detect failures.
import itertools, sys, time
import numpy as np

def solve(P, psi, a, H, w, Gs, kap):
    n = len(a)
    S = np.array(list(itertools.product([1., -1.], repeat=n)))
    fe = S @ (a[:, None]*psi)
    K = kap.sum(); c = kap @ Gs if len(kap) else np.zeros(len(P))
    if K > 0: F = np.clip((fe/2 + c)/K, H - w, H + w)
    else: F = H + w*np.sign(fe)
    coef = np.abs((F*P) @ psi.T)
    val = coef @ a - sum(k*((F - G)**2 @ P) for k, G in zip(kap, Gs))
    m = int(np.argmax(val))
    return F[m], val[m]

def instance(rng, n, N, kfac, L):
    """raw parameters of an instance (all free)"""
    return dict(p=np.exp(rng.normal(size=N)*rng.choice([.3, 1., 2.5])), psi=rng.standard_normal((n, N))*np.exp(rng.normal(size=(n, N))*rng.choice([0., 1.])),
                la=rng.uniform(-4, 0, n), H=rng.standard_normal(N)*rng.choice([0., .5, 2.]), hole=rng.uniform(size=N), hv=rng.uniform(size=N),
                G=rng.standard_normal((L, N))*rng.choice([.1, .3, 1.]), lk=rng.uniform(0, 1, L), lrho=rng.uniform(-1.5, 3), bes=rng.uniform(.5, 1.))

def build(z, kfac, mfac, afac):
    P = z['p']/z['p'].sum(); psi = z['psi'].copy()
    B = (psi*P) @ psi.T; psi /= np.sqrt(np.linalg.eigvalsh(B)[-1])                  # Bessel constant exactly 1
    beta = float(np.min(np.abs(psi) @ P))
    kap = z['lk']/z['lk'].sum()*kfac*beta**2
    a = np.exp(z['la']); a *= min(1., 1/np.sqrt((a**2).sum()))
    rho = float(np.exp(z['lrho'])*np.sqrt((a**2).sum())/kap.sum())                  # the natural size of F_*-H is |f_eps|/(2 sum kappa)
    a = np.minimum(a, afac*beta*rho)                                                # all indices are made admissible
    order = np.argsort(z['hole']); w = np.full(len(P), rho); mass = 0.
    for x in order:                                                                 # holes of total measure <= beta^2/4
        if z['hole'][x] < .6 and mass + P[x] <= mfac*beta**2: w[x] = rho*z['hv'][x]*.999; mass += P[x]
    return P, psi, a, z['H']*rho, w, z['G']*rho, kap, beta, rho

def ratio(z, kfac=1/16, mfac=1/4, afac=1/8):
    P, psi, a, H, w, G, kap, beta, rho = build(z, kfac, mfac, afac)
    F, v = solve(P, psi, a, H, w, G, kap)
    bad = P[(w < rho) | (np.abs(F - H) > rho/2)].sum()
    if bad > mfac*beta**2*(1+1e-12): return np.inf, beta                            # hypothesis of (b) not satisfied
    c = np.abs((F*P) @ psi.T)
    return float(np.min(c/a)), beta

def climb(rng, n, N, L, steps, **kw):
    best = np.inf
    for _ in range(60):
        z = instance(rng, n, N, None, L); r, b = ratio(z, **kw)
        if r < best: best, zb = r, z
    if not np.isfinite(best): return np.inf
    sig = .5
    for t in range(steps):
        z = {k: (np.array(v, copy=True) if isinstance(v, np.ndarray) else v) for k, v in zb.items()}
        k = rng.choice(['p', 'psi', 'la', 'H', 'hole', 'hv', 'G', 'lk', 'lrho'])
        if k == 'lrho': z[k] = z[k] + sig*rng.normal()
        elif k in ('p', 'lk'): z[k] = np.abs(z[k]*np.exp(sig*rng.normal(size=z[k].shape))) + 1e-9
        elif k in ('hole', 'hv'): z[k] = np.clip(z[k] + sig*rng.normal(size=z[k].shape), 0, 1)
        else: z[k] = z[k] + sig*rng.normal(size=z[k].shape)*(rng.uniform(size=z[k].shape) < .4)
        r, b = ratio(z, **kw)
        if r < best: best, zb = r, z
        elif t % 100 == 99: sig = max(.02, sig*.8)
    return best

if __name__ == '__main__':
    print('Curated by Paata Ivanisvili'); t0 = time.time(); rng = np.random.default_rng(139)
    res = []
    for n, N, L in [(1, 3, 1), (2, 4, 1), (2, 6, 2), (3, 5, 2), (4, 7, 3), (5, 8, 2), (6, 9, 3)]:
        r = min(climb(rng, n, N, L, 1500) for _ in range(6)); res.append(r)
        print('hypotheses of the lemma: n=%d functions, %d atoms, %d penalties: smallest ratio |(F*,psi_j)|/a_j = %.4f' % (n, N, L, r), flush=True)
    print('no violation of the lemma (all ratios >= 1):', min(res) >= 1 - 1e-9)
    for name, kw in [('penalties up to 4 beta^2 instead of beta^2/16', dict(kfac=4.)), ('bad set of measure up to 4 beta^2 instead of beta^2/4', dict(mfac=4.)), ('a_j up to 4 beta rho instead of beta rho/8', dict(afac=4.))]:
        r = min(climb(rng, n, N, L, 1500, **kw) for n, N, L in [(2, 4, 1), (3, 5, 2), (4, 7, 3)] for _ in range(3))
        print('control, %s: smallest ratio %.4f' % (name, r), flush=True)
    print('time %.0f s' % (time.time() - t0))
