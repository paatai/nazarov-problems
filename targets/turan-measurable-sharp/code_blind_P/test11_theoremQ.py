# Curated by Paata Ivanisvili
# Test 11: ingredients of Theorem Q (products with ARBITRARY real h_k, constant 4).
# omega = arcsine law of [0,1]; v = sin^2(th/2), th uniform on (0,pi).
import numpy as np
rng = np.random.default_rng(12)
n = 400000; th = (np.arange(n)+.5)*np.pi/n; v = np.sin(th/2)**2; sq = np.sqrt(v*(1-v))
# (a) omega{|v-v1| < r sqrt(v(1-v))} = (2/pi) arctan r
w = 0.
for _ in range(400):
    v1, r = rng.choice([rng.random(), 0., 1.]), 10**rng.uniform(-2, 1.5); w = max(w, abs((np.abs(v-v1) < r*sq).mean()-2/np.pi*np.arctan(r)))
print("(a) max |omega-measure - (2/pi)arctan r| =", w)
# (b) X = int max_j log^+(K_j/|v-v_j|) domega <= F(kappa), kappa = sum K_j
F = lambda k: 2*np.sqrt(8*k/(np.pi*np.e)) if k <= np.pi*np.e/8 else np.log(8*np.e*k/np.pi)
worst = -9; vv = v[::20]
for _ in range(20000):
    m = rng.integers(1, 9); K = 10**rng.uniform(-3, 1)*rng.random(m); c = np.sin(np.pi/2*rng.random(m))**2 if rng.random() < .5 else rng.random(m)
    if rng.random() < .3: c[0] = 0; c[-1] = 1
    X = np.log(np.maximum(1, (K[None]/np.abs(vv[:, None]-c[None])).max(1))).mean(); worst = max(worst, X-F(K.sum()))
print("(b) max of X - F(kappa) =", worst)
# (c) P(K,v1) <= P(K,0)
worst = -9
for _ in range(3000):
    K, v1 = 10**rng.uniform(-2.5, .3), rng.random(); P = lambda c: np.log(np.maximum(1, K/np.abs(vv-c))).mean(); worst = max(worst, P(v1)-P(0.))
print("(c) max of P(K,v1)-P(K,0) =", worst)
# (d) the two final inequalities, s=0.36, zeta in (0,1/2]
s = .36; z = np.linspace(1e-4, .5, 5001); eta = np.where(z > s, np.log(np.sin(np.pi*z)/np.sin(np.pi*s)), 0); mn = np.minimum(z, s)
Pk = np.array([np.log(np.maximum(1, k/vv)).mean() for k in (mn/(1+z))[::50]])
print("(d) max eta+2P(c0) =", (eta[::50]+2*Pk).max(), "; max eta+2 sqrt(8k/(pi e)), k=3min(z,s)/(2+z):", (eta+2*np.sqrt(8*3*mn/(2+z)/np.pi/np.e)).max(), "; log 4 =", np.log(4))
# (e) Theorem Q for one factor: split measure at t0, random unions of intervals, random h (zero sets on and off E)
N = 40000; t = (np.arange(N)+.5)/N; worst = 9
for _ in range(12000):
    t0 = rng.choice([rng.random(), 0., 1., .5]); d = 10**rng.uniform(-1.3, .7); k = rng.integers(1, 6)
    en = np.sort(np.concatenate([rng.random(2*k-2), [0, 1]]) if rng.random() < .3 else rng.random(2*k)); x = rng.choice(en) if rng.random() < .6 else rng.random()
    E = np.zeros(N, bool)
    if rng.random() < .5:                                    # E = neighbourhood of the zeros
        E = np.abs((t-x+d/2) % d-d/2) < d/2*rng.random()**2
    else:
        for a, b in en.reshape(-1, 2): E |= (t > a) & (t < b)
    be = E.mean()
    if be < .01: continue
    S = np.abs(np.sin(np.pi*(t-x)/d)); S0 = abs(np.sin(np.pi*(t0-x)/d))
    if S0 < 1e-6: continue
    g = np.log(np.minimum(1, np.maximum(S, 1e-9)/S0)); V = 0.
    for side in (t < t0, t > t0):
        e = np.flatnonzero(E & side); q = e.size
        if q: V += q/N/be*np.sum(np.diff(2/np.pi*np.arcsin(np.sqrt(np.arange(q+1)/q)))*g[e])
    worst = min(worst, V-np.log(be/4))
print("(e) min over 12000 random (E,t0,h,x) of int log|f/f(t0)| dmu - log(|E|/4) =", worst)
