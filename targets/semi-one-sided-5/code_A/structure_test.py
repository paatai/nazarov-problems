# Curated by Paata Ivanisvili
# Two structural questions (double precision):
# (A) for a fixed head K, is the worst measure of mass M a single atom?  hill climbing over J atoms vs cost of one atom.
# (B) for one atom, does moving a head position down into a free place never decrease the cost?
import sys, time, math
import numpy as np
from adversary import delta_np, logcost_np, mu_hat
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
resA, resB = [], []
while time.time() - t0 < T:
    n = int(rng.integers(1, 7)); M = float(np.exp(rng.uniform(math.log(0.2), math.log(10))))
    K = sorted(rng.choice(np.arange(1, 50), n, replace=False).tolist()); Q = K[-1]
    one = logcost_np(delta_np(mu_hat(np.array([M]), np.array([0.0]), Q), Q), K)
    # (B): every single downward move into a free place
    for i, k in enumerate(K):
        for k2 in range(1, k):
            if k2 in K: continue
            K2 = sorted(K[:i] + [k2] + K[i + 1:]); c2 = logcost_np(delta_np(mu_hat(np.array([M]), np.array([0.0]), K2[-1]), K2[-1]), K2)
            resB.append((one - c2, M, K, K2))
    # (A): hill climbing over 4 atoms
    J = 4; w = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J); f = lambda w, x: logcost_np(delta_np(mu_hat(w, x, Q), Q), K)
    cur = f(w, x); step = 0.2
    for it in range(150):
        w2, x2 = w.copy(), x.copy()
        if rng.random() < 0.6: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
        else: w2 = w * np.exp(step * 2 * rng.standard_normal(J)); w2 *= M / w2.sum()
        c = f(w2, x2)
        if c > cur: w, x, cur = w2, x2, c
        elif it % 25 == 24: step *= 0.7
    resA.append((cur - one, M, K, [(round(float(a), 3), round(float(b), 4)) for a, b in zip(w, x)]))
resA.sort(key=lambda r: -r[0]); resB.sort(key=lambda r: -r[0])
print("(A) %d heads: largest (best measure found) - (one atom), in log cost:" % len(resA))
for r in resA[:6]: print("   %+.5f  M = %.3f  K = %s  atoms %s" % r)
print("(B) %d moves: largest log cost(K) - log cost(K moved down), one atom:" % len(resB))
for r in resB[:6]: print("   %+.5f  M = %.3f  K = %s  moved %s" % r)
