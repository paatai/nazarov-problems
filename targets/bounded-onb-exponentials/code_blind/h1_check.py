"""End-to-end sanity check (evidence only) of the H1 construction for 0 < delta < 2pi/3.

x in 3I, y = x - 1/2, theta(x) = pi + delta*y, a = cos(3 delta/4),
w(x) = delta/(2 pi (1-a)) * sqrt(cos^2(delta y/2) - a^2)/cos(delta y/2),  u_n(x) = phi_n(e^{i theta(x)}).
Closed forms: M = max_{3I} w = (delta/2pi) cot(3delta/8); m = min_I w = delta/(2pi(1-a)) sqrt(c^2-a^2)/c, c = cos(delta/4);
S^2 = sup_n sup_I |u_n|^2 <= (1-a) c/(c-a);  C(delta) = max(sqrt(M/m), S (Mm)^{1/4}).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss


def weight(x, d):
    a = np.cos(3 * d / 4)
    y = x - 0.5
    cy = np.cos(d * y / 2)
    return np.where(np.abs(y) <= 1.5, d / (2 * np.pi * (1 - a)) * np.sqrt(np.maximum(cy ** 2 - a ** 2, 0)) / cy, 0.0)


def u_vals(x, d, nmax):
    a = np.cos(3 * d / 4)
    rho = np.sqrt(1 - a * a)
    z = np.exp(1j * (np.pi + d * (x - 0.5)))
    P = np.ones_like(z)
    Ps = np.ones_like(z)
    out = [P.copy()]
    for _ in range(nmax - 1):
        P, Ps = (z * P + a * Ps) / rho, (Ps + a * z * P) / rho
        out.append(P.copy())
    return np.array(out)


def closed(d):
    a = np.cos(3 * d / 4)
    c = np.cos(d / 4)
    M = d / (2 * np.pi) / np.tan(3 * d / 8)
    m = d / (2 * np.pi * (1 - a)) * np.sqrt(c * c - a * a) / c
    S2 = (1 - a) * c / (c - a)
    C = max(np.sqrt(M / m), np.sqrt(S2) * (M * m) ** 0.25)
    return M, m, S2, C


def main():
    # quadrature on 3I with y = 1.5 cos(beta) (removes the sqrt endpoint behaviour of w)
    xb, wb = leggauss(3000)
    beta = (xb + 1) * np.pi / 2
    xq = 0.5 + 1.5 * np.cos(beta)
    wq = wb * np.pi / 2 * 1.5 * np.sin(beta)
    xI = np.linspace(0, 1, 4001)
    xall = np.linspace(-1, 2, 6001)
    worst = 0
    print(" delta    M(num)/M  m(num)/m  S2num/S2  orthoErr(n<150)  C(delta)   S(Mm)^(1/4)")
    for d in list(np.linspace(0.02, 2 * np.pi / 3 - 1e-3, 25)) + [1e-3]:
        M, m, S2, C = closed(d)
        Mn = weight(xall, d).max()
        mn = weight(xI, d).min()
        U = u_vals(xI, d, 1500)
        S2n = np.max(np.abs(U) ** 2)
        Uq = u_vals(xq, d, 150)
        G = (Uq * (wq * weight(xq, d))) @ Uq.conj().T
        oe = np.max(np.abs(G - np.eye(150)))
        worst = max(worst, C)
        print(f"{d:7.4f}  {Mn / M:8.5f}  {mn / m:8.5f}  {S2n / S2:8.5f}  {oe:10.2e}     {C:.5f}   "
              f"{np.sqrt(S2) * (M * m) ** 0.25:.4f}")
    print(f"sup over grid of C(delta) = {worst:.6f};  (9/8)^(1/4) = {(9 / 8) ** 0.25:.6f}")

    # independent check: span{u_n} = span{e^{i j delta x}} via Christoffel functions, small N, moderate delta
    print("Christoffel-function check (basis independence): max rel. diff on I")
    for d in [0.4, 1.0, 1.8]:
        for N in [3, 6, 9]:
            E = np.exp(1j * np.outer(np.arange(N), d * xq))
            G = (E * (wq * weight(xq, d))) @ E.conj().T
            EI = np.exp(1j * np.outer(np.arange(N), d * xI))
            K1 = np.real(np.sum(EI.conj() * np.linalg.solve(G, EI), axis=0))
            K2 = np.sum(np.abs(u_vals(xI, d, N)) ** 2, axis=0)
            print(f"  delta={d}, N={N}: {np.max(np.abs(K1 - K2) / K2):.2e}")


if __name__ == "__main__":
    main()
