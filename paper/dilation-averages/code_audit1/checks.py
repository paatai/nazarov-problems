# Curated by Paata Ivanisvili
# Attempts to refute steps of "duality and averages over segments" (N104), auditor 1. Evidence only.
import numpy as np
rng = np.random.default_rng(4)

# 1. Lemma 2.2: a^(1/3) * | |{t in I: frac(a t^2+b t+c) < lam}| - lam |I| | <= 7
def meas(a, b, c, lam, lo, hi):
    # exact: breakpoints phi = k and phi = k + lam, plus the vertex
    ts = [lo, hi]
    v = -b/(2*a)
    if lo < v < hi: ts.append(v)
    vals = [a*t*t+b*t+c for t in ts]
    k0, k1 = int(np.floor(min(vals)))-1, int(np.ceil(max(vals)))+1
    ks = np.arange(k0, k1+1)
    for off in (0., lam):
        d = b*b-4*a*(c-ks-off); d = d[d >= 0]
        for s in (-1, 1):
            ts.extend(((-b+s*np.sqrt(d))/(2*a)).tolist())
    ts = np.unique(np.clip(ts, lo, hi)); m = (ts[1:]+ts[:-1])/2
    f = np.mod(a*m*m+b*m+c, 1.)
    return np.sum((ts[1:]-ts[:-1])[f < lam])
worst = 0
for _ in range(40000):
    a = 10**rng.uniform(0, 5); b = -2*a*rng.uniform(-.5, 1.5); c = rng.uniform()
    lam = rng.uniform(); lo, hi = np.sort(rng.uniform(size=2))
    if rng.random() < .3: lo, hi = 0., 1.
    worst = max(worst, abs(meas(a, b, c, lam, lo, hi)-lam*(hi-lo))*a**(1/3))
print(f"Lemma 2.2: largest a^(1/3)*error = {worst:.3f} (bound 7)")

# 2. Lemma 4.2: one segment, kappa-affine and other monotone kappa-concave densities, random closed sets
def Phi(k, r, d): return r**d if k == 0 else (d*r**k+1-d)**(1/k)
bad, close = 0, 1.
for _ in range(20000):
    d = rng.uniform(.02, .98); k = rng.choice([0., .5, .3, -.5, -2., -8., 1.])
    M = 4000; u = (np.arange(M)+.5)/M
    if k == 1: psi = np.ones(M)
    else:
        q = np.exp(rng.uniform(-3, 5)); 
        psi = np.exp(-q*u) if k == 0 else ((1+q*(1-u))**((1-k)/k) if k > 0 else (1/q+u)**((1-k)/k))
    psi = psi/psi.sum(); N = np.concatenate([[1.], 1-np.cumsum(psi)])   # N[i] = nu((i/M, 1])
    F = np.zeros(M, bool)
    for _ in range(rng.integers(1, 5)):
        i, j = np.sort(rng.integers(0, M, 2)); F[i:j+1] = True
    if rng.random() < .3: F[rng.integers(0, M):] = True
    i0 = int(np.argmax(F)); Z = psi[F].sum(); Y = N[i0]
    x = d*i0; i = int(x); Nd = N[i]+(x-i)*(N[min(i+1, M)]-N[i])
    val = 1-Nd+d*(Y-Z)
    if val > 1-Phi(k, Z, d)+2e-3: bad += 1
    if Z < .999: close = min(close, (1-Phi(k, Z, d)-val)/(1-Z))
print(f"Lemma 4.2: violations {bad} of 20000; smallest (bound-value)/(1-Z) = {close:.5f} (discretization 1/4000)")

# 3. Remark 3 of the panel: q(rho) increases, q(1) = delta_1; the core condition for points near the circle
mx = 0.
for _ in range(200000):
    n = rng.integers(1, 30); d, s = rng.uniform(.01, .99, 2)
    x = np.sort(rng.uniform(1e-3, 1-1e-9, 2)); G = lambda y: 1-(1-y)**n
    mx = max(mx, G(d*x[0])/G(x[0])-G(d*x[1])/G(x[1]))
print(f"Remark 3: largest decrease of q on random pairs = {mx:.2e}")
wr = 0.
for n in (2, 3, 7):
    for d in (.2, .5, .8):
        for s in (.1, .5, .9):
            un = 1-d+d*s; d1 = (1-un**n)/(1-s**n)
            for R in (50., 1e4):
                # worst single gap below rho = r(h): E = [tau(rho-d(rho-s)), h]
                for h in np.linspace(.02, 1, 40):
                    rho = (s**n+h*(1-s**n))**(1/n); lo = ((rho-d*(rho-s))**n-s**n)/(1-s**n)
                    sig = 10**rng.uniform(-6, 0)            # slope of the chord at the circle
                    tau = lambda y: -R*sig+np.sqrt(R*R*sig*sig+2*R*y+y*y)  # |e0+tau v| = R+y
                    for y in (h, min(1, h*1.3), 1.):
                        if y >= h: wr = max(wr, (tau(h)-tau(lo))/tau(y)/d1)
print(f"Remark 3: largest (missing share)/delta_1 on chords = {wr:.6f}")
