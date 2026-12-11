"""Consistency check of (*) for nu = t_+^sigma dt, where rho = Lebesgue on R and c_1 = 0 (kappa = 1 + sigma).

As T - T_1 -> oo: X_L -> int_0^oo s G(s) ds >= Phi*J = 1/alpha^2, |X_R| -> int_0^oo s |G(-s)| ds,
Main_W -> -int_0^oo s (G(s) + G(-s)) ds >= 0. Also checks Re B(1+sigma+i xi) >= 0 via numerical Fourier transform.
"""
import mpmath as mp

mp.mp.dps = 30
for beta in [0.2, 0.5, 0.8]:
    sig = beta / 2
    kap = 1 + sig
    al = kap - beta

    def G(u):
        if u > 0:
            return mp.e ** (-al * u) * (1 + (mp.e ** u - 1) ** (-beta))
        return mp.e ** (-al * u) * (1 - (1 - mp.e ** u) ** (-beta))

    XL = mp.quad(lambda s: s * G(s), [0, 1, 10, mp.inf])
    XR = mp.quad(lambda s: s * abs(G(-s)), [0, 1, 10, mp.inf])
    main = -(XL - XR)
    lhs = 1 / al ** 2
    ft = [mp.quad(lambda u: G(u) * mp.cos(u * xi), [-mp.inf, -10, -1, 0, 1, 10, mp.inf]) for xi in [0, 0.5, 1, 3]]
    print(f"beta={beta}: X_L={mp.nstr(XL, 10)} >= 1/alpha^2={mp.nstr(lhs, 10)}; |X_R|={mp.nstr(XR, 10)}; "
          f"Main_W={mp.nstr(main, 10)} (>=0); ReB(1+s+i xi), xi=0,.5,1,3: {[mp.nstr(v, 6) for v in ft]}")
