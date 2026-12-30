# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: Theorem 1.6(b), stronger search: multi-scale random starts, then L-BFGS from the best ones.
import numpy as np, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thm16b_setup import setup
from scipy.optimize import minimize
rng = np.random.default_rng(5)
def sample(N, dl):
    j = np.arange(N); x = np.zeros(N)
    for _ in range(rng.integers(1, 4)):
        L = np.exp(rng.uniform(np.log(2), np.log(N / 5))); c = rng.uniform(.25, .75) * N
        u = (j - c) / L; kind = rng.integers(3)
        prof = np.exp(-u ** 2) if kind == 0 else 1 / np.cosh(np.clip(u, -50, 50)) ** 2 if kind == 1 else .5 * (np.tanh(4 * (u + 1)) - np.tanh(4 * (u - 1)))
        x += rng.choice([-1, 1]) * np.exp(rng.uniform(-1.5, 0)) * prof
    x += rng.choice([0, .3, 1.]) * rng.normal() * (-1.) ** j * x ** 2
    edge = np.exp(-1 / np.maximum(1e-9, np.minimum(j + 1, N - j) / 6.)); x *= edge
    return x * dl * np.exp(rng.uniform(np.log(.05), 0)) / np.max(abs(x))
def search(m, N, dl, ns, top):
    H, Q = setup(m, N); R = []
    for _ in range(ns):
        x = sample(N, dl); q = Q(x)[0]
        if q > 1e-11: R.append((H(x)[0] / q, x))
    R.sort(key=lambda t: t[0]); out = []
    for sign, st in ((1, R[:top]), (-1, R[-top:])):
        def f(y):
            x = dl * np.tanh(y); h, gh = H(x); q, gq = Q(x); s = dl * (1 - np.tanh(y) ** 2)
            if q < 1e-11 or h <= 0: return 50., 0 * y
            return sign * np.log(h / q), sign * (gh / h - gq / q) * s
        best = min((minimize(f, np.arctanh(np.clip(x / dl, -.995, .995)), jac=True, method="L-BFGS-B", options=dict(maxiter=600, maxcor=20)) for _, x in st), key=lambda r: r.fun)
        out.append(np.exp(sign * best.fun))
    neg = sum(r[0] <= 0 for r in R)
    return R[0][0], out[0], R[-1][0], out[1], neg
print("Curated by Paata Ivanisvili\nsample min, optimized min | sample max, optimized max of H_A/(|(S-1)^m x|^2+|x|_{m+2}^{m+2}), |x|<=0.1")
for m in (4, 6):
    for N, ns in ((32, 3000), (64, 3000), (128, 2000), (256, 700)):
        t = time.time(); a, b, c, d, neg = search(m, N, .1, ns, 4)
        print("A=(2-x)^%d N=%3d: %.4f %.4f | %.3f %.3f | H<=0: %d (%.0f s)" % (m, N, a, b, c, d, neg, time.time() - t), flush=True)
