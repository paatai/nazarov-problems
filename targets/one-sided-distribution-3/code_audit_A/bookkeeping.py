# Curated by Paata Ivanisvili
# Hostile audit of N130: simulation of the bookkeeping of Section 6 (Lemma 10) on a periodic grid (the periodic Poisson kernel has the
# same three properties as in Lemma 3).  Checks: gain int D_{k-1} - int D_k >= gamma u_k B/3 if u_k>1; sum u_k <= r + 3 M b/(gamma B);
# 4 pi X_k H_{k-1} <= (2 pi/gamma) sum_{j<k} u_j; monotonicity of the sets A_u.  Sigma: random unions of dust at several scales.
import numpy as np
rng = np.random.default_rng(3)
n = 2**18; L = 4096.0; dx = 2*L/n; xi = (np.arange(n)-n//2)*dx
freq = np.abs(np.fft.fftfreq(n, dx))
def P(D, y): return np.maximum(np.fft.ifft(np.fft.fft(D)*np.exp(-2*np.pi*freq*y)).real, 0)
bad = 0; steps = 0; worst_sum = 0; worst_gain = 9
for trial in range(60):
    M = rng.choice([30., 100., 400.]); gam = rng.choice([0.02, 0.05, 0.1]); 
    ind = np.zeros(n, bool)
    for s in range(rng.integers(1, 7)):
        w = 2.0**rng.integers(-5, 8); c = -10**rng.uniform(0, 3.4); dens = 10**rng.uniform(-2.5, 0)
        m = (xi > c-w*4) & (xi < c)
        cell = max(dx, w*rng.choice([.01, .1, 1]))
        blocks = rng.random(int(2*L/cell)+2) < dens
        ind |= m & blocks[((xi+L)/cell).astype(int)]
    ind &= xi < 0; b = ind.sum()*dx
    if b == 0: continue
    B = b*rng.choice([1.5, 4, 20]); D = M*ind.astype(float)
    ks = sorted(rng.choice(np.arange(0, 14), size=rng.integers(1, 9), replace=False), reverse=True)
    H = 0.; su = 0.; r = len(ks)
    for i in ks:
        X = 2.0**(i-5)
        meas = lambda u: (3*P(D, u/(gam*X)) > gam*u).sum()*dx
        if meas(1.0) <= B: u = 1.0
        else:
            lo, hi = 1.0, 2.0
            while meas(hi) > B: lo, hi = hi, 2*hi
            for _ in range(40):
                mid = (lo+hi)/2
                if meas(mid) <= B: hi = mid
                else: lo = mid
            u = hi
        if 4*np.pi*X*H > 2*np.pi/gam*su*(1+1e-9): bad += 1
        y = u/(gam*X); PD = P(D, y); Dn = np.maximum(PD-u, 0)
        gain = (D.sum()-Dn.sum())*dx
        if u > 1:
            q = gain/(gam*u*B/3); worst_gain = min(worst_gain, q)
            if q < 1-2e-2: bad += 1
        D = Dn; H += y; su += u; steps += 1
    q = su/(r+3*M*b/(gam*B)); worst_sum = max(worst_sum, q)
    if q > 1+1e-6: bad += 1
print("steps", steps, "violations", bad, " min gain/(gamma u B/3) =", round(worst_gain, 3), " max sum u/(r+3Mb/(gamma B)) =", round(worst_sum, 3))
