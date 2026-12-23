"""
Audit 2, part 4 (for the optional section on real-analytic bodies): the time shift between the two separatrices.
Y_sigma(x), sigma=+-, solve the same equation (3.7) with varphi_0 and are normalized at the end y=0 by
Y_sigma(x) = Ycal_sigma(e^{-kappa x}).  Define psi by Y_+(x) = Y_-(psi(x)), vartheta = psi - x.
Claim:  vartheta(x) = -(2/3) tan(beta) Y_+(x) + O(delta), uniformly on compact parts of the separatrix, also for complex x.
(For the normalization Y_sigma(0)=varpi/2 one gets -(2/3) tan(beta) (Y_+ - varpi/2) + O(delta).)
"""
import mpmath as mp
from geometry_and_curves import Par

mp.mp.dps = 30


def loop(P, sg, x):
    n = 0
    while mp.exp(-P.kap * mp.re(x + n)) > mp.mpf('0.01') * 4 / P.N / max(1, P.tb): n += 1
    z = mp.exp(-P.kap * (x + n)); y1, y = P.Yz(sg, P.lam * z), P.Yz(sg, z)
    for _ in range(n):
        y1, y = y, y - P.gam(sg, P.Gam(sg, y1 - y) - P.phi0(y))
    return y


for N, p in ((4, 1), (6, 1), (8, 3), (12, 3)):
    for delta in ('0.04', '0.02', '0.01'):
        P = Par(N, p, delta, K=16); d = P.d; out = []
        for t in (mp.mpc('0.6'), mp.mpc('0'), mp.mpc('-0.7'), mp.mpc(0, '-0.1'), mp.mpc(1, '-0.1')):
            # x with y_0(delta x) roughly at the time t of the pendulum: e^{-kappa x} = (4/N) e^{-2t}
            x = (2 * t - mp.log(mp.mpf(4) / N)) / P.kap
            y = loop(P, 1, x); g = x - 2 * P.tb * y / 3
            for _ in range(8):
                h = mp.mpf(10) ** -10; f = loop(P, -1, g) - y
                g -= f / ((loop(P, -1, g + h) - loop(P, -1, g - h)) / (2 * h))
                if abs(f) < 1e-24: break
            th = g - x
            out.append(abs(th + 2 * P.tb * y / 3) / d)
            if t == mp.mpc(0, '-0.1') and delta == '0.01': im = (mp.nstr(mp.im(th), 6), mp.nstr(-2 * P.tb / 3 * mp.im(y), 6))
        print(f"N={N:2d} p={p} delta={delta}: |vartheta + (2/3)tan(b) Y|/delta at t=0.6, 0, -0.7, -0.1i, 1-0.1i: " + " ".join(mp.nstr(o, 4) for o in out), flush=True)
    print("        Im vartheta at t=-0.1i:", im[0], " predicted:", im[1])
