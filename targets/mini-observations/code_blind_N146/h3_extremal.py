"""Numerical checks (evidence only) for the H3 example.

mu = m*delta_0 + sigma, sigma has density sqrt(x-a)/(pi*x*sqrt(1-x)) on [a,1], a = m^2.
Claimed: u = U^mu + C equals G_inf - m*G_0 (Green functions of the complement of [a,1]),
u = 0 on [a,1], u = m log x + B(V(x)) on (0,a], with C = log(4/(1-a)) - m*log(W0).
"""
import numpy as np
from scipy.integrate import quad
import sys


def params(m):
    a = m * m
    W0 = (1 + m) / (1 - m)
    beta = (1 + m) * np.log(W0) - 2 * m * np.log(2 * m / (1 - m))
    C = np.log(4 / (1 - a)) - m * np.log(W0)
    return a, W0, beta, C


def joukowski_W(z, a):
    """|W|>1 with z = (1+a)/2 + (1-a)/4 (W + 1/W)."""
    t = (2 * z - 1 - a) / (1 - a)
    s = np.sqrt(t * t - 1 + 0j)
    W1, W2 = t + s, t - s
    return W1 if abs(W1) >= abs(W2) else W2


def u_formula(z, m):
    a, W0, beta, C = params(m)
    z = complex(z)
    if abs(z.imag) < 1e-300 and a <= z.real <= 1:
        return 0.0
    W = joukowski_W(z, a)
    w0 = -W0
    G_inf = np.log(abs(W))
    G_0 = np.log(abs((1 - np.conj(w0) * W) / (W - w0)))
    return G_inf - m * G_0


def sigma_density(x, m):
    a = m * m
    return np.sqrt(x - a) / (np.pi * x * np.sqrt(1 - x))


def U_mu(z, m):
    """m log|z| + int log|z-t| d sigma(t), via t = a + (1-a) sin^2(th)."""
    a = m * m
    z = complex(z)

    def integrand(th):
        t = a + (1 - a) * np.sin(th) ** 2
        dt = 2 * (1 - a) * np.sin(th) * np.cos(th)
        return np.log(abs(z - t)) * sigma_density(t, m) * dt

    pts = None
    if abs(z.imag) < 1e-14 and a < z.real < 1:
        pts = [np.arcsin(np.sqrt((z.real - a) / (1 - a)))]
    val, err = quad(integrand, 0, np.pi / 2, points=pts, limit=400, epsabs=1e-12, epsrel=1e-12)
    return m * np.log(abs(z)) + val


def sigma_mass(m):
    a = m * m
    f = lambda th: sigma_density(a + (1 - a) * np.sin(th) ** 2, m) * 2 * (1 - a) * np.sin(th) * np.cos(th)
    return quad(f, 0, np.pi / 2, limit=400)[0]


def x_level(t, m, iters=60):
    """Solve u(x) = -t on (0,a) via u(x) = m log x + B(V(x))."""
    a, W0, beta, C = params(m)
    B = lambda V: (1 + m) * np.log(V) - 2 * m * np.log(((1 + m) * V - (1 - m)) / 2)
    logx = -(t + beta) / m
    for _ in range(iters):
        x = np.exp(logx)
        # W0 - V = 4 x V W0 / ((1-a)(V W0 - 1)); fixed point for V
        V = W0
        for _ in range(60):
            V = W0 - 4 * x * V * W0 / ((1 - a) * (V * W0 - 1))
        logx = -(t + B(V)) / m
    return logx


if __name__ == "__main__":
    for m in [0.3, 0.1, 0.05]:
        a, W0, beta, C = params(m)
        print(f"m={m}: sigma mass={sigma_mass(m):.12f} (expect {1-m}), beta={beta:.6f}, 2m log(1/m)={2*m*np.log(1/m):.6f}")
        for z in [0.3 * a, 0.9 * a, a + 0.3 * (1 - a), 0.97, 1.5, -0.2, 0.5 + 0.3j, 0.01 + 0.02j, a / 2 + 1e-3j]:
            d = U_mu(z, m) + C - u_formula(z, m)
            print(f"   z={z}: U^mu+C-u_formula = {d:.2e}")
        xs = np.linspace(1e-9, 1, 200001)
        us = np.array([u_formula(x, m) for x in xs[::50]])
        print(f"   max u on [0,1] grid = {us.max():.3e}")
    c_list = [0.25, 0.5, 0.75]
    print("\nratios along the family (delta=1):")
    print(" m      c     log|E|       |F|/(|E|^c L^(c-1))   (4m/e^2)^(1-c)   |F|/(|E|^c L^(2c-2))")
    for m in [0.2, 0.1, 0.05, 0.02, 0.01, 0.005]:
        for c in c_list:
            l1 = x_level(1.0, m)
            lc = x_level(c, m)
            L = 1 - l1  # log(e/|E|)
            r1 = np.exp(lc - c * l1 - (c - 1) * np.log(L))
            r2 = np.exp(lc - c * l1 - (2 * c - 2) * np.log(L))
            print(f" {m:<6} {c:<5} {l1:11.4f}   {r1:.4e}             {(4*m/np.e**2)**(1-c):.4e}       {r2:.4f}")
    sys.stdout.flush()
