"""Hostile audit E, check 1: Lemma E.1(c) and the closed formula of Theorem E.3 / Lemma E.2.

(1) Lemma E.1(c):  Phi_lambda' = 1/2 ell(theta,u1) h' + [R(tau+) - R(tau-)]/(4 lambda)
    against spectral derivatives of Phi_lambda computed by quadrature from the definition eq:Phi,
    on origin-symmetric bodies far from the disc (large modes 2, 4, 6, high modes, lambda up to 0.8).
(2) The same formula on NON-symmetric bodies: the symmetric form must fail, the general form with
    the extra term G(theta,0) must hold (shows the hypothesis K = -K is really used).
(3) N''' by the closed formula (I)+(II)+(III) of Theorem E.3 (tau'', B'' from Lemma E.2(a))
    against the spectral second derivative of N' computed from (3.1).
Evidence only.
"""
import numpy as np
from geom_hostile_E import Body, spec_deriv

np.set_printoptions(precision=3)


def check_identity(body, lam, M=1024, symmetric=True):
    th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    Phi = body.Phi(th, lam)
    dPhi = spec_deriv(Phi, 1)
    h, h1 = body.d(th), body.d(th, 1)
    u1 = lam * h
    tm = body.beta_plus(th, u1)       # tau^-
    tp = body.beta_plus(th, -u1)      # tau^+
    ell = body.chord(th, u1)
    formula_sym = 0.5 * ell * h1 + (body.R(tp) - body.R(tm)) / (4 * lam)
    # general body: G(theta,u) = 1/2 [R(beta_+(u)) - R(beta_-(u))], Phi' = h'/2 ell(u1) - [G(u1) - G(0)]/(2 lam)
    bmu1 = body.beta_minus(th, u1)
    b0p, b0m = body.beta_plus(th, 0 * th), body.beta_minus(th, 0 * th)
    G1 = 0.5 * (body.R(tm) - body.R(bmu1))
    G0 = 0.5 * (body.R(b0p) - body.R(b0m))
    formula_gen = 0.5 * ell * h1 - (G1 - G0) / (2 * lam)
    return (np.max(np.abs(dPhi - formula_sym)), np.max(np.abs(dPhi - formula_gen)), np.max(np.abs(dPhi)),
            np.max(np.abs(Phi - Phi.mean())))


def min_rho(body):
    t = np.linspace(0, 2 * np.pi, 20000)
    return body.rho(t).min(), body.d(t).min(), body.d(t).max()


print("(1) Lemma E.1(c) on origin-symmetric bodies (only even modes)")
sym_bodies = {
    "S1 big modes 2,4,6": Body([(2, 0.15, 0.05), (4, 0.012, -0.008), (6, 0.003, 0.002)]),
    "S2 elongated + mode 10": Body([(2, 0.35, 0.0), (4, -0.03, 0.0), (10, 0.001, 0.0008)]),
    "S3 high modes 24, 30": Body([(4, 0.01, 0.0), (24, 0.0001, 0.00005), (30, 0.00005, -0.00003)]),
    "S4 rotated, mixed": Body([(2, -0.08, 0.12), (6, 0.003, -0.004), (8, 0.001, 0.0015)]),
}
for nm, bd in sym_bodies.items():
    rmin, hmin, hmax = min_rho(bd)
    for lam in [0.05, 0.3, 0.6, 0.85 * hmin / hmax]:
        es, eg, mx, osc = check_identity(bd, lam)
        print(f"  {nm:24s} min rho={rmin:.3f} h in [{hmin:.3f},{hmax:.3f}] lam={lam:.3f}: "
              f"|Phi'-E.1(c)| = {es:.2e} (general form {eg:.2e}), max|Phi'| = {mx:.3f}")

print("\n(2) NON-symmetric bodies (odd modes present): symmetric form vs general form")
ns_bodies = {
    "N1 mode 3": Body([(2, 0.1, 0.0), (3, 0.03, 0.01)]),
    "N2 modes 1,3,5": Body([(1, 0.05, -0.02), (3, 0.02, 0.0), (5, 0.003, 0.002)]),
}
for nm, bd in ns_bodies.items():
    for lam in [0.1, 0.4]:
        es, eg, mx, osc = check_identity(bd, lam, symmetric=False)
        print(f"  {nm:24s} lam={lam:.2f}: |Phi'-symmetric E.1(c)| = {es:.2e},  |Phi'-general form| = {eg:.2e}, max|Phi'| = {mx:.3f}")


