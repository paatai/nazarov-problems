# Curated by Paata Ivanisvili
"""Converged nonlinear pair (K1,K2) and an independent brute force check.
   Basis for U:  E T_j(s),  E^2 (tau/L)^-4 T_j(s),  E^3 (tau/L)^-8 T_j(s)   (E = predicted local form; the 2nd and 3rd family carry the
   second and third order terms).  Newton steps with the exact linearisation at K1, first component U(1)=c.
   Check (d=3 only), using only the support function: (a) sections: boundary points of K found by the gauge min_v h(v)/<x,v> along rays inside
   the plane, area by the trapezoidal rule, maximum over the position of the plane by a parabola through 5 points;
   (b) projections: area = (1/2) int (H^2 - H'^2) with H(s)=h(sqrt(z) cos s)."""
import numpy as np, sys
from numpy.polynomial import polynomial as Po, chebyshev as Ch
from bodies import Body
from t3_nonlinear import setup, linear_matrix
from t4_adapted import symbol


def make_basis(t0, C, g1, Ns):
    L = 1 - t0
    def ev(t):
        t = np.asarray(t, float); ta = t - t0; s = 2 * ta / L - 1; out1, out2 = [], []; tt = t[..., None]
        for q, N in enumerate(Ns, 1):
            ex = q * g1 - 4 * (q - 1); E = np.exp(-q * C * (1 / ta - 1 / L)) * (ta / L) ** ex
            r = q * C / ta ** 2 + ex / ta; dr = -2 * q * C / ta ** 3 - ex / ta ** 2; I = np.eye(N)
            T0 = np.stack([Ch.chebval(s, I[j]) for j in range(N)], -1)
            T1 = np.stack([Ch.chebval(s, Ch.chebder(I[j])) * 2 / L for j in range(N)], -1)
            T2 = np.stack([Ch.chebval(s, Ch.chebder(I[j], 2)) * 4 / L ** 2 for j in range(N)], -1)
            e, r, dr = E[..., None], r[..., None], dr[..., None]
            out1.append(tt * e * (r * T0 + T1) - e * T0); out2.append(tt * e * ((r * r + dr) * T0 + 2 * r * T1 + T2))
        return np.concatenate(out1, -1), np.concatenate(out2, -1)
    return ev


def pair(d, z0, P, Q, amp, c, Ns=(12, 12, 8), M=60, its=6):
    K1, a, zs, t0, Ct = setup(d, z0, P, Q, amp)
    e = np.array([.004, .008, .012, .016, .02, .024]) * (1 - zs) / .3; S = symbol(K1, zs + e); tau = S[-1][0] - t0
    rate = np.polyfit(tau, np.log(S[-1][1] / S[1][1]) / ((S[1][0] - S[-1][0]) / tau ** 2), 3)[::-1]
    ev = make_basis(t0, rate[0], rate[1], Ns); N = sum(Ns)
    zz = zs + (1 - zs) * (1 + np.cos(np.pi * (np.arange(M) + .5) / M)) / 2; J1, p1 = K1.maxJ(zz, nq=120)
    A = linear_matrix(K1, zz, p1, ev, N, nq=120, Nc=200) / (1 - zz)[:, None]
    scale = np.max(np.abs(A), 0); A = A / scale; u1 = np.concatenate([np.ones(n) for n in Ns]) / scale
    B = np.vstack([A, u1[None, :] / np.max(np.abs(u1))]); co = np.zeros(N); hist = []; best = (9e9, co)
    mk = lambda co: Body(d, a, t0, (lambda t: tuple(q @ (co / scale) for q in ev(t))), Nc=200)
    for it in range(its):
        J2, p2 = mk(co).maxJ(zz, p1, nq=120); r = (J2 - J1) / (1 - zz); hist.append(np.max(np.abs(r)))
        if it and hist[-1] < best[0]:
            best = (hist[-1], co.copy())
        co = co - np.linalg.lstsq(B, np.append(r, (u1 @ co - c) / np.max(np.abs(u1))), rcond=1e-11)[0]
    co = best[1]
    return K1, mk(co), a, zs, t0, ev, co / scale, hist


class Direct:
    """support function only: h and h' at signed t (Chebyshev interpolants of the correction), body in R^3"""
    def __init__(self, K):
        self.K = K
    def hh(self, t):
        w, dw, x, m = self.K.fun(t)                    # x=t h+(1-t^2)h', w=h-t h'  =>  h=t x+(1-t^2) w, h'=x-t w
        return t * x + (1 - t * t) * w, x - t * w
    def radial(self, px, py2, dirx, diry, proj):
        raise NotImplementedError


