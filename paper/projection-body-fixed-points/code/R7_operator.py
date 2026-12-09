"""R7: linearisation at the cylinder K0 = B^2 x [-1,1], T0 = diag(4,4,pi).

Derived formula (blind reconstruction A):
  S(Z(m1), Z(m2)) = 4 n_#( |v x v'| m1(dv) m2(dv') ),  n = (v x v')/|v x v'|.
  K0 = Z(m0), m0 = (pi/2) lambda_eq + (1/2)(delta_{e3}+delta_{-e3}).
  First-order diffuse part of the generating measure of T0^{-1} Pi K_eps  =  eps * T0^{-1} * S(B^2, Z(m))
                                                                     =  eps * T0^{-1} * [2 pi n_#(|v x v'| lambda_eq x m)].
  For m = lambda_alpha (uniform on the latitude circle of polar angle alpha), with x = |tan alpha|:
     L lambda_alpha = int_0^{2pi} w(x,psi) lambda_{Theta} dpsi,
     w = sqrt((1/16 + x^2 sin^2 psi / pi^2)/(1+x^2)),   |tan Theta| = pi / (4 x |sin psi|).
Checks:
 (1) curvature cross-check: polar-angle density of S(B^2, Z(lambda_alpha)) equals pi * rho_1(theta), rho_1 = h'' + h
     (meridian radius of curvature of Z(lambda_alpha)), vs push-forward formula;
 (2) Perron root of discretised L on |log x| <= Y (mass leaving the window dropped -> lower approximations);
 (3) row sums L^*1 in [4/pi, pi/2] (so r(L) <= pi/2), and the 2-cycle pole<->equator giving sqrt 2.
"""
import numpy as np

PI = np.pi


def h_lat(theta, alpha):
    """support function of Z(lambda_alpha) at polar angle theta."""
    A = np.abs(np.sin(theta) * np.sin(alpha))
    B = np.cos(theta) * np.cos(alpha)
    out = np.empty_like(np.asarray(theta, float))
    big = np.abs(B) >= A
    out[big] = np.abs(B[big])
    a, b = A[~big], B[~big]
    out[~big] = (2 / PI) * (np.sqrt(a ** 2 - b ** 2) + b * np.arcsin(b / a))
    return out


def check_curvature(alpha, nb=400):
    # push-forward density of |v x v'| d psi under psi -> theta, v on equator, v' on latitude alpha
    psi = (np.arange(2_000_000) + 0.5) * 2 * PI / 2_000_000
    cr = np.sqrt(np.cos(alpha) ** 2 + np.sin(alpha) ** 2 * np.sin(psi) ** 2)
    cth = np.sin(alpha) * np.sin(psi) / cr
    th = np.arccos(np.clip(cth, -1, 1))
    wts = cr * (2 * PI / len(psi))
    edges = np.linspace(0, PI, nb + 1)
    hist, _ = np.histogram(th, bins=edges, weights=wts)
    dens_push = hist / np.diff(edges)
    # curvature: density pi * rho_1 = pi (h'' + h)
    tc = 0.5 * (edges[1:] + edges[:-1])
    dt = 1e-4
    h0 = h_lat(tc, alpha)
    hpp = (h_lat(tc + dt, alpha) - 2 * h0 + h_lat(tc - dt, alpha)) / dt ** 2
    dens_curv = PI * (hpp + h0)
    mask = np.abs(tc - PI / 2) < alpha - 0.05  # interior of the band, away from the kink at |theta-pi/2|=alpha
    err = np.max(np.abs(dens_push[mask] - dens_curv[mask]) / np.max(dens_curv[mask]))
    return err, dens_push[mask][:3], dens_curv[mask][:3]


def build_matrix(Y, M):
    """Discretise L on cells in y = log x, |y| <= Y.  Column j = image of unit mass in cell j."""
    edges = np.linspace(-Y, Y, M + 1)
    yc = 0.5 * (edges[1:] + edges[:-1])
    c0 = np.log(PI / 4)
    Lm = np.zeros((M, M))
    nq = 400
    for j in range(M):
        x = np.exp(yc[j])
        # y' = c0 - y + eta, eta = -log s, s = sin(beta), beta in (0, pi/2]; weight 4 w(x, sin beta) d beta
        # target cell k: eta in [edges[k]-c0+y, edges[k+1]-c0+y]  -> beta in [asin(e^{-eta_hi}), asin(e^{-eta_lo})]
        eta_lo = edges[:-1] - c0 + yc[j]
        eta_hi = edges[1:] - c0 + yc[j]
        s_hi = np.exp(-np.clip(eta_lo, 0, None))
        s_lo = np.exp(-np.clip(eta_hi, 0, None))
        valid = eta_hi > 0
        for k in np.nonzero(valid)[0]:
            b0, b1 = np.arcsin(min(s_lo[k], 1.0)), np.arcsin(min(s_hi[k], 1.0))
            if b1 <= b0:
                continue
            g = np.polynomial.legendre.leggauss(8)
            bb = 0.5 * (b1 - b0) * g[0] + 0.5 * (b1 + b0)
            s = np.sin(bb)
            w = np.sqrt((1 / 16 + x ** 2 * s ** 2 / PI ** 2) / (1 + x ** 2))
            Lm[k, j] = 0.5 * (b1 - b0) * np.sum(g[1] * 4 * w)
    return Lm, yc


def main():
    out = []
    for alpha in [0.4, 0.8, 1.2]:
        err, a, b = check_curvature(alpha)
        out.append(f"curvature cross-check alpha={alpha}: max rel. deviation {err:.2e} (push {a}, curv {b})")
    # row sums L^* 1
    xs = np.logspace(-4, 4, 9)
    beta = np.linspace(0, PI / 2, 20001)[1:]
    rs = []
    for x in xs:
        w = np.sqrt((1 / 16 + x ** 2 * np.sin(beta) ** 2 / PI ** 2) / (1 + x ** 2))
        rs.append(4 * np.trapezoid(w, beta))
    out.append("L^*1 at x=tan(alpha) in 1e-4..1e4: " + " ".join(f"{r:.5f}" for r in rs) + f"  (4/pi={4/PI:.5f}, pi/2={PI/2:.5f})")
    for Y, M in [(6, 240), (10, 400), (16, 640), (24, 960)]:
        Lm, yc = build_matrix(Y, M)
        ev = np.linalg.eigvals(Lm)
        r = np.max(np.abs(ev))
        # power iteration for r(L^2) and TV growth
        v = np.zeros(M); v[M // 2] = 1.0
        norms = []
        for it in range(200):
            v = Lm @ v
            norms.append(v.sum())
        g = (norms[-1] / norms[-101]) ** (1 / 100)
        out.append(f"Y={Y}, M={M}: Perron root of truncated L = {r:.6f}; TV growth rate (start mid) = {g:.6f}; sqrt2={np.sqrt(2):.6f}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", ".txt"), "w") as f:
        f.write(txt + "\n")


if __name__ == "__main__":
    main()
