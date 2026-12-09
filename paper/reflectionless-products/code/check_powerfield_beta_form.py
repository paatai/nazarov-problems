"""Lemma lem:powerfield of the paper (fields of t_+^gamma dt), in the Beta form stated there.

(1) For beta-1 < gamma < beta, compare
        A(gamma) = B(gamma+1,1-beta) - (gamma/p) B(beta-gamma,1-beta),   p = 1+gamma-beta,
    with the Gamma closed form used in check_power_densities.py, and with W(1) + 1/p,
    where W(1) is computed by quadrature from the definition of the renormalised field.
(2) For -1 < gamma < beta-1, compare A(gamma) = B(gamma+1,1-beta) - B(beta-gamma-1,1-beta)
    with W(1) + 1/p computed by quadrature.
(3) Sign changes of A on a grid of (-1, beta) minus {beta-1}: zeros near beta/2-1 and beta/2 only;
    the third sign change, at beta-1, is the pole where p = 0 (there the field is logarithmic).
"""
import mpmath as mp

mp.mp.dps = 30


def A_beta(b, g):
    p = 1 + g - b
    if g < b - 1:
        return mp.beta(g + 1, 1 - b) - mp.beta(b - g - 1, 1 - b)
    return mp.beta(g + 1, 1 - b) - (g / p) * mp.beta(b - g, 1 - b)


def A_gamma_form(b, g):
    return (2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) * mp.gamma(1 + g) * mp.sin(mp.pi * (b / 2 - g))
            / (mp.gamma(2 + g - b) * mp.sin(mp.pi * (b - g))))


M = 40


def q01(f):
    """int_0^1 f(u, 1-u) du for f with algebraic singularities at u=0 and u=1.

    On [0,1/2] we put u = w^M/2, on [1/2,1] we put 1-u = w^M/2; the second argument 1-u is passed
    exactly, so that no cancellation occurs near u=1.
    """
    half = mp.mpf(1) / 2
    jac = lambda w: half * M * w ** (M - 1)
    left = mp.quad(lambda w: f(half * w ** M, 1 - half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1])
    right = mp.quad(lambda w: f(1 - half * w ** M, half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1])
    return left + right


def W1_quad(b, g):
    """W(1) = int_0^1 (1-tau)^{-b} tau^g dtau + int_1^oo [tau^{-b} - (tau-1)^{-b}] tau^g dtau.

    The second integral is computed after the change of variables tau = 1/u, which turns the slowly
    decaying tail into an algebraic endpoint singularity; tau^{-b} - (tau-1)^{-b} = u^b [1 - (1-u)^{-b}],
    evaluated without cancellation.
    """
    near = q01(lambda u, omu: omu ** (-b) * u ** g)

    def far_integrand(u, omu):
        log_omu = mp.log1p(-u) if u < mp.mpf(1) / 2 else mp.log(omu)
        return u ** (b - g - 2) * (-mp.expm1(-b * log_omu))

    return near + q01(far_integrand)


def plain_quad(b, g):
    """int k(1-tau) tau^g dtau for -1 < g < b-1, with tau = 1/u on (1, oo)."""
    near = q01(lambda u, omu: omu ** (-b) * u ** g)
    far = q01(lambda u, omu: omu ** (-b) * u ** (b - g - 2))
    return near - far


def main():
    print("=== (1) beta-1 < gamma < beta ===")
    worst_gamma = 0
    worst_quad = 0
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for f in ['-0.9', '-0.5', '0', '0.25', '0.5', '0.75', '0.95']:
            g = b / 2 + mp.mpf(f) * (b / 2) if mp.mpf(f) >= 0 else b / 2 + mp.mpf(f) * (b / 2 - (b - 1))
            p = 1 + g - b
            a1 = A_beta(b, g)
            a2 = A_gamma_form(b, g)
            a3 = W1_quad(b, g) + 1 / p
            worst_gamma = max(worst_gamma, abs(a1 - a2))
            worst_quad = max(worst_quad, abs(a1 - a3))
            print(f"beta={mp.nstr(b, 2)} gamma={mp.nstr(g, 6)}  A_Beta={mp.nstr(a1, 15)}  "
                  f"|A_Beta-A_Gamma|={mp.nstr(abs(a1 - a2), 3)}  |A_Beta-(W(1)+1/p)|={mp.nstr(abs(a1 - a3), 3)}")
    print("max |A_Beta - A_Gamma| =", mp.nstr(worst_gamma, 3))
    print("max |A_Beta - (W(1)+1/p)| =", mp.nstr(worst_quad, 3))

    print("=== (2) -1 < gamma < beta-1 ===")
    worst = 0
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for f in ['0.1', '0.3', '0.5', '0.7', '0.9']:
            g = -1 + mp.mpf(f) * b
            p = 1 + g - b
            a1 = A_beta(b, g)
            plain = plain_quad(b, g)
            worst = max(worst, abs(a1 - plain))
            print(f"beta={mp.nstr(b, 2)} gamma={mp.nstr(g, 6)}  A_Beta={mp.nstr(a1, 15)}  "
                  f"|A_Beta - int k(1-tau) tau^gamma dtau|={mp.nstr(abs(a1 - plain), 3)}")
    print("max deviation =", mp.nstr(worst, 3))

    print("=== (3) sign changes of A on a grid of (-1, beta) ===")
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        n = 400
        grid = [-1 + (b + 1) * (i + mp.mpf(1) / 2) / n for i in range(n)]
        grid = [g for g in grid if abs(g - (b - 1)) > mp.mpf('1e-6')]
        changes = []
        prev = None
        for g in grid:
            s = mp.sign(A_beta(b, g))
            if prev is not None and s != prev[1]:
                changes.append((mp.nstr(prev[0], 5), mp.nstr(g, 5)))
            prev = (g, s)
        print(f"beta={mp.nstr(b, 2)}: sign changes between {changes};  beta/2-1={mp.nstr(b / 2 - 1, 5)}, "
              f"beta-1={mp.nstr(b - 1, 5)}, beta/2={mp.nstr(b / 2, 5)}")
        print(f"   A(beta/2-1)={mp.nstr(A_beta(b, b / 2 - 1), 3)}  A(beta/2)={mp.nstr(A_beta(b, b / 2), 3)}")


if __name__ == "__main__":
    main()
