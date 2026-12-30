# Curated by Paata Ivanisvili
# Test 14: Claim D(3') (linear part of Psi_A at the free state also if A(2)A(-2)=0), and the two intermediate facts of its
# proof: kappa_s=A-rho_s=O(eps) (Step 2) and "kappa/eps tends to a multiple of B" (Step 4), A=B^2.
# Fixed directions, eps -> 0.  Minimizer from krein_min.py, rho_s from the Hankel system sum_i rho_i c_{i+j}=nu_j.
import numpy as np, time
from krein_min import *
rng = np.random.default_rng(5)
for name, z in (('(2-x)^2', [2, 2]), ('(4-x^2)^2', [2, 2, -2, -2]), ('(2-x)^4', [2] * 4), ('(2-x)^2 x^2', [2, 2, 0, 0])):
    W = Weight(z); k, d = W.k, W.d
    b = np.array([1.0]); Bp = np.array([1.0])
    for i in range(0, d):
        if i % 2 == 0:
            b = Pl.polymul(b, [1.0, -z[i], 1.0]); Bp = Pl.polymul(Bp, [-z[i], 1.0])
    for tr in range(3):
        v = rng.normal(size=d); v /= np.max(np.abs(v))
        out = []
        t0 = time.time()
        for eps in (1e-2, 1e-3, 1e-4, 1e-5):
            x = eps * v
            o = minimizer(W, x[0::2], 1 + x[1::2] / 2)
            if o.res > 1e-3 * eps * eps + 1e-12 and o.res > 1e-4 * eps:
                out.append(f"eps={eps:.0e}: solver residual {o.res:.0e}, skipped"); continue
            y = np.concatenate([x, [o.Psi[0], 2 * (o.Psi[1] - 1)]])
            defect = max(abs(b @ y[0:d + 1]), abs(b @ y[1:d + 2])) / eps
            big = evalP(W, o.P, 2 * d + 1); c = moments_from_chi(big.chi)
            H = np.array([[c[i + j] for i in range(d + 1)] for j in range(d + 1)])
            rho = np.linalg.solve(H, W.nu[:d + 1])
            kap = (W.A - rho) / eps
            rem = Pl.polydiv(kap, Bp)[1]
            out.append(f"eps={eps:.0e}: defect/eps={defect:.3f} |kappa|/eps={np.max(np.abs(kap)):.2f} |kappa mod B|/eps={np.max(np.abs(rem)):.3f} mass outside: {len(o.intervals) > 0}")
            if time.time() - t0 > 150: break
        print(f"{name} direction {np.round(v, 2)}:\n   " + "\n   ".join(out), flush=True)
