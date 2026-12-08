"""Check the small-amplitude expansion of the tangent-chord map in the cw-distance coordinate r.

ell(r) = r + rt,  rt(theta - 2 arctan r(theta)) = r(theta)   (rt = ccw distance function).
Claimed (constructor_A.md, Lemma 5.1): with r = rho0 + u, R = shift by 2*beta, kappa = 2/(1+rho0^2),
a2 = -2 rho0/(1+rho0^2)^2:
  ell - 2 rho0 = u + u o R + (kappa/2) ((u^2)') o R + [(kappa^2/2)(u^2 u')' + (a2/3)(u^3)'] o R + O(u^4).
Also checks the order-3 resonant condition at beta = pi/4 for r = rho0 + d*u + d^2*v.
"""
import numpy as np

G = 2048
th = 2 * np.pi * np.arange(G) / G


def make_fun(coef_c, coef_s):
    """trig polynomial f(x) = sum c_m cos(m x) + s_m sin(m x) and derivative."""
    m = np.arange(len(coef_c))

    def f(x):
        x = np.atleast_1d(x)
        return np.cos(np.outer(x, m)) @ coef_c + np.sin(np.outer(x, m)) @ coef_s

    def df(x):
        x = np.atleast_1d(x)
        return -np.sin(np.outer(x, m)) @ (coef_c * m) + np.cos(np.outer(x, m)) @ (coef_s * m)
    return f, df


def ell_r(f, df):
    """ell on the uniform grid for r = f (trig polynomial)."""
    # rt(t) = r(x) where x - 2 arctan r(x) = t
    x = th + 2 * np.arctan(f(th))
    for _ in range(50):
        g = x - 2 * np.arctan(f(x)) - th
        dg = 1 - 2 * df(x) / (1 + f(x) ** 2)
        step = g / dg
        x = x - step
        if np.max(np.abs(step)) < 1e-15:
            break
    return f(th) + f(x)


def fourier(g):
    return np.fft.fft(g) / G


if __name__ == "__main__":
    beta = np.pi / 4
    rho0 = np.tan(beta)
    kappa = 2 / (1 + rho0 ** 2)
    a2 = -2 * rho0 / (1 + rho0 ** 2) ** 2
    shift = int(round(2 * beta / (2 * np.pi) * G))  # 2 beta = pi/2 -> G/4 points
    # generic u (trig poly) to test the expansion
    rng = np.random.default_rng(0)
    cc = np.zeros(6); ss = np.zeros(6)
    cc[1:] = rng.normal(size=5) / np.arange(1, 6) ** 2
    ss[1:] = rng.normal(size=5) / np.arange(1, 6) ** 2
    fu, dfu = make_fun(cc, ss)
    U = fu(th)
    k = np.fft.fftfreq(G, 1.0 / G)

    def D(g):
        return np.real(np.fft.ifft(1j * k * np.fft.fft(g)))

    def Rs(g):
        return np.roll(g, -shift)  # (g o R)(theta) = g(theta + 2 beta)

    print("expansion check (generic u): eps, |ell - order<=2|, |ell - order<=3|")
    for eps in [0.02, 0.01, 0.005]:
        f = lambda x, e=eps: rho0 + e * fu(x)
        dfn = lambda x, e=eps: e * dfu(x)
        L = ell_r(f, dfn) - 2 * rho0
        u = eps * U
        o1 = u + Rs(u)
        o2 = Rs(kappa / 2 * D(u ** 2))
        o3 = Rs(kappa ** 2 / 2 * D(u ** 2 * D(u)) + a2 / 3 * D(u ** 3))
        print(f"  {eps:.3f}  {np.max(np.abs(L - o1 - o2)):.3e}  {np.max(np.abs(L - o1 - o2 - o3)):.3e}")

    # order-3 resonant condition, beta = pi/4, u = sin 2 theta (kernel), v = -(kappa/4)(u^2)' - a2/(3 kappa) u^2
    print("\nresonant (m = 2 mod 4) part of ell for r = rho0 + d u + d^2 v; columns: d, v=0, v=formula")
    uc = np.zeros(3); us = np.zeros(3); us[2] = 1.0
    for d in [0.04, 0.02, 0.01, 0.005]:
        res = []
        for use_v in [False, True]:
            def f(x, d=d, use_v=use_v):
                u = np.sin(2 * np.atleast_1d(x))
                v = (-(kappa / 4) * 2 * np.sin(4 * np.atleast_1d(x)) - a2 / (3 * kappa) * u ** 2) if use_v else 0 * u
                return rho0 + d * u + d * d * v

            def dfn(x, d=d, use_v=use_v):
                x = np.atleast_1d(x)
                du = 2 * np.cos(2 * x)
                dv = (-(kappa / 4) * 8 * np.cos(4 * x) - a2 / (3 * kappa) * 2 * np.sin(2 * x) * du) if use_v else 0 * x
                return d * du + d * d * dv
            L = ell_r(f, dfn)
            F = fourier(L)
            mask = (np.abs(k) % 4 == 2)
            res.append(np.max(np.abs(F[mask])) * 2)
        print(f"  {d:.3f}  {res[0]:.3e}  {res[1]:.3e}")
