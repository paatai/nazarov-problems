"""Hostile audit, items 1-3: end-to-end numerical test of Lemma 1.3, Lemma 3.2, Lemma X and Theorem A on explicit bodies.

Radial functions rho_i = c_i (1 + a_i Q_i), Q_i = sum_k alpha_k (b_k . x)^{d_k} (even polynomial, exact gradient/Hessian).
On the sphere: grad_S rho = (I - x x^T) grad P;  Hess_S rho(v,w) = v^T D^2P w - (x . grad P) <v,w>  (v, w tangent).
Along a great circle gamma: rho_t = grad P . gamma',  rho_tt = gamma'^T D^2P gamma' - gamma . grad P  (exact).
Checks:
 (E1) per_1 - per_2 = R g + I[V g] exactly (Lemma 1.3), V = int_0^1 Phi(...) ds - 1;
 (E2) sup |V| <= lambda1^2/2 + lambda2 and sup |d_psi V| <= lambda1^2 (1 + 3 lambda2) + 2 lambda2 (Lemma 3.2), dense SS^2 sample;
 (E3) ||I[Vg]||_{H^1/2} <= C_X (||F|| + ||d_psi F||) <= C_X (|V|_inf + |d_psi V|_inf) ||g||  (Lemma X), F = V g;
 (E4) stability ratio ||g|| / ||per_1 - per_2||_{H^1/2} versus C_1 / (1 - C_1 C_X eta);
 (E5) adversarial Lemma X family with high fibre frequency: F = g(theta) <tau, b x theta>^{2n}, for which
      IF(u) = <b,u>^{2n} R g(u) exactly; ratio ||IF||_{H^1/2} / (||F|| + ||d_psi F||) for n up to 24.
Normalized measures on S^2 and SS^2.
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
sys.path.insert(0, '../code_A')
from sphere_tools import real_sh_basis, s2_quadrature, frame

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
CX = 4 * np.sqrt(np.pi * (2 * 2.6123753486854883 - 1))
C1 = 0.2125


class Poly:
    def __init__(self, nterms, degs):
        self.b = rng.standard_normal((nterms, 3))
        self.b /= np.linalg.norm(self.b, axis=1, keepdims=True)
        self.d = rng.choice(degs, nterms)
        self.al = rng.standard_normal(nterms) / (1.0 + self.d) ** 0.5

    def eval(self, x):
        """x: (...,3) -> P, grad P (...,3), D^2 P (...,3,3)"""
        t = x @ self.b.T                                     # (..., K)
        d = self.d
        P = np.sum(self.al * t ** d, axis=-1)
        g1 = self.al * d * t ** (d - 1)
        G = g1 @ self.b
        g2 = self.al * d * (d - 1) * t ** np.maximum(d - 2, 0)
        H = np.einsum('...k,ki,kj->...ij', g2, self.b, self.b)
        return P, G, H


class Body:
    def __init__(self, poly, a, c):
        self.p, self.a, self.c = poly, a, c

    def eval(self, x):
        P, G, H = self.p.eval(x)
        return self.c * (1 + self.a * P), self.c * self.a * G, self.c * self.a * H


def Phi(a, b, c):
    return a * (a * a + 2 * b * b - a * c) / (a * a + b * b) ** 1.5


def slopes(body, x):
    """scale-free data at points x on S^2: rho, |grad_S rho|, ||Hess_S rho||_op"""
    r, G, H = body.eval(x)
    xg = np.sum(x * G, -1)
    Gt = G - xg[..., None] * x
    e1, e2 = frame(x)
    h11 = np.einsum('ni,nij,nj->n', e1, H, e1) - xg
    h22 = np.einsum('ni,nij,nj->n', e2, H, e2) - xg
    h12 = np.einsum('ni,nij,nj->n', e1, H, e2)
    tr, det = h11 + h22, h11 * h22 - h12 ** 2
    disc = np.sqrt(np.maximum(tr ** 2 / 4 - det, 0))
    op = np.maximum(np.abs(tr / 2 + disc), np.abs(tr / 2 - disc))
    return r, np.linalg.norm(Gt, axis=-1), op


xs, ws = leggauss(12)
ss, wss = (xs + 1) / 2, ws / 2


def VW(b1, b2, x, tau, u=None):
    """V(x,tau) = int_0^1 Phi(rho_s, grad rho_s(tau), Hess rho_s(tau,tau)) ds - 1 and its fibre derivative (if u given)."""
    r1, G1, H1 = b1.eval(x)
    r2, G2, H2 = b2.eval(x)
    xg1, xg2 = np.sum(x * G1, -1), np.sum(x * G2, -1)
    bt1, bt2 = np.sum(G1 * tau, -1), np.sum(G2 * tau, -1)
    ct1 = np.einsum('...i,...ij,...j->...', tau, H1, tau) - xg1
    ct2 = np.einsum('...i,...ij,...j->...', tau, H2, tau) - xg2
    V = np.zeros_like(r1)
    dV = np.zeros_like(r1)
    if u is not None:
        bu1, bu2 = np.sum(G1 * u, -1), np.sum(G2 * u, -1)
        cu1 = 2 * np.einsum('...i,...ij,...j->...', tau, H1, u)
        cu2 = 2 * np.einsum('...i,...ij,...j->...', tau, H2, u)
    for s, w in zip(ss, wss):
        a = r2 + s * (r1 - r2)
        b = bt2 + s * (bt1 - bt2)
        c = ct2 + s * (ct1 - ct2)
        V += w * (Phi(a, b, c) - 1)
        if u is not None:
            S2 = a * a + b * b
            Pb = a * (4 * b * S2 - 3 * b * (a * a + 2 * b * b - a * c)) / S2 ** 2.5
            Pc = -a * a / S2 ** 1.5
            dV += w * (Pb * (bu2 + s * (bu1 - bu2)) + Pc * (cu2 + s * (cu1 - cu2)))
    return V, dV


def h_half(vals, Yq, Wn, labs):
    co = Yq.T @ (Wn * vals)
    n = np.array([lb[0] for lb in labs], dtype=float)
    return np.sqrt(np.sum((1 + n * (n + 1)) ** 0.5 * co ** 2)), co


# ---------------- quadrature set-up
nt, nphi, M = 44, 88, 160
upts, uw = s2_quadrature(nt, nphi)
uw = uw / uw.sum()
e1u, e2u = frame(upts)
t = 2 * np.pi * np.arange(M) / M
GAM = np.cos(t)[None, :, None] * e1u[:, None, :] + np.sin(t)[None, :, None] * e2u[:, None, :]
GD = -np.sin(t)[None, :, None] * e1u[:, None, :] + np.cos(t)[None, :, None] * e2u[:, None, :]
D = 40
Yq, labq = real_sh_basis(D, upts)
Yq *= np.sqrt(4 * np.pi)
dense = rng.standard_normal((30000, 3))
dense /= np.linalg.norm(dense, axis=1, keepdims=True)
NA = 48
alph = 2 * np.pi * np.arange(NA) / NA


def circle_data(body):
    r, G, H = body.eval(GAM)
    rt = np.sum(G * GD, -1)
    rtt = np.einsum('umi,umij,umj->um', GD, H, GD) - np.sum(G * GAM, -1)
    return r, rt, rtt


def run_pair(lam_target, close=False):
    p1, p2 = Poly(14, [2, 4, 6, 8]), Poly(14, [2, 4, 6, 8])
    if close:
        p2 = p1
    bodies = []
    for p in (p1, p2):
        lo, hi = 0.0, 5.0
        for _ in range(40):
            a = (lo + hi) / 2
            r, gr, op = slopes(Body(p, a, 1.0), dense)
            if r.min() <= 0 or max(gr.max(), op.max()) / r.min() > lam_target:
                hi = a
            else:
                lo = a
        bodies.append(Body(p, lo, 1.0 + 0.02 * rng.standard_normal()))
    if close:
        bodies[1] = Body(p1, bodies[0].a * 0.97, bodies[0].c * 1.003)
    b1, b2 = bodies
    r1, g1, o1 = slopes(b1, dense)
    r2, g2, o2 = slopes(b2, dense)
    m = min(r1.min(), r2.min())
    l1 = max(g1.max(), g2.max()) / m
    l2 = max(o1.max(), o2.max()) / m
    # (E1)
    R1, R1t, R1tt = circle_data(b1)
    R2, R2t, R2tt = circle_data(b2)
    per1 = np.sqrt(R1 ** 2 + R1t ** 2).mean(1) * 2 * np.pi
    per2 = np.sqrt(R2 ** 2 + R2t ** 2).mean(1) * 2 * np.pi
    gC = R1 - R2
    Rg = gC.mean(1) * 2 * np.pi
    V = np.zeros_like(R1)
    for s, w in zip(ss, wss):
        V += w * (Phi(R2 + s * gC, R2t + s * (R1t - R2t), R2tt + s * (R1tt - R2tt)) - 1)
    IVg = (V * gC).mean(1) * 2 * np.pi
    e1err = np.max(np.abs(per1 - per2 - Rg - IVg))
    # (E2) dense SS^2 sample
    x = np.repeat(dense[:6000], NA, axis=0)
    f1, f2 = frame(dense[:6000])
    ca, sa = np.tile(np.cos(alph), 6000), np.tile(np.sin(alph), 6000)
    E1, E2 = np.repeat(f1, NA, 0), np.repeat(f2, NA, 0)
    tau = ca[:, None] * E1 + sa[:, None] * E2
    uu = np.cross(x, tau)
    Vd, dVd = VW(b1, b2, x, tau, uu)
    # (E3) norms on SS^2 with the Gauss grid in theta
    xq = np.repeat(upts, NA, axis=0)
    q1, q2 = frame(upts)
    caq, saq = np.tile(np.cos(alph), len(upts)), np.tile(np.sin(alph), len(upts))
    tq = caq[:, None] * np.repeat(q1, NA, 0) + saq[:, None] * np.repeat(q2, NA, 0)
    uq = np.cross(xq, tq)
    Vq, dVq = VW(b1, b2, xq, tq, uq)
    gq = np.repeat(b1.eval(upts)[0] - b2.eval(upts)[0], NA)
    wq = np.repeat(uw, NA) / NA
    Fn = np.sqrt(np.sum(wq * (Vq * gq) ** 2))
    dFn = np.sqrt(np.sum(wq * (dVq * gq) ** 2))
    gn = np.sqrt(np.sum(uw * (b1.eval(upts)[0] - b2.eval(upts)[0]) ** 2))
    # check analytic fibre derivative against finite differences
    hfd = 1e-5
    tqp = np.cos(hfd) * tq + np.sin(hfd) * uq
    tqm = np.cos(hfd) * tq - np.sin(hfd) * uq
    fd = (VW(b1, b2, xq, tqp)[0] - VW(b1, b2, xq, tqm)[0]) / (2 * hfd)
    fderr = np.max(np.abs(fd - dVq))
    hv, co = h_half(IVg, Yq, uw, labq)
    hdp, _ = h_half(per1 - per2, Yq, uw, labq)
    tail = np.sqrt(np.sum(co[[i for i, lb in enumerate(labq) if lb[0] > D - 6]] ** 2)) / np.linalg.norm(co)
    eta = 1.5 * l1 ** 2 + 3 * l2 + 3 * l1 ** 2 * l2
    bound = C1 / (1 - C1 * CX * eta) if C1 * CX * eta < 1 else np.inf
    print(f"  lambda1={l1:.4f} lambda2={l2:.4f} | E1 exactness {e1err:.1e} | "
          f"sup|V|={np.abs(Vd).max():.4f} <= {0.5*l1**2+l2:.4f} ; sup|dV|={np.abs(dVd).max():.4f} <= {l1**2*(1+3*l2)+2*l2:.4f} "
          f"(fd check {fderr:.1e})")
    print(f"     ||I[Vg]||_H1/2={hv:.3e} <= C_X(||F||+||dF||)={CX*(Fn+dFn):.3e} <= C_X(|V|+|dV|)||g||="
          f"{CX*(np.abs(Vd).max()+np.abs(dVd).max())*gn:.3e} ; ratio LHS/(||F||+||dF||) = {hv/(Fn+dFn):.3f} (C_X={CX:.2f}); "
          f"SH tail {tail:.1e}")
    print(f"     stability: ||g||/||dper||_H1/2 = {gn/hdp:.4f} <= proved {bound:.4f}  (eta={eta:.4f}, C1 CX eta={C1*CX*eta:.4f})")


print("(E1)-(E4) random pairs at the edge of the hypotheses of Theorem A")
for lam in [0.05, 0.1, 0.1, 0.1]:
    run_pair(lam)
print("  nearby pairs (rho_1 close to rho_2) at lambda = 0.1")
for _ in range(2):
    run_pair(0.1, close=True)

print("(E5) adversarial fibre-frequency family F = g(theta) <tau, b x theta>^{2n}, IF(u) = <b,u>^{2n} R g(u)")
pg = Poly(10, [0, 2, 4, 6])
bvec = np.array([0.3, -0.5, 0.81]); bvec /= np.linalg.norm(bvec)
Dq = 72
nt2, nphi2 = 80, 160
up2, uw2 = s2_quadrature(nt2, nphi2)
uw2 = uw2 / uw2.sum()
Y2, lab2 = real_sh_basis(Dq, up2)
Y2 *= np.sqrt(4 * np.pi)
e1a, e2a = frame(up2)
G2 = np.cos(t)[None, :, None] * e1a[:, None, :] + np.sin(t)[None, :, None] * e2a[:, None, :]
Rg2 = pg.eval(G2)[0].mean(1) * 2 * np.pi
gth = pg.eval(up2)[0]
q1, q2 = frame(up2)
NA2 = 128
al2 = 2 * np.pi * np.arange(NA2) / NA2
for n in [0, 1, 2, 4, 8, 16, 24]:
    IF = (up2 @ bvec) ** (2 * n) * Rg2
    hv, _ = h_half(IF, Y2, uw2, lab2)
    Fsq, dFsq = 0.0, 0.0
    for a_ in al2:
        tau = np.cos(a_) * q1 + np.sin(a_) * q2
        uu = np.cross(up2, tau)
        bx = np.cross(bvec, up2)
        z = np.sum(tau * bx, -1)
        dz = np.sum(uu * bx, -1)
        Fsq += np.sum(uw2 * (gth * z ** (2 * n)) ** 2) / NA2
        dFsq += np.sum(uw2 * (gth * 2 * n * z ** max(2 * n - 1, 0) * dz) ** 2) / NA2
    print(f"  n={n:2d}: ||IF||_H1/2 = {hv:.4e}, ||F|| = {np.sqrt(Fsq):.4e}, ||dF|| = {np.sqrt(dFsq):.4e}, "
          f"ratio = {hv/(np.sqrt(Fsq)+np.sqrt(dFsq)):.4f}  (<= C_X = {CX:.2f}; sharp 2 pi = {2*np.pi:.4f})")
