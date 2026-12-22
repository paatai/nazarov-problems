# Curated by Paata Ivanisvili
# Numerical evidence for NOTE.md, O2: smallest geometric mean of f with spectrum in a random subset of {0,1}^r
# (projected gradient descent on a smoothed objective; evidence only, not used in any proof).
# Minimise E log|f| (geometric mean) over f with spectrum in F, ||f||_2=1.
# F random in {0,1}^r with |F| = 2^{r/2} (lambda_4 bounded), vs full cube {0,1}^k (Riesz product).
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def design(M, theta):  # M: |F| x r int, theta: S x r
    return np.exp(1j * (theta @ M.T))
def minimise(M, S=6000, steps=1200, restarts=3, delta=0.05, starts=None):
    r = M.shape[1]; n = M.shape[0]
    Phi = design(M, rng.uniform(0, 2*math.pi, (S, r)))
    best = None
    inits = [rng.normal(size=n) + 1j*rng.normal(size=n) for _ in range(restarts)]
    if starts is not None: inits += starts
    for c in inits:
        c = c / np.linalg.norm(c); m = np.zeros(n, complex); v = 0.0; lr = 0.03
        for t in range(1, steps+1):
            f = Phi @ c
            w = f / (np.abs(f)**2 + delta**2)
            g = (Phi.conj().T @ w) / S              # gradient of mean 0.5 log(|f|^2+d^2) wrt conj(c)
            g = g - c * (c.conj() @ g).real         # project to sphere tangent
            m = 0.9*m + 0.1*g; v = 0.999*v + 0.001*np.linalg.norm(g)**2
            step = lr * (m/(1-0.9**t)) / (math.sqrt(v/(1-0.999**t)) + 1e-12) / math.sqrt(n)
            c = c - step; c = c/np.linalg.norm(c)
            if t == steps*2//3: lr *= 0.3
        # test on fresh samples, no smoothing
        test = 0.0; T = 5
        for _ in range(T):
            Ph = design(M, rng.uniform(0, 2*math.pi, (4000, r)))
            test += np.mean(np.log(np.abs(Ph @ c) + 1e-300))
        test /= T
        if best is None or test < best[0]: best = (test, c)
    return best
def lam4(M, iters=60, S=6000):
    # crude lower bound for lambda_4 by power iteration on sampled torus
    Ph = design(M, rng.uniform(0, 2*math.pi, (S, M.shape[1]))); n = M.shape[0]
    c = np.ones(n, complex)/math.sqrt(n)
    for _ in range(iters):
        f = Ph @ c; g = Ph.conj().T @ (np.abs(f)**2 * f); c = g/np.linalg.norm(g)
    f = Ph @ c; return (np.mean(np.abs(f)**4))**0.25
print("control: full cube {0,1}^k, expected min about -(k/2) log 2")
for k in (4, 6, 8):
    M = ((np.arange(2**k)[:, None] >> np.arange(k)) & 1).astype(float)
    val, c = minimise(M, starts=[np.ones(2**k, complex)])
    print(f"  k={k}: min E log|f| = {val:.3f}   -(k/2)log2 = {-k/2*math.log(2):.3f}   lam4>={lam4(M):.3f}", flush=True)
print("random F in {0,1}^r, |F| = 2^(r/2)")
for r in (8, 10, 12, 14, 16):
    N = 2**(r//2); vals = []; l4 = []
    for trial in range(2):
        idx = rng.choice(2**r, N, replace=False)
        M = ((idx[:, None] >> np.arange(r)) & 1).astype(float)
        val, c = minimise(M); vals.append(val); l4.append(lam4(M))
        ham = min(int(np.abs(M[i]-M[j]).sum()) for i in range(N) for j in range(i))
    print(f"  r={r} |F|={N}: min E log|f| = {[round(v,3) for v in vals]}  lam4>={[round(x,3) for x in l4]}  min Hamming dist (last) {ham}", flush=True)
