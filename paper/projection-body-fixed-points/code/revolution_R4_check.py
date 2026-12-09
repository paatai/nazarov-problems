"""R4/R5 sanity check on K = B^3 + t D (D = unit horizontal disc), a body of revolution of type Z + C.

h_{Pi K}(theta) = |K|u^perp| = pi + per(E_theta) + pi t^2 |cos theta|, E_theta ellipse with semi-axes t, t|cos theta|,
per = 4 t E(sin^2 theta)  (scipy ellipe uses the parameter m).
h_{Pi^2 K}(theta) = |Pi K | u_theta^perp| computed numerically from h_{Pi K} (planar support function -> area).

Predictions of the R4 proof (valid without assuming (P2)):
  Pi K | n^perp = disc of radius pi + 4t                (Lemma 4.4)
  h_{Pi^2 K}(n) = pi (pi + 4t)^2
  F(Pi^2 K, n) = 4|C| R (Pi K|n^perp) = disc of radius 4 pi t^2 (pi + 4t)   (A4)-(A5)
(P2) would need  face radius / t == h_{Pi^2K}(n) / h_K(n), i.e. 4 pi t (pi+4t) == pi (pi+4t)^2 : false.
"""
import numpy as np
from scipy.special import ellipe


def HPiK(z, t):
    """h_{Pi K} at a unit vector whose |cos(polar angle)| = z."""
    return np.pi + 4 * t * ellipe(1 - z ** 2) + np.pi * t ** 2 * z


def area_from_support(p, phi):
    """Area of planar convex body with support values p at angles phi (uniform grid), circumscribed polygon."""
    x = np.c_[np.cos(phi), np.sin(phi)]
    xn = np.roll(x, -1, axis=0)
    pn = np.roll(p, -1)
    det = x[:, 0] * xn[:, 1] - x[:, 1] * xn[:, 0]
    vx = (p * xn[:, 1] - pn * x[:, 1]) / det
    vy = (x[:, 0] * pn - xn[:, 0] * p) / det
    return 0.5 * np.sum(vx * np.roll(vy, -1) - np.roll(vx, -1) * vy)


def HPi2K(theta, t, N=200000):
    phi = (np.arange(N) + 0.5) * 2 * np.pi / N
    z = np.abs(np.sin(theta) * np.cos(phi))
    return area_from_support(HPiK(z, t), phi)


def main():
    out = []
    for t in [0.3, 1.0, 2.5]:
        out.append(f"t = {t}")
        H0 = HPi2K(0.0, t)
        out.append(f"  h_Pi2K(n) numeric {H0:.10f}  predicted pi(pi+4t)^2 = {np.pi*(np.pi+4*t)**2:.10f}")
        for th in [1e-2, 3e-3, 1e-3]:
            Hth = HPi2K(th, t)
            rho = (Hth - H0 * np.cos(th)) / np.sin(th)
            out.append(f"  theta={th:g}: face-radius estimate {rho:.6f}  predicted 4 pi t^2 (pi+4t) = {4*np.pi*t**2*(np.pi+4*t):.6f}")
        # ratio test: h_{Pi^2K}/h_K at several angles (h_K = cos th + t sin th for 0<=th<=pi/2)
        ths = np.linspace(0, np.pi / 2, 7)
        rat = [HPi2K(th, t, N=40000) / (np.cos(th) + t * np.sin(th)) for th in ths]
        out.append("  h_Pi2K/h_K at theta=0..pi/2: " + " ".join(f"{r:.4f}" for r in rat))
        out.append(f"  (P2) would need face radius/t = h_Pi2K(n): {4*np.pi*t*(np.pi+4*t):.4f} vs {np.pi*(np.pi+4*t)**2:.4f}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", ".txt"), "w") as f:
        f.write(txt + "\n")


if __name__ == "__main__":
    main()
