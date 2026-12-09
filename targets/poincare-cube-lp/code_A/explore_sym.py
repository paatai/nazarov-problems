import numpy as np, sys, time
from ratio import Blocks, optimize
rng = np.random.default_rng(2)
ps = [float(a) for a in sys.argv[2].split(',')]
n = int(sys.argv[1])
B = Blocks((n,))
k = np.arange(n+1); z = (n - 2*k)/np.sqrt(n)   # z = normalized sum
t0 = time.time()
for p in ps:
    best = (np.inf, None)
    starts = [z, np.sign(z)+0.01*z, np.tanh(3*z), np.clip(z/0.3,-1,1), np.sign(z)*np.abs(z)**0.5, z**3, 1+z]
    starts += [rng.standard_normal(n+1) for _ in range(6)]
    for f0 in starts:
        R, f = optimize(B, p, f0.astype(float), maxiter=20000)
        if R < best[0]:
            best = (R, f)
    f = best[1].ravel(); w = B.w
    print(f'n={n} p={p}: best R={best[0]:.8f} mean={np.sum(w*f):+.3e} odd-part-norm={np.linalg.norm(f-f[::-1])/np.linalg.norm(f):.3f} ({time.time()-t0:.0f}s)', flush=True)
