"""Numerical check of Section 1 of the report (claim (a)), Gevrey order 3/2: M_l = (l!)^{3/2}, nu_l = l^{-1/2}.

The sums over l are truncated at LMAX; all identities used hold for every finite sequence nu.
v(tau,y) = int exp(Phi(a+i eta)) d eta,  Phi = zeta^2 tau + zeta y - Omega(zeta),  normalised by exp(-Phi_ref).
Checks: (1) |v_y/v - N| <= delta N, v != 0 for complex tau in the disc of Lemma 1.2 and |y| <= 6;
(2) u_t = (b d_x)^2 u + q u for the glued u, by finite differences in t and x, with q from formula (1.10);
(3) min |u| over x relative to max |u|, winding number 0, size of q versus exp(-kappa N/4).
"""
import numpy as np
LMAX = 60000
l = np.arange(1, LMAX + 1, dtype=float); nu = l ** -0.5
T = lambda z: np.sum(nu / (l + z)); G = lambda N: N * np.sum(nu / (l + N) ** 2)
def Omega(z):
    return 2 * np.sum(nu * (z - l * np.log1p(z / l)))
x_gl, w_gl = np.polynomial.legendre.leggauss(400)

class V:
    """v and v_y at fixed real N_ref (contour Re zeta = N), any complex tau near T(N), vector of y."""
    def __init__(s, N, width=9.0):
        s.N = N; s.H = width / np.sqrt(G(N)); s.eta = s.H * x_gl; s.w = s.H * w_gl
        s.z = N + 1j * s.eta; s.Om = np.array([Omega(z) for z in s.z]); s.Om0 = Omega(complex(N))
    def __call__(s, tau, y, ref):
        y = np.atleast_1d(y).astype(complex)
        E = np.exp(s.z[None] ** 2 * tau - (s.Om - s.Om0)[None] + s.z[None] * y[:, None] - ref)
        return E @ s.w, (E * s.z[None]) @ s.w

def main():
    kap = 0.8
    for N in (100., 300., 1000.):
        vv = V(N); g = G(N); tN = T(N); d = kap / 8; worst = 0; rng = np.random.default_rng(1)
        for _ in range(40):
            tau = tN + d / 16 * g * np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
            y = 6 * np.sqrt(rng.random(6)) * np.exp(2j * np.pi * rng.random(6))
            for yy in y:
                a, b = vv(tau, yy, N ** 2 * tau + N * yy.real); worst = max(worst, abs(b[0] / a[0] / N - 1))
        print(f"N={N:6.0f} tau=T(N)={tN:.4f} G={g:.4f} N*sqrt(G)={N*np.sqrt(g):.1f}: max |v_y/v - N|/N on the disc = {worst:.4f}  (delta = {d})", flush=True)

    # the glued solution
    f = lambda r: np.where(r > 0, np.exp(-1 / np.maximum(r, 1e-12)), 0)
    smooth = lambda s: f(s) / (f(s) + f(1 - s))
    chi = lambda x: 1 - smooth((np.abs(x) - np.pi / 2 - .25) / .25)
    ph = lambda x: kap * np.cos(x) + 1j * x
    b = lambda x: 1 / (1 + 1j * kap * np.sin(x))
    for N, h, k in ((12., 1e-3, 1e-6), (100., 2e-4, 1e-8)):
        vv = V(N); tN = T(N)
        def parts(tau, x):
            x2 = (x + np.pi) % (2 * np.pi) - np.pi; x3 = x % (2 * np.pi); ref = N ** 2 * tN
            return x2, x3 - np.pi, vv(tau, ph(x2), ref), vv(tau, 1j * np.pi - ph(x3), ref)
        def u(tau, x):
            c2, c3, a, bb = parts(tau, x); return chi(c2) * a[0] + chi(c3) * bb[0]
        X = np.linspace(-np.pi, np.pi, 4001); U = u(tN, X)
        print(f"N={N}: winding number of u(t,.) =", round(float(np.sum(np.angle(U[1:] / U[:-1])) / (2 * np.pi)), 6), f" min|u|/max|u| = {np.abs(U).min() / np.abs(U).max():.2e}")
        for name, x0 in (("inside I", 0.3), ("both cut-offs 1", np.pi / 2 + .1), ("transition", np.pi / 2 + .33), ("transition", np.pi / 2 - .37), ("transition", -np.pi / 2 - .35), ("inside I'", 2.9)):
            W = u(tN, x0 + h * np.arange(-3, 4)); B = b(x0); Bp = -1j * kap * np.cos(x0) * B ** 2
            uxx = (-W[1] + 16 * W[2] - 30 * W[3] + 16 * W[4] - W[5]) / (12 * h * h); ux = (W[1] - 8 * W[2] + 8 * W[4] - W[5]) / (12 * h)
            ut = -(u(tN + k, np.array([x0]))[0] - u(tN - k, np.array([x0]))[0]) / (2 * k)
            q = (ut - B ** 2 * uxx - B * Bp * ux) / W[3]
            # formula (1.10): dominated term w1 with cut-off rho, dominating term w2
            c2, c3, a, bb = parts(tN, np.array([x0])); two = abs(a[0][0]) < abs(bb[0][0])      # True: w_2 of the report is dominated
            w1, w1y, w2, r0, sg = (a[0][0], a[1][0], bb[0][0], c2[0], 1j) if two else (bb[0][0], bb[1][0], a[0][0], c3[0], -1j)
            e = 1e-4; r = chi(r0 + e * np.arange(-2, 3)); r1 = (r[0] - 8 * r[1] + 8 * r[3] - r[4]) / (12 * e); r2 = (-r[0] + 16 * r[1] - 30 * r[2] + 16 * r[3] - r[4]) / (12 * e * e)
            q10 = -(2 * B * r1 * sg * w1y + (B ** 2 * r2 + B * Bp * r1) * w1) / (w2 + r[2] * w1)
            print(f"   {name:16s} x={x0:+.3f}: q by finite differences {q:.5e}   by (1.10) {q10:.5e}   |u_t/u|={abs(ut / W[3]):.2e}")
if __name__ == "__main__":
    main()