# ---------------------------------------------------------------- (3) closed formula for N'''
def N_closed(fb, lam, th):
    """N' from (3.1) and N''' from (I)+(II)+(III), with tau', tau'', B', B'' from Lemma E.2(a)."""
    b0 = np.arcsin(lam)
    f = lambda x, n=0: fb.d(x, n) - (fb.c0 if n == 0 else 0.0)
    h = fb.d(th)
    out1 = 0.5 * 0 * th
    terms = {}
    ellv = 0 * th
    ell1 = 0 * th
    ell2 = 0 * th
    II = 0 * th
    III = 0 * th
    N1 = 0 * th
    for eps in (+1, -1):
        ue = eps * lam * h
        ue1 = eps * lam * f(th, 1)
        ue2 = eps * lam * f(th, 2)
        tau = fb.beta_plus(th, ue)
        al = tau - th
        C, S = np.cos(al), np.sin(al)
        B = fb.d(tau) * S + fb.d(tau, 1) * C
        rho_t = fb.rho(tau)
        rho1_t = fb.rho(tau, 1)
        taup = (B - ue1) / (rho_t * S)
        T = (f(tau, 1) * C - f(tau, 2) * S - ue1) / (rho_t * S)
        assert np.max(np.abs(T - (taup - 1))) < 1e-10
        tau2 = (f(tau, 2) * C - f(tau, 3) * taup * S - f(tau, 1) * S * T - ue2
                - T * (rho1_t * taup * S + rho_t * C * T)) / (rho_t * S)
        B1 = (f(tau, 1) - ue1 * C) / S
        B2 = (f(tau, 2) * taup - ue2 * C + ue1 * S * T) / S - (f(tau, 1) - ue1 * C) * C * T / S ** 2
        ellv += B
        ell1 += B1
        ell2 += B2
        # tau^- corresponds to eps = +1 (u = +lam h), tau^+ to eps = -1;  Sigma_{+-} +- [...] : + for tau^+, - for tau^-
        sgn = -eps
        tau0 = th + np.pi / 2 - eps * b0
        q1 = 2 * f(tau, 1) * (f(tau) + f(tau, 2))
        q2 = 2 * f(tau) * f(tau, 2) + 2 * f(tau, 2) ** 2 + 2 * f(tau, 1) ** 2 + 2 * f(tau, 1) * f(tau, 3)
        II += sgn * (f(tau, 2) * taup ** 2 - f(tau0, 2) + f(tau, 1) * tau2) / (2 * lam)
        III += sgn * (q2 * taup ** 2 + q1 * tau2) / (4 * lam)
        qv = f(tau) ** 2 + f(tau, 1) ** 2
        N1 += sgn * ((f(tau) - f(tau0)) / (2 * lam) + qv / (4 * lam))
    N1 += 0.5 * (ellv - 2 * np.cos(b0)) * f(th, 1)
    I_ = 0.5 * ell2 * f(th, 1) + ell1 * f(th, 2) + 0.5 * (ellv - 2 * np.cos(b0)) * f(th, 3)
    return N1, I_ + II + III, dict(I=I_, II=II, III=III)


def L_lambda(fb, lam, th, nq=64):
    b0 = np.arcsin(lam)
    f = lambda x: fb.d(x) - fb.c0
    x, w = np.polynomial.legendre.leggauss(nq)
    tot = 0 * th
    for xi, wi in zip(x, w):
        tot += wi * f(th + np.pi / 2 + b0 * xi)
    return np.cos(b0) * f(th) + tot * b0 / (2 * lam)


print("\n(3) Closed formula for N''' (Theorem E.3, Step 1) vs spectral derivatives")
fams = {
    "F1 low modes 4..12": [(4, 0.002, 0.001), (6, -0.0012, 0.0007), (8, 0.0005, 0.0), (10, 0.0002, -0.0002), (12, 0.0001, 0.0)],
    "F2 low + high(26)": [(4, 0.002, 0.0), (26, 2e-6, 1e-6)],
    "F3 two high (20,26)": [(20, 3e-6, 0.0), (26, 0.0, 2e-6)],
    "F4 strongly nonlinear": [(4, 0.02, 0.01), (6, 0.006, -0.004), (8, 0.002, 0.0)],
}
M = 1024
th = np.linspace(0, 2 * np.pi, M, endpoint=False)
for nm, md in fams.items():
    fb = Body(md)
    for lam in [0.4, 0.1, 0.03]:
        N1c, N3c, parts = N_closed(fb, lam, th)
        # N by quadrature from the definition
        Phi = fb.Phi(th, lam, nq=48)
        b0 = np.arcsin(lam)
        Phi1 = (np.cos(b0) * lam + b0) / (2 * lam)  # Phi_lambda(B)
        N = Phi - Phi1 - L_lambda(fb, lam, th)
        kmax = M // 3
        dN = spec_deriv(N, 1, cut=kmax)
        e1 = np.max(np.abs(dN - N1c)) / max(np.max(np.abs(N1c)), 1e-300)
        d2N1 = spec_deriv(N1c, 2, cut=kmax)
        e3 = np.max(np.abs(d2N1 - N3c)) / max(np.max(np.abs(N3c)), 1e-300)
        print(f"  {nm:24s} lam={lam:.2f}: rel.err N'(3.1) vs dN/dtheta = {e1:.1e};  rel.err N''' closed vs d^2 N'(3.1) = {e3:.1e};"
              f"  |N'''| = {np.max(np.abs(N3c)):.3e}")
