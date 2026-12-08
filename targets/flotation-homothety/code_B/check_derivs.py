"""Check (evidence only) of the closed-form derivatives of Lemma 2 (constructor_B.md, Section 6)
and of the pointwise bounds, on random trigonometric f with ||f||_{C^4} = 1/10, h_s = 1 + s f.
"""
import numpy as np
from nb import Body

rng = np.random.default_rng(7)
TT = np.linspace(0, np.pi, 4001)
c1, c2, Xi1, Xi2, c9 = 50 / 27, 95000 / 6561, 193.068, 17149.2, 359.675


def make(modes, s):
    return Body({k: (s * a, s * b) for k, (a, b) in modes.items()})


def fder(modes, t, d):
    out = np.zeros_like(t)
    for k, (a, b) in modes.items():
        ph = d * np.pi / 2
        out += k ** d * (a * np.cos(k * t + ph) + b * np.sin(k * t + ph))
    return out


def cnorm(modes, j):
    return sum(np.max(np.abs(fder(modes, TT, i))) for i in range(j + 1))


worst = {}
for trial in range(6):
    ks = rng.choice([4, 6, 8, 10, 12], size=3, replace=False)
    modes = {int(k): (rng.normal(), rng.normal()) for k in ks}
    sc = 0.1 / cnorm(modes, 4)
    modes = {k: (a * sc, b * sc) for k, (a, b) in modes.items()}
    a1, a2, a3 = cnorm(modes, 1), cnorm(modes, 2), cnorm(modes, 3)
    th = rng.uniform(0, np.pi, 200)
    u = rng.uniform(-0.22, 0.22, 200)
    s = rng.uniform(0.05, 0.95)
    d = 2e-2
    Bmm, Bm, B0, Bp, Bpp = (make(modes, s + j * d) for j in (-2, -1, 0, 1, 2))
    bmm, bm, b0, bp, bpp = (B.beta_plus(th, u) for B in (Bmm, Bm, B0, Bp, Bpp))
    S, C = np.sin(b0 - th), np.cos(b0 - th)
    P = B0.r(b0)
    fb, fpb = fder(modes, b0, 0), fder(modes, b0, 1)
    rf = fder(modes, b0, 0) + fder(modes, b0, 2)
    rsp = s * (fder(modes, b0, 1) + fder(modes, b0, 3))
    om = fb * C - fpb * S
    beta_s = om / (P * S)
    Gbb = -rsp * S - P * C
    Gbs = -rf * S
    beta_ss = (Gbb * beta_s ** 2 + 2 * Gbs * beta_s) / (P * S)
    D1 = lambda vmm, vm, v0, vp, vpp: (-vpp + 8 * vp - 8 * vm + vmm) / (12 * d)
    D2 = lambda vmm, vm, v0, vp, vpp: (-vpp + 16 * vp - 30 * v0 + 16 * vm - vmm) / (12 * d ** 2)
    Bs = (Bmm, Bm, B0, Bp, Bpp)
    fd_bs = D1(bmm, bm, b0, bp, bpp)
    fd_bss = D2(bmm, bm, b0, bp, bpp)
    fd_b_s = D1(*(B.bfun(th, u) for B in Bs))
    fd_b_ss = D2(*(B.bfun(th, u) for B in Bs))
    fd_X_s = D1(*(B.Xi(th, u) for B in Bs))
    fd_X_ss = D2(*(B.Xi(th, u) for B in Bs))
    B1 = make(modes, 1.0)
    dt = 1e-5
    b1 = B1.beta_plus(th, u)
    fd_bt = (B1.beta_plus(th + dt, u) - B1.beta_plus(th - dt, u)) / (2 * dt)
    pred_bt = B1.bfun(th, u) / (B1.r(b1) * np.sin(b1 - th))
    fd_Xt = (B1.Xi(th + dt, u) - B1.Xi(th - dt, u)) / (2 * dt)
    res = {
        "formula beta_s (rel)": np.max(np.abs(fd_bs - beta_s)) / np.max(np.abs(beta_s)),
        "formula beta_ss (rel)": np.max(np.abs(fd_bss - beta_ss)) / np.max(np.abs(beta_ss)),
        "formula b_s = f(beta)/S (rel)": np.max(np.abs(fd_b_s - fb / S)) / np.max(np.abs(fb / S)),
        "formula b_ss=-om^2/(PS^3) (rel)": np.max(np.abs(fd_b_ss + om ** 2 / (P * S ** 3))) / np.max(om ** 2 / (P * S ** 3)),
        "formula beta_theta = b/(rS)": np.max(np.abs(fd_bt - pred_bt)),
        "ratio |beta_s|/(c1 a1)": np.max(np.abs(beta_s)) / (c1 * a1),
        "ratio |beta_ss|/(c2 a1 a2)": np.max(np.abs(beta_ss)) / (c2 * a1 * a2),
        "ratio |Xi_s|/(Xi1 a2)": np.max(np.abs(fd_X_s)) / (Xi1 * a2),
        "ratio |Xi_ss|/(Xi2 a3^2)": np.max(np.abs(fd_X_ss)) / (Xi2 * a3 ** 2),
        "ratio |beta_th-1|/(c8 a2)": np.max(np.abs(fd_bt - 1)) / (2 * c1 * a2),
        "ratio |Xi_th|/(c9 a3)": np.max(np.abs(fd_Xt)) / (c9 * a3),
    }
    for kk, v in res.items():
        worst[kk] = max(worst.get(kk, 0.0), v)

print("max over 6 random bodies x 200 random (theta,u), |u| <= 0.22, ||f||_{C^4} = 0.1:")
for kk, v in worst.items():
    tag = "(FD error, should be small)" if kk.startswith("formula") else "(must be <= 1)"
    print(f"  {kk:32s} {v:.3e}  {tag}")
