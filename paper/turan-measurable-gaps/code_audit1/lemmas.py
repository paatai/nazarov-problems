# Curated by Paata Ivanisvili
# Attempts to refute Lemmas 3.2, 2.3 and 3.3 of turan-measurable-gaps (paper audit 1).
import numpy as np, mpmath as mp
rng = np.random.default_rng(129); mp.mp.dps = 60
# Lemma 3.2: explicit univalent G with a holomorphic branch of F
def koebe(th): w = np.exp(1j*th); return lambda z, s: np.log(1 - w*w*z*s) - 2*np.log(1 - w*z) - 2*np.log(1 - w*s)       # G = z/(1-wz)^2
def quad(c): return lambda z, s: np.log(1 + c*(z + s))                                                                 # G = z + c z^2, |c| <= 1/2
def moeb(c): return lambda z, s: -np.log(1 - c*z) - np.log(1 - c*s)                                                    # G = z/(1-cz)
def oddk(th): w = np.exp(1j*th); return lambda z, s: np.log(1 + w*w*z*s) - np.log(1 - w*w*z*z) - np.log(1 - w*w*s*s)   # G = z/(1-w^2 z^2)
best = {}
for trial in range(40000):
    k = rng.integers(2, 6); R = 1 - 10.0**rng.uniform(-3, -.1); z = R*np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k)); real = rng.random() < .3
    if real: z = R*rng.uniform(-1, 1, k) + 0j
    g = rng.normal(size=k) + (0 if real else 1j)*rng.normal(size=k); g -= g.mean(); d = g.copy() if rng.random() < .4 else rng.normal(size=k) + 1j*rng.normal(size=k); d = d - d.mean(); th = 0 if real else 2*np.pi*rng.random()
    if not real and rng.random() < .4: d = np.conj(g); z = np.abs(z)*np.exp(-1j*th)*np.sign(rng.normal(size=k))
    name, F = [('koebe', koebe(th)), ('z+cz^2', quad(.5*np.exp(2j*np.pi*rng.random()))), ('moebius', moeb(.999*np.exp(2j*np.pi*rng.random()))), ('odd', oddk(th))][rng.integers(0, 4)]
    Q = lambda a: (np.outer(a, a.conj())*-np.log(1 - np.outer(z, z.conj()))).sum().real; B = (np.outer(g, d)*F(z[:, None], z[None, :])).sum(); q = np.sqrt(Q(g)*Q(d))
    if q > 1e-9: best[name] = max(best.get(name, 0), abs(B)/q)
print('Lemma 3.2: largest |bilinear form| / (Q Q)^(1/2):', {k: round(float(v), 6) for k, v in best.items()})
def nullfun(L, zs):                                    # q in H_Lambda with the given (distinct) zeros, by cofactors
    n = len(L); A = mp.matrix(n - 1, n)
    for i, z in enumerate(zs):
        for j, l in enumerate(L): A[i, j] = mp.expj(l*z)
    c = []
    for j in range(n):
        M = mp.matrix(n - 1, n - 1)
        for i in range(n - 1):
            for k in range(n - 1): M[i, k] = A[i, k if k < j else k + 1]
        c.append((-1)**j*mp.det(M) if n > 1 else mp.mpf(1))
    return c
def ev(L, c, z, d=0): return sum(cj*(1j*l)**d*mp.expj(l*z) for l, cj in zip(L, c))
# Lemma 2.3: zeros in the strip 0 < Re z < l; Re q'/q >= 0 on Re z = l
low = mp.inf
for trial in range(250):
    n = int(rng.integers(2, 8)); h = rng.uniform(.3, .999)*np.pi; gaps = h*np.where(rng.random(n - 1) < .5, 1, rng.random(n - 1)); L = np.concatenate([[0], np.cumsum(gaps)]) - rng.uniform(0, 5)
    zs = rng.random(n - 1) + 1j*rng.normal(size=n - 1)*(0 if rng.random() < .3 else rng.uniform(0, 2)); L = [mp.mpf(float(x)) for x in L]; c = nullfun(L, [mp.mpc(complex(z)) for z in zs])
    for y in list(rng.normal(size=6)*2) + [float(z.imag) for z in zs]:
        w = mp.mpc(1, y); v = mp.re(ev(L, c, w, 1)/ev(L, c, w)); low = min(low, v)
print('Lemma 2.3: smallest Re q\'/q on the right line:', mp.nstr(low, 6), '(claimed >= 0)')
# Lemma 3.3: derivative of log|q_s(x)/q_s(x*)| in s, all points in [0,1]
def sign_test(H, sym, trials):
    worst = -mp.inf; bad = 0
    for trial in range(trials):
        n = int(rng.integers(2, 8)); g = H*np.where(rng.random(n - 1) < .5, 1, rng.random(n - 1)); g = np.maximum(g, g[::-1]) if sym else g; L = np.concatenate([[0], np.cumsum(g)]); L = L - (L[-1]/2 if sym else 0); L = [mp.mpf(float(x)) for x in L]
        p = rng.random(n + 1); 
        if rng.random() < .5: p = np.round(p*4)/4 + rng.normal(size=n + 1)*1e-3
        p = np.clip(p, 0, 1); T = [mp.mpf(float(v)) for v in p[:n - 2]]; xs, x, s = sorted([p[n - 2], p[n - 1]]) + [p[n]]
        if min(abs(xs - x), abs(s - x), abs(s - xs)) < 1e-6 or len(set(p)) < n + 1: continue
        d = mp.mpf(10)**-20; f = lambda t: (lambda c: mp.log(abs(ev(L, c, mp.mpf(float(x)))/ev(L, c, mp.mpf(float(xs))))))(nullfun(L, T + [t])); s0 = mp.mpf(float(s)); D = (f(s0 + d) - f(s0 - d))/(2*d)
        want = -1 if xs < s < x else 1; rel = -D*want*min(abs(s - x), abs(s - xs)); worst = max(worst, rel); bad += rel >= 0
    return bad, mp.nstr(worst, 5)
for H, sym in ((2.19, False), (3.1415, True), (2.6, False), (3.1415, False)): print('Lemma 3.3: h(b-a) = %.4f, symmetric %s: (violations, largest wrong-sign value) =' % (H, sym), sign_test(H, sym, 250))
