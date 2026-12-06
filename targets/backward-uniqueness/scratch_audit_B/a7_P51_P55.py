"""Hostile audit B -- Prop 5.1 (Fourier obstruction) and Prop 5.5 (modulated wave, Hoelder coupling). Evidence only.
P5.1: Gamma-hat formula vs direct quadrature (mpmath), and Gamma-hat(k pi/delta) != 0 = Psi-hat(k pi/delta) for |k|>=2.
P5.5: (a) symbolic: alpha, t(l), t'-t(l), t', and the equation U(Ae')+X = alpha*delta*Gt_delta(w) for generic psi;
      (b) ||P||/delta;  (c) ||dP/dl|| bounded uniformly in l (difference quotients);
      (d) Hoelder quotient sup ||P(t)-P(s)|| / |t-s|^beta across scales, for beta = 1/2 and beta = 0.8,
          with an independent operator-norm computation (orthonormal basis of span{x1,x2,k1,k2})."""
import numpy as np
import mpmath as mp
import sympy as sp

# ------------------------------ P5.1 ------------------------------
mp.mp.dps = 30
for d in [mp.mpf(1) / 16, mp.mpf(1) / 32]:
    mu = d**2
    ps = lambda W: mp.cos(mp.pi * W / 2)**2 if abs(W) <= 1 else mp.mpf(0)
    dps = lambda W: -(mp.pi / 2) * mp.sin(mp.pi * W) if abs(W) <= 1 else mp.mpf(0)
    Gam = lambda V: (1 - mp.e**V) * ps(V / d) + mu * mp.e**V * dps(V / d) / d
    Psih = lambda z: d * (mp.pi**2 * mp.sin(d * z) / ((d * z) * (mp.pi**2 - (d * z)**2))) if abs(z) > 0 else d
    Gamh_formula = lambda X: Psih(X) - (1 + mu - 1j * mu * X) * Psih(X + 1j)
    for X in [mp.mpf(3), 2 * mp.pi / d, 3 * mp.pi / d, 5 * mp.pi / d]:
        q = mp.quad(lambda V: Gam(V) * mp.e**(-1j * V * X), mp.linspace(-d, d, 17))
        qP = mp.quad(lambda V: ps(V / d) * mp.e**(-1j * V * X), mp.linspace(-d, d, 17))
        print(f"P5.1 delta={mp.nstr(d, 4)} xi={mp.nstr(X, 6)}: |Gamma^ quad - formula| = {mp.nstr(abs(q - Gamh_formula(X)), 3)};"
              f" |Gamma^| = {mp.nstr(abs(q), 6)};  |Psi^| (quad) = {mp.nstr(abs(qP), 3)}")

# ------------------------------ P5.5 (a) symbolic ------------------------------
l, lp, u, kap, d0 = sp.symbols('ell ellp u kappa delta0', real=True)
kap_p, d0_p = sp.symbols('kappa_p delta0_p', positive=True)
delta = d0_p * sp.exp(kap_p * (l + 1))
mu = delta**2
nu = 1 - 2 * kap_p
alpha_claim = sp.exp(-(sp.exp(-2 * kap_p * (l + 1)) - 1) / (2 * kap_p * d0_p**2))
alpha_int = sp.exp(-sp.integrate(1 / (d0_p**2 * sp.exp(2 * kap_p * (lp + 1))), (lp, l, -1)))
print("P5.5(a) alpha formula:", sp.simplify(sp.log(alpha_int) - sp.log(alpha_claim)) == 0)
t_int = sp.integrate(sp.exp(lp) / (d0_p**2 * sp.exp(2 * kap_p * (lp + 1))), (lp, l, -1))
tp_claim = sp.exp(-1) / (nu * d0_p**2)
tm_claim = sp.exp(-2 * kap_p) / (nu * d0_p**2) * sp.exp(nu * l)
print("        t' - t(l) formula (kappa<1/2, numeric subs):", all(abs(sp.N((tp_claim - t_int - tm_claim).subs({kap_p: kv, d0_p: sp.Rational(1, 16), l: lv}), 30)) < 1e-25 for kv in [sp.Rational(1, 3), sp.Rational(4, 9)] for lv in [-1, -5, -40]))
psi = sp.Function('psi')
w = (u - l) / delta
X = alpha_claim * psi(w)
dXdl = sp.diff(X, l)
dldt = -mu * sp.exp(-l)               # dl/dt = 1/(dt/dl), dt/dl = -e^l/mu
UAe = sp.exp(u) * dXdl * dldt         # U(A e') = e^u d_t X
lhs = UAe + X
W = sp.symbols('W', real=True)
pd = (1 - sp.exp(delta * W)) / delta
Gt = pd * psi(W) + sp.exp(delta * W) * (1 + kap_p * delta * W) * sp.Derivative(psi(W), W)
rhs = (alpha_claim * delta * Gt).subs(W, w).doit()
print("        equation U(Ae')+X - alpha*delta*Gt_delta(w):", sp.simplify((lhs - rhs).doit()) == 0)

