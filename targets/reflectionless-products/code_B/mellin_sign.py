"""Sign of Re h(kappa + i theta) on vertical lines (numerical exploration).

h(z) = int_0^inf u^{z-1} k(u-1) du = C Gamma(z) Gamma(beta - z) sin(pi (z - beta/2)),  C = 2 cos(pi b/2) Gamma(1-b)/pi > 0,
is the Mellin symbol of the field (h = -N(z-1)). For a self-similar measure nu = t^kappa dP(log t), P periodic,
the field is e^{(kappa-beta)u} (K * P)(u) + const, and an energy identity sum_n |P_n|^2 Re h(kappa + i theta_n) = (...)
suggests that self-similar reflectionless measures need Re h(kappa + i .) to change sign.
"""
import mpmath as mp

mp.mp.dps = 25


def h(z, b):
    C = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) / mp.pi
    return C * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def h_direct(z, b):
    # direct Mellin integral, valid for 0 < Re z < b
    f = lambda u: u ** (z - 1) * (-(1 - u) ** (-b) if u < 1 else (u - 1) ** (-b))
    return mp.quad(f, [0, 0.5, 1, 2, mp.inf])


for b in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
    print(f"beta={b}: check h vs direct at z=b/3+0.7i:", mp.nstr(h(b / 3 + 0.7j, b), 12), mp.nstr(h_direct(b / 3 + 0.7j, b), 12))
    thetas = [mp.mpf(x) / 4 for x in range(0, 81)]
    for kap in [b / 4, b / 2, 0.75 * b, b + 0.01, (b + 1 + b / 2) / 2, 1 + b / 2 - 0.01, 1 + b / 2, 1 + b / 2 + 0.01, 1 + 0.75 * b, 1 + b - 0.01]:
        vals = [mp.re(h(kap + 1j * th, b)) for th in thetas]
        signs = "".join("+" if v > 1e-20 else ("-" if v < -1e-20 else "0") for v in vals)
        first_change = next((float(thetas[i]) for i in range(1, len(vals)) if vals[i] * vals[0] < 0), None)
        print(f"  kappa={mp.nstr(kap,4):>6}: Re h sign for theta=0..20 step .25: {signs[:41]}...  first sign change at theta~{first_change}")
