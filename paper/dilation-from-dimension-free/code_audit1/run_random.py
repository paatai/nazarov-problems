# Curated by Paata Ivanisvili
# Random sets and random log-concave measures: lower bounds for the quotient mu(A)/mu(A^sharp)^delta (Theorem 1.3(i) says >= 1).
import numpy as np, sys, time
from exact_sharp import *
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); t0 = time.time()
low = []; nonempty = 0
for it in range(N):
    delta = rng.choice([.05, .1, .25, .5, .75, .9, .95]) if rng.random() < .7 else rng.uniform(.02, .98)
    m = rng.integers(1, 7); x = np.sort(rng.random(2*m)); w = rng.random()**2
    B = [(float(a), float(a+(b-a)*w)) for a, b in zip(x[::2], x[1::2])]
    if rng.random() < .3: B[0] = (0.0, B[0][1])
    k = rng.integers(1, 4); s = rng.normal(0, 10**rng.uniform(-1, 1.7), k)
    mu = Mu([(float(-si*rng.random()), float(si)) for si in s]) if rng.random() < .8 else Mu([(0.0, 0.0)])
    Q, c = quotient(B, delta, mu)
    if c: nonempty += 1; low.append((Q, delta, B, c))
low.sort(key=lambda t: t[0])
print(f"seed {sys.argv[1]}: sets {N}, with nonempty core {nonempty}, smallest quotients {[round(t[0], 9) for t in low[:5]]}, quotients below 1: {sum(t[0] < 1 for t in low)}, {time.time()-t0:.0f}s")
print("   smallest:", low[0])