# ------------------------------ P5.5 numerics ------------------------------
pi = np.pi
P4 = lambda z: np.where(np.abs(z) <= 1, np.cos(pi * z / 2)**4, 0.0)
dP4 = lambda z: np.where(np.abs(z) <= 1, -2 * pi * np.cos(pi * z / 2)**3 * np.sin(pi * z / 2), 0.0)
n_psi = np.sqrt(35 / 64)


def setup(beta, gam=1.0):
    kap = beta / (1 + beta)
    nu = 1 - 2 * kap
    d0 = gam / 16
    dl = lambda L: d0 * np.exp(kap * (L + 1))
    logtm = lambda L: -2 * kap - 2 * np.log(d0) - np.log(nu) + nu * L   # log(t' - t(l))
    return kap, nu, d0, dl, logtm


def vecs(L_rel, dd, kap, v):
    """x-hat and k on grid v (coordinates relative to a reference centre), bump centre at L_rel, width dd"""
    z = (v - L_rel) / dd
    xh = dd**-0.5 * P4(z) / n_psi
    p = -np.expm1(dd * z) / dd
    Gt = p * P4(z) + np.exp(dd * z) * (1 + kap * dd * z) * dP4(z)
    k = dd * dd**-0.5 * Gt / n_psi
    return xh, k


def opnorm_diff(L1, D, kap, dl):
    """||P(l1) - P(l1 - D)||; the shift D is passed directly (l1 - D would lose D to rounding when |l1| is large)"""
    d1 = dl(L1)
    d2 = d1 * np.exp(-kap * D)
    if D > d1 + d2:                 # disjoint supports: orthogonal pieces
        _, k1 = vecs(0, d1, kap, np.linspace(-d1, d1, 20001))
        _, k2 = vecs(0, d2, kap, np.linspace(-d2, d2, 20001))
        h1 = 2 * d1 / 20000; h2 = 2 * d2 / 20000
        return max(np.sqrt(np.sum(k1**2) * h1), np.sqrt(np.sum(k2**2) * h2))
    v = np.linspace(-D - d2, d1, 40001)
    hv = v[1] - v[0]
    x1, k1 = vecs(0.0, d1, kap, v)
    x2, k2 = vecs(-D, d2, kap, v)
    Mx = np.stack([x1, x2, k1, k2], axis=1) * np.sqrt(hv)
    Q, R = np.linalg.qr(Mx)
    # T = k1 <., x1> - k2 <., x2>  in basis Q: T_ij = <Q_i, k1><x1, Q_j> - <Q_i,k2><x2,Q_j>
    cx1, cx2, ck1, ck2 = R[:, 0], R[:, 1], R[:, 2], R[:, 3]
    T = np.outer(ck1, cx1) - np.outer(ck2, cx2)
    return np.linalg.norm(T, 2)


for beta in [0.5, 0.8]:
    kap, nu, d0, dl, logtm = setup(beta)
    # (b) ||P|| / delta
    rats = []
    for L in [-1, -5, -20, -60]:
        dd = dl(L)
        v = np.linspace(-dd, dd, 40001)
        xh, k = vecs(0, dd, kap, v)
        rats.append(np.sqrt(np.sum(k**2) / np.sum(xh**2)) / dd)
    print(f"P5.5 beta={beta}: (b) ||P||/delta at l=-1,-5,-20,-60: {np.round(rats, 4)} (claimed bound 3.7)")
    # (c) Lipschitz in l
    lips = []
    for L in [-1.5, -5, -20, -60, -120]:
        dd = dl(L)
        lips.append(max(opnorm_diff(L, f * dd, kap, dl) / (f * dd) for f in [1e-3, 1e-2, 0.1, 0.5]))
    print(f"           (c) sup ||P(l)-P(l')||/|l-l'| (|l-l'| <= delta/2) at l=-1.5,-5,-20,-60,-120: {np.round(lips, 3)}")
    # (d) Hoelder quotients across scales
    for bexp in [beta, beta + 0.1]:
        row = []
        for L1 in [-2, -6, -12, -25, -50, -100]:
            d1 = dl(L1)
            q = []
            for f in [0.02, 0.1, 0.3, 0.6, 1.0, 2.0, 5.0, 30.0, 300.0]:
                D = f * d1
                dts = np.exp(logtm(L1)) * (-np.expm1(-nu * D))
                q.append(opnorm_diff(L1, D, kap, dl) / dts**bexp)
            # s >= t'
            dd = d1
            v = np.linspace(-dd, dd, 40001)
            xh, k = vecs(0, dd, kap, v)
            q.append(np.sqrt(np.sum(k**2) * (v[1] - v[0])) / np.exp(logtm(L1))**bexp)
            row.append(max(q))
        print(f"           (d) exponent {bexp:.2f}: max quotient at scales l=-2,-6,-12,-25,-50,-100: {[f'{r:.3e}' for r in row]}")
