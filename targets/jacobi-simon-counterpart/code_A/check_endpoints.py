# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for the case of double zeros at +-2 and in the interior together.

(1) quartic density of H_A for x_j = eps( U + (-1)^j W + 2 Re(zeta e^{i theta j}) ), A = (x-x0)^2 (4-x^2)^2 * positive:
    predicted  (1/2)L_4 = D( |zeta|^4/(4 sin^2) + 4 nu^2 |zeta|^2 ) + (5/8)(B0 U^4 + Bpi W^4) + (1/2) sum_w a(w)|b_w|^2,
    nu = (cot(theta/2) U - tan(theta/2) W)/4.
(2) limit eps^{-3} H_A for z = zeta chi(t) e^{i beta t}, u = U chi(t), w = W chi(t), with the second order correction V.
(3) KdV limit: eps^{-7/2} H_A(eps u(eps^{1/2} j)) -> (B0/2) int u''^2 - 5 u u'^2 + (5/4) u^4.
"""
import numpy as np
from numpy.polynomial import polynomial as P
from check_limit import cos_coeffs, H, bump
from check_cubic import H_per

def data(theta, extra=(2.0, 0.3, 0.5)):
    x0 = 2 * np.cos(theta)
    A = P.polymul(P.polymul([-x0, 1.0], [-x0, 1.0]), P.polymul([4.0, 0, -1.0], [4.0, 0, -1.0]))
    A = P.polymul(A, extra)
    d2 = P.polyder(A, 2)
    D = 0.5 * P.polyval(x0, d2) * 4 * np.sin(theta) ** 2
    return A, D, 0.5 * P.polyval(2.0, d2), 0.5 * P.polyval(-2.0, d2)

def bfreq(theta, zeta):
    fr = {}
    for w1, z1 in ((theta, zeta), (-theta, np.conj(zeta))):
        for w2, z2 in ((theta, zeta), (-theta, np.conj(zeta))):
            for sig in (0, np.pi):
                k = (lambda u: 1 / np.tan(u / 2)) if sig == 0 else (lambda u: np.tan(u / 2))
                key = round((w1 + w2 + sig) % (2 * np.pi), 9) % round(2 * np.pi, 9)
                fr[key] = fr.get(key, 0) - k(w1) * k(w2) * z1 * z2 / 8
    return fr

if __name__ == "__main__":
    M = 60
    j = np.arange(2 * M)
    for (m, zeta, U, W) in [(11, 0.8 * np.exp(0.3j), 0.7, 0.0), (17, 0.5, 0.6, -0.9), (23, 0.9j, -0.8, 0.5), (41, 0.6, 1.0, 1.0), (7, 0, 1.0, 0.7)]:
        th = 2 * np.pi * m / (2 * M)
        A, D, B0, Bp = data(th)
        s = cos_coeffs(A)
        a = lambda f: P.polyval(2 * np.cos(f), A)
        nu = (U / np.tan(th / 2) - W * np.tan(th / 2)) / 4
        pred = D * (abs(zeta) ** 4 / (4 * np.sin(th) ** 2) + 4 * nu ** 2 * abs(zeta) ** 2) + 5 / 8 * (B0 * U ** 4 + Bp * W ** 4)
        pred += 0.5 * sum(a(w) * abs(b) ** 2 for w, b in bfreq(th, zeta).items())
        x = U + (-1.0) ** j * W + 2 * np.real(zeta * np.exp(1j * th * j))
        f = lambda e: np.real(H_per((e * x).astype(complex), s)) / (2 * M)
        o = [(f(e) + f(-e)) / 2 / e ** 4 for e in (0.04, 0.02)]
        print(f"theta={th:.3f} zeta={zeta:.3f} U={U} W={W}: numeric {(4*o[1]-o[0])/3:.6f} predicted {pred:.6f}")
    print("--- (2) slowly modulated test with u, w present")
    th = 1.1
    A, D, B0, Bp = data(th)
    s = cos_coeffs(A)
    U, W, zeta, beta = 0.8, -0.5, 0.9, 1.3
    nu = (U / np.tan(th / 2) - W * np.tan(th / 2)) / 4
    tt = np.linspace(-1, 1, 40001)
    c = bump(tt); dc = np.gradient(c, tt)
    # |z' - 2 i nu chi z|^2 with z = zeta chi e^{i beta t}
    pred = D * np.trapezoid(abs(zeta) ** 2 * (dc ** 2 + (beta * c - 2 * nu * c ** 2) ** 2) + abs(zeta) ** 4 * c ** 4 / (4 * np.sin(th) ** 2), tt) + 5 / 8 * (B0 * U ** 4 + Bp * W ** 4) * np.trapezoid(c ** 4, tt)
    for eps in (0.02, 0.01, 0.005, 0.0025):
        jm = 2 * int(np.ceil(1 / eps / 2)) + 4
        jj = np.arange(-jm, jm)
        t = eps * jj
        z = zeta * bump(t) * np.exp(1j * beta * t)
        x = eps * (U * bump(t) + (-1.0) ** jj * W * bump(t) + 2 * np.real(z * np.exp(1j * th * jj)))
        v = np.zeros(len(jj), complex)
        for w1, z1 in ((th, z), (-th, np.conj(z))):
            for w2, z2 in ((th, z), (-th, np.conj(z))):
                for sig in (0, np.pi):
                    k = (lambda u: 1 / np.tan(u / 2)) if sig == 0 else (lambda u: np.tan(u / 2))
                    v += k(w1) * k(w2) * z1 * z2 / 8 * np.exp(1j * (w1 + w2 + sig) * jj)
        x = x + eps ** 2 * np.real(v)
        print("eps", eps, "H/eps^3", H(x[0::2] / 2, x[1::2], s) / eps ** 3, "predicted", pred)
    print("--- (3) KdV limit")
    A = P.polymul([-2.0, 1.0], [-2.0, 1.0]); s = cos_coeffs(A); B0 = 1.0
    for sign in (1, -1):
        for h in (0.1, 0.05, 0.025):
            jm = 2 * int(np.ceil(1 / h / 2)) + 4
            jj = np.arange(-jm, jm); r = h * jj
            u = lambda r: sign * 5 * bump(r) * (1 + 0.5 * np.sin(2 * r))
            rr = np.linspace(-1, 1, 40001); uu = u(rr); u1 = np.gradient(uu, rr); u2 = np.gradient(u1, rr)
            K = np.trapezoid(u2 ** 2 - 5 * uu * u1 ** 2 + 1.25 * uu ** 4, rr)
            x = h ** 2 * u(r)
            print("sign", sign, "h", h, "H/h^7", H(x[0::2] / 2, x[1::2], s) / h ** 7, "B0/2 K", 0.5 * B0 * K)
