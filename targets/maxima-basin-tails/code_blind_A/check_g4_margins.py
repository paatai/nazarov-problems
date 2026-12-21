"""Numerical cross-check (evidence only) of the model inequalities used in the proof of G4,
section 4 of blind_reconstruction_A.md.  Model g(z) = z^N - R^N in the coordinate v = N log(z/R);
kappa = R^2/N ranges over [1/(4N), 1/9].  For each (N, kappa) the script evaluates on fine grids
the quantities that the proof bounds analytically and prints the worst value found, normalised as
in the text (divided by kappa where the text's bound is a multiple of kappa).

Run: nice -n 10 python3 check_g4_margins.py
"""
import numpy as np


def lam(v):
    ev = np.exp(v)
    return ev / (ev - 1.0)


def lamp(v):
    ev = np.exp(v)
    return -ev / (ev - 1.0) ** 2


def grad_model(v, kappa, N):
    """(V_x, V_y) of V_g = log|e^v - 1| - (N kappa / 2) e^{2x/N} (+ const)."""
    L = lam(v)
    return L.real - kappa * np.exp(2 * v.real / N), -L.imag


def margins(N, kappa, n=401):
    xc = np.log(kappa / (1 - kappa))
    out = {}
    # box Q = [xc-1, xc+1] x [pi-1/2, pi+1/2]
    x = np.linspace(xc - 1, xc + 1, n)
    th = np.linspace(-0.5, 0.5, n)
    X, T = np.meshgrid(x, th)
    V = X + 1j * (np.pi + T)
    out["B1 min Re Lambda'/k (>=0.26)"] = lamp(V).real.min() / kappa
    _, vy = grad_model(x + 1j * (np.pi + 0.5), kappa, N)
    out["B2 max V_y/k top (<=-0.161)"] = vy.max() / kappa
    vx, _ = grad_model(xc - 1 + 1j * (np.pi + th), kappa, N)
    out["B3 max V_x/k left (<=-0.51)"] = vx.max() / kappa
    vx, _ = grad_model(xc + 1 + 1j * (np.pi + th), kappa, N)
    out["B3 min V_x/k right (>=0.84)"] = vx.min() / kappa
    # trap Omega+ = [xc-1, 2] x [pi+1/2, 3pi-1/2]
    xt = np.concatenate([np.linspace(xc - 1, -3, n), np.linspace(-3, 2, 4 * n)])
    yt = np.linspace(np.pi + 0.5, 3 * np.pi - 0.5, 4 * n)
    _, vy = grad_model(xt + 1j * (np.pi + 0.5), kappa, N)
    out["T1 max V_y/k bottom (<=-0.161)"] = vy.max() / kappa
    _, vy = grad_model(xt + 1j * (3 * np.pi - 0.5), kappa, N)
    out["T1 min V_y/k top (>=0.161)"] = vy.min() / kappa
    vx, _ = grad_model(xc - 1 + 1j * yt, kappa, N)
    out["T2 max V_x/k left (<=-0.51)"] = vx.max() / kappa
    vx, _ = grad_model(2 + 1j * yt, kappa, N)
    out["T3 min V_x right (>=0.5)"] = vx.min()
    XT, YT = np.meshgrid(xt, yt)
    VT = XT + 1j * YT
    keep = np.abs(VT - 2j * np.pi) >= 1
    gx, gy = grad_model(VT[keep], kappa, N)
    out["T5 min |grad V_g|/k off zero disk (>=0.148)"] = np.hypot(gx, gy).min() / kappa
    # inner annulus: N q/(1-q) <= 0.45 |z|^2 at q = q1
    q1 = np.exp(xc - 1)
    out["I2 ratio at q1 (<=0.45)"] = q1 ** (1 - 2 / N) / ((1 - q1) * kappa)
    return out


def min_abs_ev_minus_1(N, kappa, n=1201):
    xc = np.log(kappa / (1 - kappa))
    x = np.concatenate([np.linspace(xc - 1.25, -1, n), np.linspace(-1, 2.25, n)])
    y = np.linspace(-np.pi + 0.25, 3 * np.pi - 0.25, 2 * n)
    X, Y = np.meshgrid(x, y)
    V = X + 1j * Y
    keep = (np.abs(V) >= 1) & (np.abs(V - 2j * np.pi) >= 1)
    return np.abs(np.exp(V[keep]) - 1).min()


if __name__ == "__main__":
    worst = {}
    for N in (10**4, 10**5, 10**6):
        for kappa in np.geomspace(1 / (4 * N), 1 / 9, 60):
            for key, val in margins(N, kappa).items():
                upper = "<=" in key
                if key not in worst:
                    worst[key] = (val, N, kappa)
                else:
                    if (upper and val > worst[key][0]) or ((not upper) and val < worst[key][0]):
                        worst[key] = (val, N, kappa)
    print("worst values over N in {1e4,1e5,1e6}, 60 log-spaced kappa in [1/(4N),1/9]:")
    for key, (val, N, kappa) in worst.items():
        print(f"  {key:45s} {val: .4f}   (N={N}, kappa={kappa:.3g})")
    print("L1 min |e^v-1| on G' (>=0.2817):",
          min(min_abs_ev_minus_1(N, k) for N in (10**4,) for k in (1 / (4 * N), 1e-2, 1 / 9)))
