"""Theorem 3 on the density nu = exp(-|y|^2/2) dy.

W(x,r) = r^{-s} int psi((y-x)/r) dnu(y), psi(u)=phi(|u|) Y(u/|u|), summed over an orthonormal basis Y of degree l.
(i)  int int |W|^2 dr/r dnu  computed directly in (|x|, r, rho)  versus  (1/2pi) int int |Phi(tau)|^2 |M_l|^2 dtau dnu;
(ii) the inequality   int int |W|^2 dr/r dnu <= (2(s-1)/(2 pi)) sup_tau |Phi|^2/b_l * int |R nu|^2 dnu.
"""
import numpy as np
from scipy.special import ive, gamma, hyp1f1
from check_identity_radial import dimH, bl

def bump(u):
    o = np.zeros_like(u); I = (u > 1) & (u < 3)
    o[I] = np.exp(-1 / ((u[I] - 1) * (3 - u[I])))
    return o
def dbump(u):
    o = np.zeros_like(u); I = (u > 1) & (u < 3); a = (u[I] - 1) * (3 - u[I])
    o[I] = np.exp(-1 / a) * (4 - 2 * u[I]) / a ** 2
    return o

def run(d, s, l):
    S = 2 * np.pi ** (d / 2) / gamma(d / 2)
    phi = bump if l == 1 else (lambda u: u ** (1 - s) * dbump(u))    # int phi u^{s-1} du = 0 for l != 1
    x, w = np.polynomial.legendre.leggauss(30); X = 4 * (x + 1); wX = 4 * w * S * X ** (d - 1) * np.exp(-X ** 2 / 2)
    h = 0.02; t = np.arange(-11, 3.0, h); rho = np.exp(t)
    hr = 0.05; lr = np.arange(-9, 5, hr); r = np.exp(lr)
    P = phi(rho[None, :] / r[:, None])                               # r x rho
    uu = np.linspace(1, 3, 4001); du = uu[1] - uu[0]
    dt = 0.06; tau = np.arange(0, 60, dt) + dt / 2
    Phi = np.array([np.sum(phi(uu) * uu ** (s - 1 + 1j * a)) * du for a in tau])
    E = np.exp(-1j * np.outer(tau, t))
    b = bl(l, tau, s, d)
    lhs = mel = 0
    for Xi, wi in zip(X, wX):
        z = Xi * rho
        A = np.sqrt(dimH(l, d) / S) * (2 * np.pi) ** (d / 2) * np.exp(-(Xi - rho) ** 2 / 2) * z ** (1 - d / 2) * ive(l + d / 2 - 1, z)
        W = r ** (-s) * h * (P @ (rho ** d * A))
        lhs += wi * hr * np.sum(W ** 2)
        M = h * (E @ (rho ** (d - s) * A))
        mel += wi * 2 * dt * np.sum(np.abs(Phi) ** 2 * np.abs(M) ** 2) / (2 * np.pi)
    a = s - 1
    R = (2 * np.pi) ** (d / 2) * 2 ** (-a / 2) * gamma((d - a) / 2) / gamma(d / 2) / d * X * hyp1f1(a / 2 + 1, d / 2 + 1, -X ** 2 / 2)
    I = np.sum(wX * R ** 2)
    K = 2 * (s - 1) / (2 * np.pi) * np.max(np.abs(Phi) ** 2 / b)
    return lhs, mel, K * I

if __name__ == "__main__":
    for d, s in [(3, 1.5), (4, 2.0), (5, 2.5)]:
        for l in [0, 1, 2, 3]:
            a, m, B = run(d, s, l)
            print(f"d={d} s={s} l={l}: direct={a:.8g}  Mellin={m:.8g} (rel {m/a-1:.1e});  bound from the identity={B:.6g}  ratio={a/B:.3f}", flush=True)
