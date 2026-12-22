# Curated by Paata Ivanisvili
"""Numerical test of Proposition F (one step of Lemma 4) of blind_reconstruction_A.md.  Floating point, not part of the proof.

For harmonic u in D with u=0 on the boundary near p=0 let H(r) be the integral of u^2 over D and B(0,r), K=2k+1+d, and
      e = min over u of [ 2^K H(1/2) + 2^-K H(2) ] / H(1).
For a half-space e = 5/2 (Lemma D with rho=2).  If e > 2, then H(2) <= 2^K H(1) implies H(1) < 2^K H(1/2), i.e. N(1)<=mu_k implies N(1/2)<=mu_k, for ALL u.
On a finite-dimensional space of functions u, e is the smallest eigenvalue of a pencil of symmetric matrices; so all u of the space are tested at once.
d=2: D is the image of the upper half-plane under Phi(z) = z + sum_l (eps_l/m_l) e^{i phi_l} (e^{i m_l z} - 1), m_l > 0, sum |eps_l| = eps < 1.
     |Phi'-1| <= eps in the half-plane, so Phi is injective and the boundary is a graph with Lipschitz constant tau <= eps/sqrt(1-eps^2);
     u = Im P(Phi^-1), P real polynomial of degree <= J.
d=3: D is the inside or the outside of a ball of radius Rc, near a boundary point; u = Kelvin transform of r^j P_j^m(cos th) cos(m phi), j+m odd."""
import numpy as np, sys
from scipy.linalg import eigh
from scipy.special import lpmv, gammaln
def smallest(M12, M1, M2, K):                         # e = 1/max eigenvalue of M1 relative to S; S is normalised to unit diagonal
    S = 2.0 ** K * M12 + 2.0 ** -K * M2; c = 1 / np.sqrt(np.diag(S)); return 1 / eigh(M1 * np.outer(c, c), S * np.outer(c, c), eigvals_only=True)[-1]
gx, gw = np.polynomial.legendre.leggauss(260); hx, hw = np.polynomial.legendre.leggauss(160)
def plane(terms, k, J):
    """terms: list of (eps_l, m_l, phi_l)"""
    f0 = lambda z: z + sum(e / m * np.exp(1j * p) * (np.exp(1j * m * z) - 1) for e, m, p in terms); f1 = lambda z: 1 + sum(1j * e * np.exp(1j * p) * np.exp(1j * m * z) for e, m, p in terms)
    th = (gx + 1) * np.pi / 2; wt = gw * np.pi / 2; j = np.arange(1, J + 1); out = []
    for r in (0.5, 1.0, 2.0):
        lo, hi = np.full_like(th, 0.2 * r), np.full_like(th, 3.0 * r)   # |Phi(R e^{i th})| is increasing in R for small eps: bisection
        for _ in range(60):
            R = (lo + hi) / 2; big = abs(f0(R * np.exp(1j * th))) > r; hi = np.where(big, R, hi); lo = np.where(big, lo, R)
        s = R[:, None] * (hx + 1) / 2; ws = R[:, None] * hw / 2 * s * wt[:, None]; z = s * np.exp(1j * th[:, None]); ws = ws * abs(f1(z)) ** 2
        A = np.stack([(z ** jj).imag for jj in j]).reshape(J, -1); out.append((A * ws.ravel()) @ A.T)
    return smallest(*out, 2 * k + 3)
def space(Rc, side, k, J, mmax):
    """D = {y_3 > g}, g = Rc - sqrt(Rc^2-|y'|^2) (side=+1: inside of the ball, convex graph) or -g (side=-1: outside)"""
    best = 9
    th = (gx + 1) / 2 * 2.2; Lam = 2 * Rc             # polar angle; the domain is reached at slightly more than pi/2, cut below
    for m in range(mmax + 1):
        js = [j for j in range(m + 1, J + 1) if (j + m) % 2]; out = []
        for r in (0.5, 1.0, 2.0):
            s = r * (hx + 1) / 2; ws = r * hw / 2; M = np.zeros((len(js), len(js)))
            # boundary on the sphere |y|=s: g(y')=y_3; for the ball |y|^2 = 2 Rc y_3 -> cos th0 = s/(2Rc) (inside), -s/(2Rc) (outside)
            for si, wi in zip(s, ws):
                th0 = np.arccos(side * si / (2 * Rc)); t = (gx + 1) / 2 * th0; w = gw / 2 * th0 * np.sin(t) * si ** 2 * wi
                y3, rh = si * np.cos(t), si * np.sin(t)
                # inversion that maps the boundary sphere to the plane {z_3=0} and fixes 0: centre c=(0,0,side*2Rc), radius 2Rc
                c3 = side * Lam; D2 = rh ** 2 + (y3 - c3) ** 2; f = Lam ** 2 / D2; Z3, Zr = c3 + f * (y3 - c3), f * rh; Z = np.hypot(Z3, Zr); ct = Z3 / Z
                A = np.stack([np.sqrt(f) * (Z / 1.0) ** j * lpmv(m, j, ct) * np.exp(0.5 * (gammaln(j - m + 1) - gammaln(j + m + 1))) for j in js]); M += (A * w) @ A.T
            out.append(M)
        best = min(best, smallest(*out, 2 * k + 4))
    return best
if __name__ == '__main__':
    print("half-plane (eps=0):", [round(float(plane([], k, k + 14)), 9) for k in (1, 5, 20)])
    print("d=2: columns: k, tau*K, domain, e, (5/2-e)/(tau*K)"); worst = 0
    rng = np.random.default_rng(1)
    for k in (1, 4, 12, 30):
        for tK in (0.02, 0.1, 0.4):
            K = 2 * k + 3; eps = tK / K; doms = [("m=%g ph=%.2f" % (m, p), [(eps, m, p)]) for m in (0.5, 1, 2, 4, 9, 20) for p in (0, 1.0, 1.5708, 2.5, 3.1416, 4.7124)]
            for n in range(12):
                c = rng.random(5); c *= eps / c.sum(); doms.append(("random %d" % n, list(zip(c, rng.uniform(0.3, 12, 5), rng.uniform(0, 6.283, 5)))))
            res = [(plane(t, k, k + 16), nm) for nm, t in doms]; e, nm = min(res); worst = max(worst, (2.5 - e) / tK)
            print("%3d %.3f  %d domains; smallest e: %-16s e=%.5f  %.3f" % (k, tK, len(doms), nm, e, (2.5 - e) / tK), flush=True)
    print("largest value of (5/2-e)/(tau*K) in d=2: %.3f" % worst)
    print("d=3, inside/outside of a ball: columns: side, k, tau=max slope on B(0,2), tau*K, e, (5/2-e)/(tau*K)")
    for side in (1, -1):
        for k in (1, 4, 10):
            for Rc in (2000.0, 200.0, 40.0):
                K = 2 * k + 4; tau = 2 / np.sqrt(Rc ** 2 - 4); e = space(Rc, side, k, k + 12, 6); print("%+d %3d %.5f %.3f  e=%.5f  %.3f" % (side, k, tau, tau * K, e, (2.5 - e) / (tau * K)), flush=True)
