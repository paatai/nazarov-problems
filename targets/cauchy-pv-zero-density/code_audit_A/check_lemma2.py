# Curated by Paata Ivanisvili
# Lemma 2 (evidence only).  mu = sum of positive atoms a_i (all off W), W = zeros of C mu, eta computed exactly
# (closed discs; the suprema are attained at the jumps t = |a_i - y|).  chi = (4/pi)(1-|x|^2)^3_+, so P(t)=1-(1-t^2)^4, a_chi = 2.
# Checked for random z, s:  far part |sum_{far} k_a(z) - C_{4d} mu(y)| <= (8/3) int_4^infty v^-2 eta(vd) dv ;
#   near part <= 32 a_chi eta(4d) ;  |C nu_s(z)| <= omega(Phi(z)+s) ;  nu_s(C) = mu(C).   Reported: the largest ratios (must be <= 1).
import numpy as np
rng = np.random.default_rng(2)
ACH = 2.0
def P(t): return 1-np.maximum(1-t*t, 0)**4
def run(a, m, W, trials=4000):
    J = []                                            # (t, sup value attained from t on)
    for y in W:
        o = np.argsort(np.abs(a-y)); t = np.abs(a-y)[o]; mm = m[o]; k = mm/(y-a[o])
        cum = np.cumsum(mm); tail = np.append(np.cumsum(k[::-1])[::-1][1:], 0)     # C_t mu(y) for t = t_i (closed disc removed)
        J += list(zip(t, np.maximum(cum/t, np.abs(tail))))
        J.append((0.0, abs(k.sum())))                 # numerically zero: y is a zero of C mu
    J.sort(); T = np.array([j[0] for j in J]); E = np.maximum.accumulate([j[1] for j in J])
    def eta(s): return E[np.searchsorted(T, s, side='right')-1]
    def tailint(d):                                   # int_4^infty v^-2 eta(vd) dv = d int_{4d}^infty eta(t) t^-2 dt
        i = np.searchsorted(T, 4*d, side='right'); e = np.concatenate([[4*d], T[i:], [np.inf]]); v = np.concatenate([[eta(4*d)], E[i:]])
        return d*(v*(1/e[:-1]-np.append(1/e[1:-1], 0))).sum()
    best = np.zeros(3)
    PhiA = np.abs(a[:, None]-W[None, :]).min(1)
    for _ in range(trials):
        s = 10**rng.uniform(-6, 0); r = (PhiA+s)/4
        y0 = W[rng.integers(len(W))] if rng.random() < .7 else a[rng.integers(len(a))]
        z = y0+10**rng.uniform(-6, .5)*np.exp(2j*np.pi*rng.random())
        D = np.abs(z-W); y = W[D.argmin()]; d = D.min()+s
        with np.errstate(divide='ignore', invalid='ignore'): k = np.where(z == a, 0, P(np.abs(z-a)/r)/(z-a))
        far = np.abs(a-y) > 4*d; F = (k[far]*m[far]).sum(); N = np.abs((k[~far]*m[~far]).sum()); C4 = (m[far]/(y-a[far])).sum()
        om = (1+32*ACH)*eta(4*d)+8/3*tailint(d)
        best = np.maximum(best, [abs(F-C4)/(8/3*tailint(d)), N/(32*ACH*eta(4*d)), abs(F+(k[~far]*m[~far]).sum())/om])
    return best
def zeros(a, m):
    p = np.zeros(len(a), complex)
    for i in range(len(a)): p += m[i]*np.poly(np.delete(a, i))
    z = np.roots(p)
    for _ in range(50):
        f = (m/(z[:, None]-a)).sum(1); g = -(m/(z[:, None]-a)**2).sum(1); z = z-f/g
    return z[np.abs((m/(z[:, None]-a)).sum(1)) < 1e-9*(m/np.abs(z[:, None]-a)).sum(1)]
tot = np.zeros(3)
for k in range(40):
    n = int(rng.integers(3, 14)); a = rng.standard_normal(n)+1j*rng.standard_normal(n); m = 10**rng.uniform(-3, 1, n)
    if k % 2: a[1] = a[0]+1e-3*np.exp(1j*rng.random()); a[2] = a[0]+1e-5j            # strong concentration near a[0]
    Z = zeros(a, m); W = Z if k % 3 else Z[:max(1, len(Z)//2)]
    b = run(a, m, W); tot = np.maximum(tot, b)
print('atomic mu, 40 configurations x 4000 (z,s): max ratios far %.4f  near %.4f  total %.4f' % tuple(tot))
# W = net of a disc inside the hole of a ring (C mu = 0 there up to 1e-13): positive-area W with mu(W) = 0
N = 400; a = np.exp(2j*np.pi*np.arange(N)/N); W = np.array([.45*np.sqrt((i+.5)/60)*np.exp(2.399963j*i) for i in range(60)])
print('ring, W = net of a disc in the hole:          max ratios far %.4f  near %.4f  total %.4f' % tuple(run(a, np.ones(N)/N, W, 4000)))
