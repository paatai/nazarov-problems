"""(W) in mpmath (40 digits): F(x) = (pi/2)(x^2-nu^2)^{1/2}(J_nu^2+Y_nu^2) on x in (nu, nu+X], check F < 1 and F increasing.
Also locate where scipy (double precision) gave F > 1 / non-monotone steps (expected: large x, rounding noise)."""
import mpmath as mp
import numpy as np
from scipy.special import jv, yv

mp.mp.dps = 40
out = []
def pr(*s):
    line = " ".join(str(x) for x in s)
    print(line, flush=True)
    out.append(line)

for nu in [mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf(1), mp.mpf(2), mp.mpf("7.5"), mp.mpf(20), mp.mpf(64)]:
    xs = [nu + mp.mpf(10) ** e for e in np.linspace(-6, float(mp.log10(60 * nu + 60)), 600)]
    F = [(mp.pi / 2) * mp.sqrt(x * x - nu * nu) * (mp.besselj(nu, x) ** 2 + mp.bessely(nu, x) ** 2) for x in xs]
    inc = all(F[i + 1] > F[i] for i in range(len(F) - 1))
    pr(f"nu={mp.nstr(nu,4):<5} max F = {mp.nstr(max(F), 15)}  1-F(x_max) = {mp.nstr(1 - F[-1], 5)}  strictly increasing on grid: {inc}")

for nu in [0.1, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 7.5, 20.0, 64.0, 199.0, 500.0]:
    xx = nu + np.geomspace(1e-8, 200 * nu + 200, 200001)
    Fd = (np.pi / 2) * np.sqrt(xx * xx - nu * nu) * (jv(nu, xx) ** 2 + yv(nu, xx) ** 2)
    bad = np.where(np.diff(Fd) < -1e-12)[0]
    over = np.where(Fd > 1)[0]
    if len(bad) or len(over):
        i = over[0] if len(over) else bad[0]
        x0 = mp.mpf(xx[i])
        Fm = (mp.pi / 2) * mp.sqrt(x0 * x0 - nu * nu) * (mp.besselj(nu, x0) ** 2 + mp.bessely(nu, x0) ** 2)
        pr(f"scipy nu={nu}: {len(bad)} non-monotone steps (first at x={xx[bad[0]] if len(bad) else float('nan'):.4g}), "
           f"{len(over)} points with F>1 (first at x={xx[over[0]] if len(over) else float('nan'):.4g}); "
           f"at x={float(x0):.4g}: scipy 1-F={1-Fd[i]:.2e}, mpmath 1-F={mp.nstr(1-Fm, 5)}")
with open(__file__.replace(".py", ".txt"), "w") as f:
    f.write("\n".join(out) + "\n")
