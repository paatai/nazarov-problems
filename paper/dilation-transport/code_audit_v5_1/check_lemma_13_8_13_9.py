# Curated by Paata Ivanisvili
# Brute-force test of Lemma 13.8 (bound 5 sqrt(eps)) and of the uniformity in tau of Lemma 13.9(b).
# The measure of {r in I : 0 < frac(((r-r0)^2+c0)/eps + tau) < a} is computed exactly from the breakpoints.
import numpy as np
rng = np.random.default_rng(1)

def measure(r1, r2, r0, c0, eps, tau, a):
    # exact measure of {r in [r1,r2]: 0<frac(q(r))<a}, q(r)=((r-r0)^2+c0)/eps+tau
    tot = 0.0
    for lo, hi in ((max(r1, r0), r2), (max(2*r0-r2, r0), 2*r0-r1)):   # right part and reflected left part
        if hi <= lo:
            continue
        qlo = ((lo-r0)**2+c0)/eps+tau
        qhi = ((hi-r0)**2+c0)/eps+tau
        k = np.arange(np.floor(qlo), np.floor(qhi)+1)
        s = np.clip(k, qlo, qhi); e = np.clip(k+a, qlo, qhi)
        inv = lambda q: np.sqrt(np.maximum((q-tau)*eps-c0, 0.0))
        tot += np.sum(np.maximum(inv(e)-inv(s), 0.0))
    return tot

worst = 0.0; tested = 0
for it in range(200000):
    eps = 10**rng.uniform(-5, 1)
    a = rng.uniform(0, 1)
    tau = rng.uniform(-3, 3)
    c0 = 0.0 if rng.random() < .3 else 10**rng.uniform(-3, 2)
    r0 = 0.0
    typ = rng.integers(3)
    if typ == 0:   # through the foot point
        r1 = -rng.uniform(0, 5)*np.sqrt(eps); r2 = rng.uniform(0, 5)*np.sqrt(eps)
    elif typ == 1: # short, far away
        r1 = rng.uniform(0, 3); r2 = r1 + rng.uniform(0, 3)*np.sqrt(eps)
    else:
        r1 = rng.uniform(-2, 2); r2 = r1 + rng.uniform(0, 2)
    if (abs(r1)+abs(r2))**2/eps > 2e5:
        continue
    tested += 1
    m = measure(r1, r2, r0, c0, eps, tau, a)
    d = abs(m-a*(r2-r1))/np.sqrt(eps)
    worst = max(worst, d)
print('tested cases (cases with more than about 2e5 periods are skipped):', tested)
print('largest |mes - a mes(J)|/sqrt(eps) in random tests: %.4f (Lemma 13.8 claims <= 5)' % worst)
