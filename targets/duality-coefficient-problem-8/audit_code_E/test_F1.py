# Curated by Paata Ivanisvili
# Lemma F1 (steps beta = T - level, random signs, no logarithm): simulation with adversarial errors, real and complex scalars.
import numpy as np
rng = np.random.default_rng(11)
def simulate(u0, pi, T, s, eta, err, phase, K=300):
    n = len(pi); M = int(np.ceil(80*T**2/s**2)); u = np.tile(u0.astype(complex), (K, 1)); U = np.abs(u) < T-s
    cost = np.zeros(K); q = np.zeros(K); last = np.zeros(K); steps = 0
    for p in range(M+1):
        lev = np.abs(u); act = U.any(axis=1)
        if not act.any(): break
        steps = p+1
        beta = np.where(U, (T-lev) if p < M else (T+lev), 0.0)
        nb = np.sqrt((pi*beta**2).sum(1)); cost += nb
        if p < M: q += nb**2
        else: last += nb**2
        if err == 'less': d = -beta
        elif err == 'more': d = beta.copy()
        elif err == 'outer': d = np.where(U, 0.0, 1.0)
        elif err == 'nearT': d = np.where(U, 0.0, np.exp(-20*np.abs(lev-T)))
        elif err == 'one': d = np.zeros((K, n)); d[np.arange(K), rng.integers(n, size=K)] = 1.0
        elif err == 'stop': d = np.where(U, -(s/2+1e-9), 0.0)      # keeps finishing rows just below the exit level
        else: d = rng.normal(size=(K, n))
        nd = np.sqrt((pi*d**2).sum(1)); d = d*np.where(nd > 0, eta*nb/np.where(nd > 0, nd, 1), 0)[:, None]
        d = np.maximum(d, -beta)
        base = np.where(lev > 0, u/np.where(lev > 0, lev, 1), 1.0)
        if phase == 'real': ph = np.where(rng.random((K, n)) < 0.5, 1.0, -1.0)
        elif phase == 'orth': ph = np.full((K, n), 1j)
        else: ph = np.exp(2j*np.pi*rng.random((K, n)))
        th = np.where(rng.random(K) < 0.5, 1.0, -1.0)[:, None]
        u = u+th*(beta+d)*ph*base
        U = U & (np.abs(u) < T-s/2) if p < M else np.zeros_like(U)
    D1 = (pi*np.maximum(T-np.abs(u), 0)**2).sum(1)
    return D1, q, last, cost, steps
print('phase err  factor=s/(eta^2 T)  s   max (E D(w\')-D(w))/(sY)  max Q/(TY)  max E R s/(22 T^1.5 Y^.5)  max steps')
for factor in (80, 8, 2):
    for phase in ('real', 'orth', 'rand'):
        for err in ('less', 'more', 'outer', 'nearT', 'one', 'stop', 'gauss'):
            w = [-9, 0, 0, 0]
            for s in (0.5, 0.2, 0.1):
                T = 1.0; eta = np.sqrt(s/(factor*T))
                for rep in range(3):
                    n = 40; pi = rng.dirichlet(np.ones(n)*rng.choice([0.3, 3])); mix = rng.random()
                    lv = np.where(rng.random(n) < mix, (T-s)*rng.random(n)**rng.choice([0.2, 1]), T-s+rng.random(n)*1.5*s)
                    S = lv < T-s
                    if not S.any(): continue
                    Y = np.sum(pi[S]*(T-lv[S])); D = np.sum(pi*np.maximum(T-lv, 0)**2)
                    D1, q, last, cost, st = simulate(lv, pi, T, s, eta, err, phase)
                    w = [max(w[0], (D1.mean()-D)/(s*Y)), max(w[1], q.mean()/(T*Y)), max(w[2], cost.mean()*s/(22*T**1.5*np.sqrt(Y))), max(w[3], st)]
            print(f'{phase} {err:6s} {factor:3d}  {w[0]:7.3f} {w[1]:6.3f} {w[2]:6.3f} {w[3]:6d}')
            if factor == 80: assert w[0] <= -0.675 and w[1] <= 5 and w[2] <= 1
