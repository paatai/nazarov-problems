# Curated by Paata Ivanisvili
# Second check: dependence of the Galerkin values of supplement_B.py on the number of subintervals (parameters N, N^2).
import io, contextlib
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    src = open("supplement_B.py", encoding="utf8").read().split("for name, ek, eB in")[0]
    exec(src)
for N in (3, 5):
    for sub in (3, 5, 8, 12):
        kap, B, eta = float(N), float(N) ** 2, 1 / (32 * np.sqrt(N))
        lev, a, b, R, zm = build(N, kap, B, eta, sub)
        h = b - a
        sig, gam, rho, lam, v, w3 = R.T
        D = double_integral(a, b) / np.sqrt(h[:, None] * h[None])
        f = lambda s, w: opnorm(np.sqrt(w)[:, None] * D * np.sqrt(s)[None], 120)
        print("N=%d sub=%2d (%d elements): |H|/N = %.3f, |H|_{rho->lam}/N^.5 = %.3f, |H|_{gam->lam} = %.3f" % (N, sub, len(a), f(sig, 1 / sig) / N, f(rho, lam) / N ** .5, f(gam, lam)), flush=True)
