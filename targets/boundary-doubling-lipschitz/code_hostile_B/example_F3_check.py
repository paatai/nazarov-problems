"""Hostile audit B: check of Example F.3 / G.2 formulas (constructor_B.md, Secs. 5 and 6.3).

F(y') = r psi(theta - vartheta(r)):  E_F = F - r F_r = r^2 vartheta'(r) psi'(theta - vartheta(r));
polar second derivatives F_rr, F_rtheta, F_thetatheta as stated in G.2; and |Hess F| <= C_2/r.
Run: nice -n 10 timeout 600 python3 example_F3_check.py > example_F3_check_output.txt
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40
psi = lambda t: mp.mpf("0.5") + mp.mpf("0.3") * mp.cos(t) + mp.mpf("0.2") * mp.sin(3 * t)
dpsi = lambda t: -mp.mpf("0.3") * mp.sin(t) + mp.mpf("0.6") * mp.cos(3 * t)
d2psi = lambda t: -mp.mpf("0.3") * mp.cos(t) - mp.mpf("1.8") * mp.sin(3 * t)

cases = {
    "dini twist 1/log(1/r)": (lambda r: 1 / mp.log(1 / r), lambda r: 1 / (r * mp.log(1 / r) ** 2),
                              lambda r: -(mp.log(1 / r) ** -2) / r**2 + 2 / (r**2 * mp.log(1 / r) ** 3)),
    "log-spiral c=0.7": (lambda r: mp.mpf("0.7") * mp.log(1 / r), lambda r: -mp.mpf("0.7") / r, lambda r: mp.mpf("0.7") / r**2),
}
rng = np.random.default_rng(7)
out = []
for name, (th, dth, d2th) in cases.items():
    F = lambda x, y: (lambda r, t: r * psi(t - th(r)))(mp.sqrt(x * x + y * y), mp.atan2(y, x))
    worst_E = 0; worst_H = 0; hess_scaled = 0
    for _ in range(40):
        r = mp.mpf(10) ** mp.mpf(rng.uniform(-8, -1)); t = mp.mpf(rng.uniform(0, 2 * np.pi))
        x, y = r * mp.cos(t), r * mp.sin(t)
        Fp = lambda rr, tt: rr * psi(tt - th(rr))
        Fr = mp.diff(lambda rr: Fp(rr, t), r)
        E_num = Fp(r, t) - r * Fr
        E_formula = r**2 * dth(r) * dpsi(t - th(r))
        worst_E = max(worst_E, abs(E_num - E_formula) / r)
        Frr = mp.diff(lambda rr: Fp(rr, t), r, 2)
        Frt = mp.diff(lambda rr, tt: Fp(rr, tt), (r, t), (1, 1))
        Ftt = mp.diff(lambda tt: Fp(r, tt), t, 2)
        ph = t - th(r)
        Frr_f = -2 * dth(r) * dpsi(ph) - r * d2th(r) * dpsi(ph) + r * dth(r) ** 2 * d2psi(ph)
        Frt_f = dpsi(ph) - r * dth(r) * d2psi(ph)
        Ftt_f = r * d2psi(ph)
        worst_H = max(worst_H, abs(Frr - Frr_f) * r, abs(Frt - Frt_f), abs(Ftt - Ftt_f) / r)
        # Cartesian Hessian norm times r (should stay bounded when r vartheta', r^2 vartheta'' are bounded)
        H = mp.matrix(2, 2)
        H[0, 0] = mp.diff(lambda u: F(u, y), x, 2); H[1, 1] = mp.diff(lambda v: F(x, v), y, 2)
        H[0, 1] = H[1, 0] = mp.diff(lambda u, v: F(u, v), (x, y), (1, 1))
        hess_scaled = max(hess_scaled, mp.norm(H, 2) * r if hasattr(mp, "norm") else 0)
    out.append(f"{name:24s}: max |E_num - r^2 th' psi'|/r = {mp.nstr(worst_E, 3)};  "
               f"max scaled error of (F_rr, F_rt, F_tt) formulas = {mp.nstr(worst_H, 3)};  "
               f"max r*|Hess F| = {mp.nstr(hess_scaled, 5)}")
# E_F / r for the log-spiral: constant size (= -c psi'), so the Euler defect is not small: Cor F.2 does not apply.
out.append("log-spiral: E_F/r = -c psi'(theta - vartheta) has sup |.| = 0.7*max|psi'| = "
           + mp.nstr(mp.mpf("0.7") * max(abs(dpsi(mp.mpf(k) / 1000 * 2 * mp.pi)) for k in range(1000)), 5) + " for all r")
print("\n".join(out))
