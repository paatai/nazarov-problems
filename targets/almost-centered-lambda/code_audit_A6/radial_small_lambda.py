# Curated by Paata Ivanisvili
"""Attack in the asymptotic regime of small lambda, radial functions (n = 3, p = 3; evidence only).  Same functional and exact cell weights as in
radial_minimize.py.  Starts: the flux phi grows like exp(gamma l) over a long range of scales, gamma = a*lambda, and is then cut off, sharply or smoothly;
then a subgradient descent.  One bump per period; the period is long compared with 1/gamma.
If the order of the gain were smaller than lambda in this class, min J/lambda would tend to 0."""
import numpy as np, time
from radial_minimize import kernels, J_and_grad

def setup(lam, T, dl):
    n = int(round(T/dl)); K, lo = kernels(lam, dl); L = np.zeros((len(K), n))
    for m in range(K.shape[1]): L[:, (m - lo) % n] += K[:, m]
    KF = np.fft.rfft(L, axis=1); return n, KF, np.conj(KF)

def descend(psi, KF, KFc, iters, lr0):
    best = (9e9, None); m, v = np.zeros_like(psi), np.zeros_like(psi)
    for it in range(iters):
        J, G = J_and_grad(psi, KF, KFc)
        if J < best[0]: best = (J, psi.copy())
        m = .9*m + .1*G; v = .999*v + .001*G*G
        psi = psi - lr0*(1 - it/iters)**1.5*m/(np.sqrt(v) + 1e-14)
    return best

for lam in (0.1, 0.05, 0.02, 0.01, 0.005):
    dl = .05; res = []; t0 = time.time()
    for a in (3, 8, 20, 50):
        g = a*lam
        if g > 1.2: continue
        T = min(12 + 3.5/g, 140); n, KF, KFc = setup(lam, T, dl); x = np.arange(n)*dl
        for width in (0.0, 1.5):
            top = T - 8.0
            psi = np.where(x <= top, g*(x - top), -(6/max(width, .05))*(x - top)); psi = np.maximum(psi, -14)
            start = J_and_grad(psi, KF, KFc)[0]
            J, p = descend(psi, KF, KFc, 1500, .01)
            res.append((J/lam, start/lam, a, width, p, T))
    r = min(res, key=lambda q: q[0]); p = r[4] - r[4].max(); i = int(p.argmax()); up = np.nonzero(p[:i] < -1)[0]
    print(f"lambda={lam:6.3f}: min J/lambda = {r[0]:.3f} (start {r[1]:.3f}, a={r[2]}, cut-off width {r[3]});  all runs: " + " ".join(f"{q[0]:.3f}" for q in res)
          + f";  e-folds over which phi grows from max/e to max: {(i - (up[-1] if len(up) else 0))*dl:.2f} = {(i - (up[-1] if len(up) else 0))*dl*lam:.3f}/lambda;  {time.time() - t0:.0f} s", flush=True)
