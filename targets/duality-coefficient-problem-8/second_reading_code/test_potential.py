# Curated by Paata Ivanisvili
# Test of (F1), (F2) and of one step of the Lemma in blind_reconstruction_E.md, with own code (evidence only).
import numpy as np
rng = np.random.default_rng(7)
def f(x, T, e):
    p = T - 16*e
    return np.where(x >= T, 0.0, np.where(x >= p, (T-x)**2/(2*e), 128*e + 16*(p-x) - 8*(p-x)**2))
w1 = w2 = wr = -np.inf
for _ in range(400):
    e = 10**rng.uniform(-6, np.log10(1/32)); T = rng.uniform(min(17.01*e, 1), 1); p = T - 16*e; n = 20000
    x = rng.uniform(-2, 2, n); h = rng.uniform(-2, 2, n)*10**rng.uniform(-6, 0, n)
    d = f(abs(x+h), T, e) + f(abs(x-h), T, e) - 2*f(abs(x), T, e) - h*h/e
    w1 = max(w1, d.max()); k = h*h/e > 1e-8; wr = max(wr, (d[k]/(h[k]*h[k]/e)).max())
    x = rng.uniform(0, p, n); h = p - x; hp = np.maximum(0, h + rng.normal(size=n)*10**rng.uniform(-6, 0.3, n)); eta = hp - h
    r = f(x, T, e) - 4*h*h + (1/(2*e)+16)*eta**2
    d = 0.5*(f(abs(x+hp), T, e) + f(abs(x-hp), T, e)) - r
    w2 = max(w2, d.max())
print('F1: largest absolute excess', w1, ', largest relative excess for h^2/eps > 1e-8:', wr, ' F2: largest absolute excess', w2)
bad = 0; worst = -np.inf
for _ in range(20000):
    m = rng.integers(2, 40); a = abs(rng.normal(size=m))**rng.uniform(.5, 3); a /= np.linalg.norm(a)
    e = 10**rng.uniform(-5, np.log10(1/32)); T = rng.uniform(17.5*e, 1); p = T-16*e
    x = np.where(rng.random(m) < .5, rng.uniform(0, p, m), p + rng.exponential(8*e, m)); hj = np.maximum(p-x, 0)
    E = (a*a*hj*hj).sum()
    if E == 0: continue
    t = rng.normal(size=m)*rng.choice([1, 0, 5], size=m)*np.where(rng.random() < .5, 1.0, x >= p); s = np.sqrt((a*a*t*t).sum())
    if s == 0: continue
    eta = t/s*np.sqrt(2*e*E); hp = np.maximum(hj+eta, 0)
    lhs = 0.5*((a*a*f(abs(x+hp), T, e)).sum() + (a*a*f(abs(x-hp), T, e)).sum()); rhs = (a*a*f(x, T, e)).sum() - 2*E
    worst = max(worst, (lhs-rhs)/E); bad += lhs > rhs + 1e-9
print('one step: violations', bad, ' largest (left - right)/E', worst)
