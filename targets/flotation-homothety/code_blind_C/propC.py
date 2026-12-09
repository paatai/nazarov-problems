"""Proposition C' (linear step at C^2, no condition on d_1/lam^3): the closing constant, in interval arithmetic.

Setting (blind_reconstruction_C.md, Section 3): v in C^2, pi-periodic, v^_0 = v^_{+-2} = 0, d2 = ||v||_{C^2} <= delta,
0 < lam <= lam_max, d2 <= c0 lam^2.  Then ||N||_{L^2} <= K * (d2/lam^2) * W, W = ||(m_k v^_k)||_{l^2}, with
  K = Term1 + Term2 + Term3 + Term4   (formulas (3.9)-(3.12) of the write-up, all factors at their worst case),
and K * c0 < 1 forces W = 0, hence v = 0.
"""
from mpmath import iv
from ia import I, asin_bracket, hi, lo

pi = iv.pi


def constants(lam_max, delta, c0, mu, kappa):
    L = I(lam_max)
    d = I(delta)
    B = asin_bracket(lam_max)
    bl = iv.mpf(B.b) / L                     # beta_0/lam <= arcsin(lam_max)/lam_max (increasing in lam)
    um = L * (1 + d)                         # chord levels |u| <= lam h_t <= u_m
    A0 = 1 / iv.sqrt(1 - um**2)
    A1 = 1 / iv.sqrt(1 - (um + d)**2)        # 1/S at chord endpoints (|cos| <= u_m + w_1)
    Pm = 1 - d                               # r_t >= 1 - delta
    eta = d * (1 + L) * A1 / Pm              # |sigma_bar'| <= t eta,  |Delta sigma'| <= 2 t eta
    w1l = I(c0) * L                          # w_1/lam <= d2/lam <= c0 lam <= c0 lam_max
    mu = I(mu)
    kappa = I(kappa)
    # Delta_1/lam <= d2 * DL  (leading small factor d2 pulled out)
    DL = (2 * A0 + A0 * (2 * ((1 + d) + w1l) + 2 * bl + 2 * A1 * w1l) + (um + d) * A1**3 * w1l) / (1 - A0 * d)
    T1 = ((L + 1) * (um + d) * A1 + 1) / (2 * mu)
    T2 = (2 * bl + d * DL) / iv.sqrt(1 - 2 * eta) / (4 * mu)
    T3 = A1 * kappa / iv.sqrt(1 - eta) / 4
    T4 = DL / iv.sqrt(1 - 2 * eta) / (4 * mu)
    K = T1 + T2 + T3 + T4
    return dict(um=um, A0=A0, A1=A1, eta=eta, DL=DL, T1=T1, T2=T2, T3=T3, T4=T4, K=K)


for lam_max, mu, kappa, chosen in [("0.4", "3.526975", "2.25", "0.63"), ("0.5", "2.130768", "2.25", "0.42")]:
    delta = "0.01"
    # largest c0 on a grid of 1e-4 with K(c0) c0 < 1
    best = None
    c = 0.0001
    while c < 2:
        K = constants(lam_max, delta, f"{c:.4f}", mu, kappa)["K"]
        if (K * I(f"{c:.4f}")).b < 1:
            best = c
        else:
            break
        c += 0.0001
    for c0 in ["0.026", chosen, f"{best:.4f}"]:
        r = constants(lam_max, delta, c0, mu, kappa)
        print(f"lam_max={lam_max}, delta={delta}, mu={mu}, kappa_D={kappa}, c0'={c0}:")
        print(f"   u_m<={hi(r['um']):.6f} A0<={hi(r['A0']):.6f} A1<={hi(r['A1']):.6f} eta<={hi(r['eta']):.6f} DL<={hi(r['DL']):.6f}")
        print(f"   Term1<={hi(r['T1']):.6f} Term2<={hi(r['T2']):.6f} Term3<={hi(r['T3']):.6f} Term4<={hi(r['T4']):.6f}")
        print(f"   K<={hi(r['K']):.6f};  K*c0' <= {hi(r['K'] * I(c0)):.6f}  (< 1 needed)")
    print(f"   largest c0' (grid 1e-4) with K c0' < 1: {best:.4f}")
