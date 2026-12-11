"""Hostile audit R: numerical sanity checks of the symbol facts used in R.3 / R.4(b).

B(z) = B(z,1-beta) - B(beta-z,1-beta)   (lem:symbol(a)), G(u) = e^{-alpha u}[1+k(e^u-1)] (lem:kernelG).
Checks: (1) Re B(kappa+i xi) > 0 on a grid, beta<kappa<1+beta/2;
        (2) delta * min_{|xi|<=delta} Re B(beta+delta+i xi) >= 1/4 for small delta (R.4(b));
        (3) |B(z) - 1/(z-beta)| bounded near beta (C_H);
        (4) hat G(xi) = B(kappa+i xi) by quadrature (sign convention used in Step 4);
        (5) Fejer kernel value F_delta(pi/delta) = 2 delta/pi^3.
Evidence only.
"""
import mpmath as mp

mp.mp.dps = 30


def Bsym(z, beta):
    return mp.beta(z, 1 - beta) - mp.beta(beta - z, 1 - beta)


def check1():
    worst = None
    for beta in (0.2, 0.5, 0.8):
        sig = beta / 2
        for i in range(1, 20):
            kappa = beta + (1 + sig - beta) * i / 20.0
            for xi in [0] + [s * 10 ** e for e in (-3, -2, -1, 0, 1, 1.5, 2) for s in (1, -1)]:
                v = mp.re(Bsym(kappa + 1j * xi, beta))
                if worst is None or v < worst[0]:
                    worst = (v, beta, kappa, xi)
    print("(1) min Re B over grid:", mp.nstr(worst[0], 8), "at beta,kappa,xi =", worst[1:])


def check2_3():
    for beta in (0.2, 0.5, 0.8):
        out = []
        for delta in (0.1, 0.03, 0.01, 0.001):
            kappa = beta + delta
            m = min(mp.re(Bsym(kappa + 1j * delta * s / 10.0, beta)) for s in range(-10, 11))
            ch = max(abs(Bsym(beta + delta * mp.expj(th), beta) - 1 / (delta * mp.expj(th)))
                     for th in [mp.pi * j / 8 - mp.pi / 2 for j in range(9)])
            out.append((delta, mp.nstr(delta * m, 6), mp.nstr(ch, 6)))
        print("(2,3) beta=%.1f: (delta, delta*min Re B on |xi|<=delta, max|B-1/(z-beta)| on |z-beta|=delta, Re z>=beta):" % beta, out)


def check4():
    beta, kappa = 0.5, 0.9
    alpha = kappa - beta

    def G(u):
        x = mp.e ** u - 1
        kk = mp.sign(x) * abs(x) ** (-beta) if x != 0 else 0
        return mp.e ** (-alpha * u) * (1 + kk)

    for xi in (0.0, 0.7, 2.0):
        val = mp.quad(lambda u: G(u) * mp.expj(-u * xi), [-mp.inf, -1, 0, 1, mp.inf])
        print("(4) xi=%.1f  quad hatG = %s   B(kappa+i xi) = %s" % (xi, mp.nstr(val, 10), mp.nstr(Bsym(kappa + 1j * xi, beta), 10)))


def check5():
    d = mp.mpf("0.37")
    u = mp.pi / d
    F = d / (2 * mp.pi) * (mp.sin(d * u / 2) / (d * u / 2)) ** 2
    print("(5) F_delta(pi/delta) =", mp.nstr(F, 12), " 2delta/pi^3 =", mp.nstr(2 * d / mp.pi ** 3, 12))


if __name__ == "__main__":
    check1()
    check2_3()
    check4()
    check5()
