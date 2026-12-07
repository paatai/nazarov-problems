"""Model quantities of Theorem B for a centred ellipse with semi-axes a (along u=(cos phi, sin phi)) and b=1, any orientation.
  Lt  = (2/pi) int_Q A = (2/pi^2) int_{T(Q)} |z|^{-3/2} dz = (4/pi^2) int_0^{2pi} rho(w)^{1/2} dw   (rho = radial function of T(Q))
  Lam = Lt + int_Q g,  g = E_Y psi(|Y|) as in model.py (n=0 phase exact; K largest other amplitudes Monte Carlo; Gaussian rest).
Amplitudes over the box |n|_inf <= R; the variance outside the box by the polar integral (a^2/pi^2) int h(w)^{-3} / r_box(w) dw.
Uniform midpoint grid on [-1/2,1/2] x [0,1/2] (g is even).  Usage: python3 rot_model.py Ngrid M a_list phi
"""
import sys
import numpy as np

rng = np.random.default_rng(2026)


def Lt_exact(a, phi, nodes=64):
    c, s = np.cos(phi), np.sin(phi)
    T = np.array([[a * c, a * s], [-s, c]])
    Ti = np.linalg.inv(T)
    corners = np.array([[0.5, 0.5], [-0.5, 0.5], [-0.5, -0.5], [0.5, -0.5]]) @ T.T
    angs = np.sort(np.mod(np.arctan2(corners[:, 1], corners[:, 0]), 2 * np.pi))
    angs = np.concatenate([angs, [angs[0] + 2 * np.pi]])
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    tot = 0.0
    for a0, a1 in zip(angs[:-1], angs[1:]):
        for b0, b1 in zip(np.linspace(a0, a1, 17)[:-1], np.linspace(a0, a1, 17)[1:]):
            th = 0.5 * (b1 - b0) * xg + 0.5 * (b1 + b0)
            om = np.stack([np.cos(th), np.sin(th)])
            rho = 0.5 / np.abs(Ti @ om).max(axis=0)
            tot += np.sum(0.5 * (b1 - b0) * wg * np.sqrt(rho))
    return 4 / np.pi ** 2 * tot


def outside_var(a, phi, R):
    c, s = np.cos(phi), np.sin(phi)
    th = (np.arange(200000) + 0.5) * 2 * np.pi / 200000
    h = np.sqrt(a * a * (np.cos(th) * c + np.sin(th) * s) ** 2 + (-np.cos(th) * s + np.sin(th) * c) ** 2)
    rbox = R / np.maximum(np.abs(np.cos(th)), np.abs(np.sin(th)))
    return (a * a / np.pi ** 2) * np.mean(h ** -3.0 / rbox) * 2 * np.pi


def run(a, phi, Ngrid=160, M=3000, K=32, R=60):
    c, s = np.cos(phi), np.sin(phi)
    nn = np.arange(-R, R + 1)
    N1, N2 = np.meshgrid(nn, nn, indexing="ij")
    N1 = N1.ravel().astype(float)
    N2 = N2.ravel().astype(float)
    i0 = np.where((N1 == 0) & (N2 == 0))[0][0]
    vout = outside_var(a, phi, R + 0.5)
    x1s = (np.arange(Ngrid) + 0.5) / Ngrid - 0.5
    x2s = (np.arange(Ngrid // 2) + 0.5) / Ngrid
    G = 0.0
    for x1 in x1s:
        for x2 in x2s:
            e1 = x1 + N1
            e2 = x2 + N2
            h = np.sqrt(a * a * (e1 * c + e2 * s) ** 2 + (-e1 * s + e2 * c) ** 2)
            amp = (a / np.pi) * h ** -1.5
            a0 = amp[i0]
            sumsq = (amp ** 2).sum() + vout
            amp[i0] = 0.0
            idx = np.argpartition(amp, -K)[-K:]
            top = amp[idx]
            rest_var = max(0.5 * (sumsq - a0 ** 2 - (top ** 2).sum()), 0.0)
            Y = np.cos(2 * np.pi * rng.random((M, K))) @ top + np.sqrt(rest_var) * rng.standard_normal(M)
            y = np.abs(Y)
            m = np.minimum(1.0, y / a0)
            psi = (2 / np.pi) * (y * np.arcsin(m) - a0 * (1 - np.sqrt(1 - m * m)))
            G += psi.mean()
    G *= 2.0 / (Ngrid * Ngrid)
    Lt = Lt_exact(a, phi)
    return Lt, Lt + G


if __name__ == "__main__":
    Ngrid = int(sys.argv[1])
    M = int(sys.argv[2])
    As = [float(v) for v in sys.argv[3].split(",")]
    phi = float(sys.argv[4])
    for a in As:
        Lt, Lam = run(a, phi, Ngrid=Ngrid, M=M)
        print(f"phi={phi:.4f} a/b={a:5.1f}  Lt={Lt:.4f}  Lam={Lam:.4f}  ratio={Lam/Lt:.4f}  [Ngrid={Ngrid}, M={M}]", flush=True)
