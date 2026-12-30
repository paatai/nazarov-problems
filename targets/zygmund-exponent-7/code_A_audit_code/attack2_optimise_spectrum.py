# Curated by Paata Ivanisvili
# N133, Theorem B: the spectrum itself is optimised (random local search, multiplicative and additive moves), the set H by alternating maximisation.
# Output: largest log K found, compared with n*rho.
import numpy as np, sys, time
import attack1_structured as a1
def val(lam, rho, N, starts, rng):
    lam = np.sort(lam-lam.min()); t, Q = a1.basis(lam, N); b = (-9, -9)
    S = a1.start_sets(t, rho, rng)
    for s in starts:
        K, ks = a1.ascend(Q, t, rho, S[s], it=25)
        if np.log(K) > b[0]: b = (np.log(K), np.log(max(ks, 1e-9)))
    return b
if __name__ == '__main__':
    seed, n, rho, T = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    rng = np.random.default_rng(seed); N = 6000; starts = ('interval', 'holes17', 'multi')
    kind = seed % 4
    lam = {0: np.arange(n)*.2, 1: np.sort(np.exp(rng.uniform(np.log(.05), np.log(300), n))), 2: a1.spectra(16)['2scale'][:n]*1., 3: rng.uniform(0, 10, n)}[kind]
    best = val(lam, rho, N, starts, rng); t0 = time.time(); it = 0
    while time.time()-t0 < T:
        it += 1; mu = lam.copy(); r = rng.random()
        if r < .4: i = rng.integers(n); mu[i] += rng.normal()*10**rng.uniform(-1.5, 1)
        elif r < .7: mu = mu*np.exp(rng.normal(size=n)*10**rng.uniform(-2.5, -.5))
        elif r < .85: mu = mu*np.exp(rng.normal()*.2)
        else: i = rng.integers(n); mu[i] = mu[rng.integers(n)]+rng.normal()*10**rng.uniform(-1.5, 1)
        if np.ptp(mu) > N/5/6: continue
        v = val(mu, rho, N, starts, rng)
        if v[0] > best[0]: best, lam = v, mu
    lam = np.sort(lam-lam.min())
    print(f'seed={seed} n={n} rho={rho} n*rho={n*rho:.2f}: log K2={best[0]:.3f} (ratio {best[0]/(n*rho):.2f}), log Ksup={best[1]:.3f}; {it} steps; spectrum '+' '.join(f'{x:.2f}' for x in lam), flush=True)