def boundary(K, A, ex, R0=1.0, it=60):
    """for points A + s*(ex) (ex array of directions (xi, y, y')), find s>0 with A+s ex on the boundary.  By revolution the point (xi, rho) lies on
    the meridian curve; F(xi,rho) = max_t (t xi + sqrt(1-t^2) rho - h(t)) = 0 is solved for s; the inner maximum by Newton in the angle."""
    D = Direct(K); s = np.full(ex.shape[0], R0); th = None
    for k in range(it):
        X = A[None, :] + s[:, None] * ex; xi, rho = X[:, 0], np.hypot(X[:, 1], X[:, 2])
        th = np.arctan2(rho, xi) if th is None else th
        for _ in range(12):                                            # stationarity: x(t)=... <=> d/dth [cos th xi + sin th rho - h(cos th)] = 0
            t = np.cos(th); h, dh = D.hh(t.copy()); w, dw, x, m = K.fun(t.copy())
            g1 = -np.sin(th) * xi + np.cos(th) * rho + np.sin(th) * dh            # first derivative
            g2 = -np.cos(th) * xi - np.sin(th) * rho + np.cos(th) * dh - (m - w)  # second: -(1-t^2)h''= -(m-w)
            dth = -g1 / g2; th = th + dth
            if np.max(np.abs(dth)) < 1e-15:
                break
        t = np.cos(th); h, dh = D.hh(t.copy()); F = t * xi + np.sin(th) * rho - h
        dF = t * ex[:, 0] + np.sin(th) * (X[:, 1] * ex[:, 1] + X[:, 2] * ex[:, 2]) / rho
        ds = -F / dF; s = s + ds
        if np.max(np.abs(ds)) < 2e-15:
            break
    return s


def area_section(K, z, p, n=1200):
    """plane orthogonal to u=(sqrt(1-z), sqrt z, 0) through (p,0,0)"""
    q, r = np.sqrt(1 - z), np.sqrt(z); f1, f2 = np.array([r, -q, 0.]), np.array([0., 0., 1.]); al = 2 * np.pi * (np.arange(n) + .37) / n
    s = boundary(K, np.array([p, 0., 0.]), np.cos(al)[:, None] * f1 + np.sin(al)[:, None] * f2)
    return np.pi * np.mean(s ** 2)


def max_section(K, z, p0):
    st = 2e-3; ps = p0 + st * np.arange(-3, 4); A = np.array([area_section(K, z, q) for q in ps]); co = np.polyfit((ps - p0) / st, A - A[3], 6)[::-1]
    f = lambda y: Po.polyval(y, co); y = 0.
    for _ in range(20):
        y -= Po.polyval(y, Po.polyder(co)) / Po.polyval(y, Po.polyder(co, 2))
    return A[3] + f(y), p0 + st * y


def area_projection(K, z, n=6000):
    al = 2 * np.pi * (np.arange(n) + .31) / n; t = np.sqrt(z) * np.cos(al); h, dh = Direct(K).hh(t.copy()); H1 = -np.sqrt(z) * np.sin(al) * dh
    return np.pi * np.mean(h * h - H1 * H1)


if __name__ == "__main__":
    for args in ((3, .7, 1, -1.05, 1.0, 1e-5), (3, .7, 1, -1.05, 1.0, 3e-5), (5, .85, -1.0, .82, 3.0, 1e-5), (5, .85, -1.0, .82, 3.0, 4e-5)):
        d = args[0]; K1, K2, a, zs, t0, ev, co, hist = pair(*args); tt = np.linspace(-1, 1, 4001)
        t = np.linspace(t0, 1, 200)[1:]; psi, dpsi = [q @ co for q in ev(t)]; mm = [min(K.fun(tt.copy())[1 + 2].min(), K.fun(tt.copy())[0].min()) for K in (K1, K2)]
        print("d=%d amp=%g c=%g: z0=%.6f t0=%.6f; max|psi|=%.2e max|psi'|=%.2e; smallest radius of curvature K1 %.3f K2 %.3f" % (d, args[4], args[5], zs, t0, np.abs(psi).max(), np.abs(dpsi).max(), mm[0], mm[1]))
        print("   residual max|J2-J1|/(1-z) along the iteration:", " ".join("%.1e" % h for h in hist), flush=True)
        Kr = Body(d, a, t0, (lambda t: tuple(-q @ co for q in ev(t))), Nc=200)
        zt = zs + (1 - zs) * np.linspace(.03, .999, 23); J1, p1 = K1.maxJ(zt, nq=140); J2 = K2.maxJ(zt, p1, nq=140)[0]; Jr = Kr.maxJ(zt, p1, nq=140)[0]
        eta = np.array([.0, 1.0]); one = Body(d, a, t0, (lambda t: tuple(q @ np.eye(len(co))[1] * np.abs(psi).max() / np.abs(ev(np.linspace(t0, 1, 200)[1:])[0][:, 1]).max() for q in ev(t))), Nc=200)
        Jo = one.maxJ(zt, p1, nq=140)[0]
        print("   other grid: max|J2-J1|=%.1e;  with -psi: %.1e;  with another flat function of the same size: %.1e" % (np.abs(J2 - J1).max(), np.abs(Jr - J1).max(), np.abs(Jo - J1).max()), flush=True)
        if d == 3:
            print("   brute force:      z        M(K1)            M(K2)-M(K1)   M(-psi)-M(K1)  M(other)-M(K1)   P(K2)-P(K1)")
            for z in (.3, .75, .85, .95, .99):
                p0 = float(K1.maxJ(np.array([z]), nq=120)[1][0]); m = [max_section(K, z, p0)[0] for K in (K1, K2, Kr, one)]; P = [area_projection(K, z) for K in (K1, K2)]
                print("               %.3f  %.13f   %+.2e     %+.2e      %+.2e       %+.2e" % (z, m[0], m[1] - m[0], m[2] - m[0], m[3] - m[0], P[1] - P[0]), flush=True)
