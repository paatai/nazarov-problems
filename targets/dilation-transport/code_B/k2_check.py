"""Check the hypotheses of Proposition K2 for mu = Unif(0,1) x Exp(1), C = {x2 >= h(x1)}, smooth h:
(a) the boundary rays Phi(x1, lam) = ((1-lam) x1 + lam T1(x1), (1-lam) h(x1)) have det DPhi > 0 and Phi_1(., lam) increasing,
(b) the density of mu along each ray in the coordinates (x1, lam), rho = exp(-(1-lam) h) |det DPhi|, is nondecreasing in lam.
Also evaluates the K2 bound mu(R_delta) = int (1 - e^{-delta h(x)}) G'(x) dx, G = delta id + (1-delta) T1, against 1 - s^delta."""
import numpy as np

trap = np.trapezoid
cases = {'linear 0.3+1.2x': (lambda x: 0.3 + 1.2 * x, lambda x: 1.2 + 0 * x),
         'V-shape': (lambda x: 0.3 + 2.0 * np.abs(x - 0.5), lambda x: 2.0 * np.sign(x - 0.5)),
         'concave cap': (lambda x: 1.4 - 4.0 * (x - 0.5) ** 2, lambda x: -8.0 * (x - 0.5)),
         'steep 0.1+2.5x': (lambda x: 0.1 + 2.5 * x, lambda x: 2.5 + 0 * x)}
x = np.linspace(0, 1, 20001)
lam = np.linspace(0, 1, 401)[:, None]
for name, (h, hp) in cases.items():
    e = np.exp(-h(x))
    s = trap(e, x)
    T1 = np.concatenate([[0], np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(x))]) / s
    T1p = e / s
    D = T1 - x
    det = h(x)[None, :] * ((1 - lam) + lam * T1p[None, :]) + D[None, :] * (1 - lam) * hp(x)[None, :]
    ok_det = bool(np.all(det > 0))
    rho = np.exp(-(1 - lam) * h(x)[None, :]) * det
    minlog = float(np.diff(np.log(rho), axis=0).min())
    Phi1 = (1 - lam) * x[None, :] + lam * T1[None, :]
    inj = bool(np.all(np.diff(Phi1, axis=1) > 0))
    for delta in [0.25, 0.5, 0.8]:
        Gp = delta + (1 - delta) * T1p
        bound = trap((1 - np.exp(-delta * h(x))) * Gp, x)
        fib = trap(1 - np.exp(-delta * h(x)), x)
        tgt = 1 - s ** delta
        print(f"{name:16s} delta={delta}: det>0 {ok_det}, Phi1 incr {inj}, rho nondecr {minlog >= -1e-12} "
              f"(min dlog {minlog:+.2e}); mu(R_delta)/target {bound / tgt:.4f}; fibrewise-extremal/target {fib / tgt:.4f}")
