"""(N1') Same quantity as (N1) in check_kernel.py, computed with all singularities removed analytically, to show that
the residuals of (N1) for small beta are quadrature error:
Phi(lam) = int_0^inf u^(lam-1) p(u) du,  p(u) = c_sigma (theta^2/((u-1)^2-theta^2))^sigma / |u-1| on |u-1| > theta.
With a = 1-theta, b = 1+theta and d = distance to the nearest endpoint, (u-1)^2-theta^2 = d (2 theta + d), |u-1| = theta + d.
Substitutions: u = v^(1/lam) on [0, a/2]; d = w^e with e = 1/(1-sigma) next to a and b (the factor d^(-sigma) e w^(e-1)
equals e); u = 1/w followed by w = v^(1/m), m = 1 + 2 sigma - lam, on [2b, inf).
"""
import mpmath as mp

mp.mp.dps = 40


def phi(lam, beta, theta):
    s = mp.mpf(beta) / 2
    c = mp.sin(mp.pi * s) / mp.pi
    th = mp.mpf(theta)
    lam = mp.mpf(lam)
    a, b = 1 - th, 1 + th
    p = lambda u: c * (th ** 2 / ((u - 1) ** 2 - th ** 2)) ** s / abs(u - 1)
    e = 1 / (1 - s)
    # p(endpoint +- d) * d^sigma
    q = lambda d: c * th ** (2 * s) * (2 * th + d) ** (-s) / (th + d)
    I1 = mp.quad(lambda v: p(v ** (1 / lam)) / lam, [0, (a / 2) ** lam])
    I2 = mp.quad(lambda w: (a - w ** e) ** (lam - 1) * q(w ** e) * e, [0, (a / 2) ** (1 / e)])
    I3 = mp.quad(lambda w: (b + w ** e) ** (lam - 1) * q(w ** e) * e, [0, b ** (1 / e)])
    g = lambda w: (1 / w) ** (lam - 1) * p(1 / w) / w ** 2
    # g(w) ~ C w^(2 sigma - lam) at 0; w = v^(1/m), m = 1 + 2 sigma - lam > 0, makes the integrand bounded
    m = 1 + 2 * s - lam
    I4 = mp.quad(lambda v: g(v ** (1 / m)) * v ** (1 / m - 1) / m, [0, (1 / (2 * b)) ** m])
    return I1 + I2 + I3 + I4


if __name__ == "__main__":
    print("(N1') Phi(sigma)-1 and Phi(1+sigma)-1 after removing all singularities (mp.dps = 40)")
    for beta in (0.3, 0.5, 0.8):
        s = mp.mpf(beta) / 2
        for theta in (0.25, 0.5, 0.9):
            e1 = phi(s, beta, theta) - 1
            e2 = phi(1 + s, beta, theta) - 1
            print(f" beta={beta} theta={theta}: Phi(sig)-1={mp.nstr(e1, 3)}, Phi(1+sig)-1={mp.nstr(e2, 3)}")
