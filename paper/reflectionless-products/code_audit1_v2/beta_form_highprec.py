"""Paper audit 1 (version 2): high-precision check of the Beta form of A(gamma), Lemma 8.3(a) (lem:powerfield).

For beta-1 < gamma < beta, p = 1+gamma-beta, the paper states
    A(gamma) = W_gamma(1) + 1/p = B(gamma+1,1-beta) - (gamma/p) B(beta-gamma,1-beta).
Independent evaluation of W_gamma(1) at 50 digits, without the substitution u = w^M/2 of code/:
    W(1) = int_0^1 (1-t)^-b t^g dt + int_1^2 [t^-b - (t-1)^-b] t^g dt + int_2^oo [t^-b - (t-1)^-b] t^g dt,
the last term by the binomial series t^-b - (t-1)^-b = -sum_{n>=1} (b)_n/n! t^{-b-n} (|1/t| <= 1/2),
    int_2^oo t^{g-b-n} dt = 2^{p-n}/(n-p),
which converges geometrically; the first two integrals by tanh-sinh with the endpoint singularities split off.
Also: the Gamma form of the record (constructor/blind), the continued Beta form of the constructor,
and the code/ quadrature W1_quad with M = 40 (as in code/) and with larger M.
"""
import mpmath as mp

mp.mp.dps = 50


def A_beta_form(b, g):
    p = 1 + g - b
    return mp.beta(g + 1, 1 - b) - (g / p) * mp.beta(b - g, 1 - b)


def A_gamma_form(b, g):
    return (2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) * mp.gamma(1 + g) * mp.sin(mp.pi * (b / 2 - g))
            / (mp.gamma(2 + g - b) * mp.sin(mp.pi * (b - g))))


def A_continued_beta(b, g):
    # constructor's N(gamma) = B(gamma+1,1-b) - B(b-gamma-1,1-b), B(a,c)=Gamma(a)Gamma(c)/Gamma(a+c) continued
    return mp.beta(g + 1, 1 - b) - mp.gamma(b - g - 1) * mp.gamma(1 - b) / mp.gamma(-g)


def tail_series(b, g):
    p = 1 + g - b
    s = mp.mpf(0)
    n = 1
    term_coef = mp.mpf(1)
    while True:
        term_coef = term_coef * (b + n - 1) / n          # (b)_n / n!
        term = term_coef * mp.power(2, p - n) / (n - p)
        s += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 5) and n > 10:
            break
        n += 1
    return -s


def q0h(f, K=16):
    """int_0^{1/2} f(s) ds for f with an integrable power singularity at s = 0, via s = w^K/2."""
    h = mp.mpf(1) / 2
    return mp.quad(lambda w: f(h * w ** K) * h * K * w ** (K - 1) if w > 0 else mp.mpf(0), [0, 1])


def W1_independent(b, g):
    # the singular endpoints t = 1 are moved to s = 0 (t = 1 -+ s), so that no cancellation occurs in 1 - t
    h = mp.mpf(1) / 2
    near = q0h(lambda t: (1 - t) ** (-b) * t ** g) + q0h(lambda s: s ** (-b) * (1 - s) ** g)
    mid = (q0h(lambda s: ((1 + s) ** (-b) - s ** (-b)) * (1 + s) ** g)
           + mp.quad(lambda t: (t ** (-b) - (t - 1) ** (-b)) * t ** g, [1 + h, 2]))
    return near + mid + tail_series(b, g)


def W1_quad_codeM(b, g, M):
    """The quadrature of code/check_powerfield_beta_form.py, with the exponent M as a parameter."""
    half = mp.mpf(1) / 2

    def q01(f):
        jac = lambda w: half * M * w ** (M - 1)
        left = mp.quad(lambda w: f(half * w ** M, 1 - half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1])
        right = mp.quad(lambda w: f(1 - half * w ** M, half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1])
        return left + right

    near = q01(lambda u, omu: omu ** (-b) * u ** g)

    def far_integrand(u, omu):
        log_omu = mp.log1p(-u) if u < half else mp.log(omu)
        return u ** (b - g - 2) * (-mp.expm1(-b * log_omu))

    return near + q01(far_integrand)


def main():
    print(f"mp.dps = {mp.mp.dps}")
    print("=== the 21 points of code/check_powerfield_beta_form.py, part (1) ===")
    worst_ind = 0
    worst_forms = 0
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for f in ['-0.9', '-0.5', '0', '0.25', '0.5', '0.75', '0.95']:
            g = b / 2 + mp.mpf(f) * (b / 2) if mp.mpf(f) >= 0 else b / 2 + mp.mpf(f) * (b / 2 - (b - 1))
            p = 1 + g - b
            a_beta = A_beta_form(b, g)
            a_gam = A_gamma_form(b, g)
            a_cont = A_continued_beta(b, g)
            a_ind = W1_independent(b, g) + 1 / p
            d_forms = max(abs(a_beta - a_gam), abs(a_beta - a_cont))
            worst_forms = max(worst_forms, d_forms)
            worst_ind = max(worst_ind, abs(a_beta - a_ind))
            print(f"beta={mp.nstr(b, 2)} gamma={mp.nstr(g, 6):>8} p={mp.nstr(p, 5):>7}  A_Beta={mp.nstr(a_beta, 25)}"
                  f"  |Beta-Gamma|,|Beta-contBeta|<={mp.nstr(d_forms, 3)}  |Beta-(W1_indep+1/p)|={mp.nstr(abs(a_beta - a_ind), 3)}")
    print("max over the 21 points: |A_Beta - other closed forms| =", mp.nstr(worst_forms, 3),
          "  |A_Beta - independent quadrature| =", mp.nstr(worst_ind, 3))

    print("=== the flagged point gamma = 0.2925, beta = 0.3 (p = 0.9925) ===")
    b = mp.mpf('0.3')
    g = b / 2 + mp.mpf('0.95') * (b / 2)
    p = 1 + g - b
    a_beta = A_beta_form(b, g)
    print("A, Beta form            :", mp.nstr(a_beta, 45))
    print("A, Gamma form           :", mp.nstr(A_gamma_form(b, g), 45))
    print("A, continued Beta form  :", mp.nstr(A_continued_beta(b, g), 45))
    print("W(1)+1/p, independent   :", mp.nstr(W1_independent(b, g) + 1 / p, 45))
    for M in [40, 200, 400, 800]:
        val = W1_quad_codeM(b, g, M) + 1 / p
        print(f"W(1)+1/p, code/ quadrature with M={M:>3} (transformed singularity w^{mp.nstr(M * (1 - p) - 1, 3)}): "
              f"|A_Beta - quad| = {mp.nstr(abs(a_beta - val), 3)}")


if __name__ == "__main__":
    main()
