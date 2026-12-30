# Curated by Paata Ivanisvili
# Test 4: (a) an earlier version of Lemma 6, (b) Lemma 4, (c) Lemma 5 of the report, each on random data (a violation would be printed as a positive excess).
import numpy as np
rng = np.random.default_rng(11)
# (a) Lemma (one factor, short interval): h L <= 2 pi/3, x chosen as in the proof.
worst = -9
for _ in range(20000):
    L = 1.0; h = 2*np.pi/3 * (1 if rng.random() < .3 else rng.random()); r = np.exp(rng.normal(0, .2)) if rng.random() < .5 else 1.0
    phi = rng.uniform(0, 2*np.pi) if rng.random() < .5 else h*rng.uniform(-.5, 1.5); t0 = rng.random()
    t = np.linspace(0, 1, 801); S = np.abs(np.sin((h*t - phi)/2)); z = r*np.exp(1j*phi)
    k = np.round((h*.5 - phi)/(2*np.pi)); xs = (phi + 2*np.pi*np.arange(k-2, k+3))/h; xs = xs[(xs >= 0) & (xs <= 1)]
    if len(xs): x = xs[0]
    else:
        j = np.argmax(S); x = 0.0 if j == len(t)-1 else (1.0 if j == 0 else .5)
    lhs = np.abs(np.exp(1j*h*t0) - z)*np.abs(t - x); rhs = np.abs(np.exp(1j*h*t) - z); worst = max(worst, (lhs - rhs).max())
print("(a) one factor, hL<=2pi/3: max of |e(t0)-z||t-x|/L - |e(t)-z| =", worst)
# (b) circle: min(1,|sin((t-f)/2)|/sin(f/2)) >= sin(|F cap (t,f)|/2)
worst = -9
for _ in range(20000):
    m = rng.integers(1, 6); en = np.sort(rng.uniform(0, 2*np.pi, 2*m)); 
    if rng.random() < .3: en[0] = 0; en[-1] = 2*np.pi
    U = lambda t: sum(np.clip(t, a, b) - a for a, b in en.reshape(-1, 2))
    f = rng.uniform(0, 2*np.pi); t = np.linspace(1e-9, 2*np.pi-1e-9, 500)
    lhs = np.sin(np.abs(U(t) - U(f))/2); rhs = np.minimum(1, np.abs(np.sin((t-f)/2))/np.sin(f/2)); worst = max(worst, (lhs-rhs).max())
print("(b) circle factor: max of sin(|u-tau|/2) - min(1,ratio) =", worst)
# (c) Lemma (arc): zeros on the circle, max over the arc |u|<=e/2 of |Q| >= 2 sin(e/4)^M; ratio must be >= 1
def ratio(tau, e, n=4001):
    u = np.linspace(-e/2, e/2, n); v = np.log(np.abs(2*np.sin((u[:, None]-tau[None, :])/2)) + 1e-300).sum(1).max()
    return v - np.log(2) - len(tau)*np.log(np.sin(e/4))
mn = 9
for _ in range(20000):
    M = rng.integers(1, 12); e = rng.uniform(.01, 6.28)
    if rng.random() < .5: tau = rng.uniform(-e/2, e/2, M)
    else: tau = 2*np.arcsin(np.sin(e/4)*np.cos(np.pi*(np.arange(M)+.5)/M)) + rng.choice([0, 1e-3, 1e-2, .1])*rng.normal(0, 1, M) + rng.choice([0, .01, .1])*rng.normal()
    mn = min(mn, ratio(tau, e, 1001))
print("(c) arc lemma: min of log(max|Q| / (2 sin^M(e/4))) =", mn)
for M in (2, 3, 5):
    for e in (1.0, 3.0, 5.5):
        best = 9
        for st in range(6):
            x = rng.uniform(-e/2, e/2, M); fx = ratio(x, e, 801); sg = .3*e
            for it in range(1500):
                y = x + sg*rng.normal(0, 1, M); fy = ratio(y, e, 801)
                if fy < fx: x, fx, sg = y, fy, sg*1.3
                else: sg = max(sg*.95, 1e-6)
            best = min(best, fx)
        print(f"    minimised over zeros: M={M} e={e}: log ratio = {best:.6f}")
