# Curated by Paata Ivanisvili
# Random sets and random log-concave measures: lower bounds for the quotient mu(A)/mu(A^sharp)^delta (Theorem 1.3(i) says >= 1).
import numpy as np, sys, time
from exact_sharp import Mu
from fast_sharp import core
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); t0 = time.time()
low = []; nonempty = 0
for it in range(N):
    delta = rng.choice([.05, .1, .25, .5, .75, .9, .95]) if rng.random() < .7 else rng.uniform(.02, .98)
    m = rng.integers(1, 7); x = np.sort(rng.random(2*m)); w = rng.random()**2
    B = [(float(a), float(a+(b-a)*w)) for a, b in zip(x[::2], x[1::2])]
    if rng.random() < .3: B[0] = (0.0, B[0][1])
    k = rng.integers(1, 4); s = rng.normal(0, 10**rng.uniform(-1, 1.7), k)
    mu = Mu([(float(-si*rng.random()), float(si)) for si in s]) if rng.random() < .8 else Mu([(0.0, 0.0)])
    c = core(B, delta); mc = sum(mu.mass(a, b) for a, b in c); e = [0.0]+[t for iv in B for t in iv]+[1.0]; mA = sum(mu.mass(e[i], e[i+1]) for i in range(0, len(e), 2) if e[i+1] > e[i]); Q = mA/mc**delta if mc > 0 else np.inf
    if mc > 0: nonempty += 1; low.append((float(Q), float(delta), B, c, float(mc)))
low.sort(key=lambda t: t[0]); mid = [t for t in low if .02 < t[4] < .98]
print(f"seed {sys.argv[1]}: sets {N}, with nonempty core {nonempty}, smallest quotients {[round(t[0], 9) for t in low[:5]]}, quotients below 1-1e-12: {sum(t[0] < 1-1e-12 for t in low)}; with 0.02 < mu(core) < 0.98: {len(mid)} sets, smallest {[round(t[0], 6) for t in mid[:4]]}, {time.time()-t0:.0f}s")
print("   smallest with nontrivial core: delta %.3f, mu(core) %.4f, B %s" % (mid[0][1], mid[0][4], [(round(p,4), round(q,4)) for p, q in mid[0][2]]))
