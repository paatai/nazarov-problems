"""Hostile audit A, item 2: independent numerical checks (evidence only) of
 Lemma 1.3: int_D |K_alpha(z,w)| dA(z) = (alpha+1) 2F1(1-alpha/2, 1-alpha/2; 2; |w|^2)  (mpmath adaptive quadrature);
 Lemma 1.2: P_alpha(2 Re f) = f + conj f(0) for a test f, at a few points z (mpmath 2-D quadrature);
 A4 step: f = P_alpha(2u) - f(0) for f(0) real.
"""
import mpmath as mp

mp.mp.dps = 20


def kernel_L1_quad(alpha, r):
    # int_D |1 - z wbar|^{-2-alpha} dA(z) with |w| = r: polar coordinates in z, inner angle integral by quadrature
    def inner(rho):
        return mp.quad(lambda t: abs(1 - rho * r * mp.e ** (1j * t)) ** (-2 - alpha), [0, mp.pi / 2, mp.pi, 2 * mp.pi])
    val = mp.quad(lambda rho: rho * inner(rho), [0, 0.5, 0.9, 1])
    return (alpha + 1) * (1 - r * r) ** alpha / mp.pi * val


def closed(alpha, r):
    return (alpha + 1) * mp.hyp2f1(1 - alpha / 2, 1 - alpha / 2, 2, r * r)


def main():
    print("Lemma 1.3: quadrature vs closed form of int |K_alpha(.,w)| dA")
    for alpha in [mp.mpf("0.69"), mp.mpf("1.14"), mp.mpf(3)]:
        for r in [mp.mpf(0), mp.mpf("0.5"), mp.mpf("0.84"), mp.mpf("0.95")]:
            q = kernel_L1_quad(alpha, r)
            c = closed(alpha, r)
            print(f"  alpha={mp.nstr(alpha, 4):5s} |w|={mp.nstr(r, 3):5s} quad={mp.nstr(q, 12)}  closed={mp.nstr(c, 12)}  "
                  f"rel.diff={mp.nstr(abs(q - c) / c, 3)}")

    print("Lemma 1.2 / A4: P_alpha(2u)(z) vs f(z) + f(0) for f = 0.3 + z/(1-0.6z)^2 + 1j*z^3 (Im f(0) = 0)")
    f = lambda w: mp.mpf("0.3") + w / (1 - mp.mpf("0.6") * w) ** 2 + 1j * w ** 3
    for alpha in [mp.mpf("0.69"), mp.mpf("1.14")]:
        for z in [mp.mpc("0.3", "0.2"), mp.mpc("-0.5", "0.4")]:
            def integrand(rho, t):
                w = rho * mp.e ** (1j * t)
                K = (alpha + 1) * (1 - rho * rho) ** alpha / (mp.pi * (1 - z * mp.conj(w)) ** (2 + alpha))
                return K * 2 * mp.re(f(w)) * rho
            val = mp.quad(integrand, [0, 0.5, 0.9, 1], [0, mp.pi, 2 * mp.pi])
            print(f"  alpha={mp.nstr(alpha, 4)} z={mp.nstr(z, 3)}: P(2u)={mp.nstr(val, 10)}  f(z)+f(0)={mp.nstr(f(z) + f(0), 10)}")


if __name__ == "__main__":
    main()
