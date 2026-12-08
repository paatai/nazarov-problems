"""Constructor B, N064: numerical checks of the local lemmas for the Archimedean spiral (evidence only).

Spiral P(theta) = b*theta*exp(i theta), traversed inwards, s = arclength from the outer end.
E(s;z) = z conj(p(s)) - |p(s)|^2/2 + i psi(s),  psi' = Im(conj(p) p'),  H(sigma) = E(s0+sigma; z) - E(s0; z),
z = Psi(s0, y) = p(s0) + i y t(s0).  H is computed from differences (no cancellation of large numbers):
  H = z (conj p - conj p0) - b^2 (th - th0)(th + th0)/2 + i b^2 (th - th0)(th^2 + th th0 + th0^2)/3.

Checks:
 (1) d/ds0 H (finite differences) agrees with the closed form
       dH/ds0 = (1 - k0 y) t0 (conj p(s) - conj p(s0)) + (z - p(s)) conj t(s) - i y;
 (2) pointwise bounds (L1)-(L4) of constructor_B.md section 3 (ratios over 0.05 <= |sigma| <= 8):
       Re H <= -(1-eps2) sigma^2/2,  |H - H0| <= km (|y| s^2/2 + |s|^3/6),
       |dH/ds0| <= k'm (|y| s^2/2 + 0.51 |s|^3),  |dH/dy - i s| <= km s^2/2;
 (3) scaling: d/ds0 log|J| is O(kappa') (~ b/rho^3), not O(kappa) (~ 1/rho), where
       J(s0,y) = int_{|sigma|<=8} exp(-v sigma + H(sigma)) d sigma  (local window only).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np

gap = 4.0
b = gap / (2 * np.pi)


def Fprim(u):
    return 0.5 * b * (u * np.sqrt(1 + u * u) + np.arcsinh(u))


def theta_of_ds(ds, th0):
    """theta with S(theta) - S(theta0) = ds, S decreasing in theta (s runs inwards)."""
    th = th0 - ds / (b * np.sqrt(1 + th0 * th0)) + 0 * ds
    for _ in range(50):
        f = (Fprim(th0) - Fprim(th)) - ds
        th = th + f / (b * np.sqrt(1 + th * th))
    return th


def frame(th):
    p = b * th * np.exp(1j * th)
    dp = b * (1 + 1j * th) * np.exp(1j * th)
    t = -dp / np.abs(dp)  # unit tangent, direction of increasing s (inwards)
    return p, t


def kappa_abs(th):
    return (th ** 2 + 2) / (b * (th ** 2 + 1) ** 1.5)


def dkappa_abs(th):
    return th * (th ** 2 + 4) / (b * b * (th ** 2 + 1) ** 3)


def signed_kappa(th0, h=1e-5):
    _, t1 = frame(theta_of_ds(-h, th0))
    _, t2 = frame(theta_of_ds(h, th0))
    return np.angle(t2 / t1) / (2 * h)


def Hfun(s_shift, th_c, sig, y):
    """H(sigma) at the base point s_c = s(th_c) + s_shift, i.e. base angle th0 = theta_of_ds(s_shift, th_c)."""
    th0 = theta_of_ds(np.array(s_shift), th_c)
    p0, t0 = frame(th0)
    z = p0 + 1j * y * t0
    th = theta_of_ds(s_shift + sig, th_c)
    p, t = frame(th)
    d = th - th0
    H = z * (np.conj(p) - np.conj(p0)) - b * b * d * (th + th0) / 2 + 1j * b * b * d * (th * th + th * th0 + th0 * th0) / 3
    return H, p, t, p0, t0, z, th0


def run(rho0, y, v=0.0, sc=8.0, n=8001):
    thc = rho0 / b
    sig = np.linspace(-sc, sc, n)
    H, ps, ts, p0, t0, z, th0 = Hfun(0.0, thc, sig, y)
    H0 = 1j * y * sig - sig ** 2 / 2
    k0 = np.sign(signed_kappa(thc)) * kappa_abs(thc)  # analytic modulus, numerical sign
    th_inner = theta_of_ds(np.array(sc), thc)
    km, dkm = kappa_abs(th_inner), dkappa_abs(th_inner)
    eps2 = km ** 2 * sc ** 2 / 3 + km * abs(y)
    m = np.abs(sig) >= 0.05
    out = {"kappa": kappa_abs(thc), "kappa'": dkappa_abs(thc), "k0signed": k0}
    out["L1"] = np.max(H.real + (1 - eps2) * sig ** 2 / 2)
    out["L2"] = np.max(np.abs(H - H0)[m] / (km * (abs(y) * sig[m] ** 2 / 2 + np.abs(sig[m]) ** 3 / 6)))
    dH = (1 - k0 * y) * t0 * (np.conj(ps) - np.conj(p0)) + (z - ps) * np.conj(ts) - 1j * y
    hfd = 1e-4
    Hp = Hfun(hfd, thc, sig, y)[0]
    Hm = Hfun(-hfd, thc, sig, y)[0]
    dH_fd = (Hp - Hm) / (2 * hfd)
    out["fd_err"] = np.max(np.abs(dH - dH_fd)[m]) / np.max(np.abs(dH))
    out["L3"] = np.max(np.abs(dH)[m] / (dkm * (abs(y) * sig[m] ** 2 / 2 + 0.51 * np.abs(sig[m]) ** 3)))
    dHy = 1j * t0 * (np.conj(ps) - np.conj(p0))
    out["L4"] = np.max(np.abs(dHy - 1j * sig)[m] / (km * sig[m] ** 2 / 2))
    w = np.full(n, sig[1] - sig[0])
    w[0] *= 0.5
    w[-1] *= 0.5

    def J_at(shift, yy):
        Hx = Hfun(shift, thc, sig, yy)[0]
        return np.sum(w * np.exp(-v * sig + Hx))

    hh = 0.05
    J = J_at(0.0, y)
    dlogJ = (np.log(abs(J_at(hh, y))) - np.log(abs(J_at(-hh, y)))) / (2 * hh)
    dy = 1e-4
    dlogJy = (np.log(abs(J_at(0.0, y + dy))) - np.log(abs(J_at(0.0, y - dy)))) / (2 * dy)
    J0 = np.sqrt(2 * np.pi) * np.exp((1j * y - v) ** 2 / 2)
    out.update({"absJ": abs(J), "JmJ0/k": abs(J - J0) / km, "dlogJ": dlogJ, "dlogJ/k'": dlogJ / dkappa_abs(thc),
                "dlogJ/k": dlogJ / kappa_abs(thc), "(dyJ+y)/k": (dlogJy + y) / kappa_abs(thc)})
    return out


if __name__ == "__main__":
    print(f"gap = {gap} (b = gap/2pi); window |sigma| <= 8; v = 0 unless stated")
    print("Must hold: L1 <= 0; L2, L3, L4 <= 1 (ratios over 0.05 <= |sigma| <= 8). fd_err: closed form vs finite differences.")
    hdr = ["rho", "y", "kappa", "kappa'", "L1", "L2", "L3", "L4", "fd_err", "|J|", "|J-J0|/km", "dlogJ/ds0", "/kappa'",
           "/kappa", "(dy+y)/kap"]
    print(" ".join(f"{h:>10s}" for h in hdr))
    for rho in [10.0, 20.0, 40.0, 80.0, 160.0, 320.0]:
        for y in [-0.5, 0.0, 0.5]:
            o = run(rho, y)
            row = [rho, y, o["kappa"], o["kappa'"], o["L1"], o["L2"], o["L3"], o["L4"], o["fd_err"], o["absJ"], o["JmJ0/k"],
                   o["dlogJ"], o["dlogJ/k'"], o["dlogJ/k"], o["(dyJ+y)/k"]]
            print(" ".join(f"{x:10.2e}" for x in row))
    print()
    print("With drift v = 0.01 (enters J only through exp(-v sigma); d/ds0 log|J| must stay O(kappa')):")
    for rho in [20.0, 80.0, 320.0]:
        for y in [-0.5, 0.5]:
            o = run(rho, y, v=0.01)
            rk1 = o["dlogJ/k'"]
            print(f"  rho={rho:6.1f} y={y:+.1f}  dlogJ/ds0={o['dlogJ']:+.3e}  ratio to kappa'={rk1:+.3f}"
                  f"  ratio to kappa={o['dlogJ/k']:+.2e}  |J|={o['absJ']:.4f}")
