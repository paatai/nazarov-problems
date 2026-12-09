"""Paper audit 2 (version 2): high-precision check of the Beta form of A(gamma) in Lemma 8.3(a).

For beta-1 < gamma < beta, p = 1 + gamma - beta, the paper states W_gamma(1) + 1/p = A(gamma) with
    A(gamma) = B(gamma+1, 1-beta) - (gamma/p) B(beta-gamma, 1-beta).
Here W_gamma(1) is computed WITHOUT quadrature and without the integration by parts of the paper:
    W(1) = int_0^1 (1-tau)^{-b} tau^g dtau + int_1^2 [tau^{-b} - (tau-1)^{-b}] tau^g dtau
         + int_2^oo [tau^{-b} - (tau-1)^{-b}] tau^g dtau.
  * first term: B(g+1, 1-b) (Euler's integral);
  * third term: tau^{-b} - (tau-1)^{-b} = -sum_{n>=1} (b)_n/n! tau^{-b-n} for tau > 1, so the term equals
        -sum_{n>=1} (b)_n/n! 2^{p-n}/(n-p)       (geometric convergence, ratio 1/2);
  * second term: with tau = 1/(1-v), v in (0,1/2], tau^g [tau^{-b} - (tau-1)^{-b}] dtau
        = (1-v)^{-p-1} [1 - v^{-b}] dv     (since tau-1 = v/(1-v)),
    so it equals (2^p - 1)/p - sum_{m>=0} (p+1)_m/m! 2^{-(m+1-b)}/(m+1-b)   (geometric convergence).
Every series is summed until the terms drop below 10^{-(dps+10)}.
The same is done in the range -1 < gamma < beta-1 (plain field, A = B(g+1,1-b) - B(b-g-1,1-b)).
"""
import mpmath as mp

mp.mp.dps = 50
EPS = mp.mpf(10) ** (-(mp.mp.dps + 10))


def tail_series(b, p):
    """int_2^oo [tau^{-b} - (tau-1)^{-b}] tau^g dtau, p = 1 + g - b < 1."""
    s = mp.mpf(0)
    c = mp.mpf(1)
    n = 0
    while True:
        n += 1
        c *= (b + n - 1) / n  # (b)_n / n!
        term = c * mp.power(2, p - n) / (n - p)
        s += term
        if abs(term) < EPS and n > 10:
            break
    return -s


def middle_series(b, p):
    """int_1^2 [tau^{-b} - (tau-1)^{-b}] tau^g dtau = int_0^{1/2} (1-v)^{-p-1} (1 - v^{-b}) dv."""
    first = (mp.power(2, p) - 1) / p if p != 0 else mp.log(2)
    s = mp.mpf(0)
    c = mp.mpf(1)
    m = 0
    while True:
        if m > 0:
            c *= (p + m) / m  # (p+1)_m / m!
        term = c * mp.power(2, -(m + 1 - b)) / (m + 1 - b)
        s += term
        if abs(term) < EPS and m > 10:
            break
        m += 1
    return first - s


def W1_series(b, g):
    p = 1 + g - b
    return mp.beta(g + 1, 1 - b) + middle_series(b, p) + tail_series(b, p)


def A_beta(b, g):
    p = 1 + g - b
    if g < b - 1:
        return mp.beta(g + 1, 1 - b) - mp.beta(b - g - 1, 1 - b)
    return mp.beta(g + 1, 1 - b) - (g / p) * mp.beta(b - g, 1 - b)


def A_gamma_form(b, g):
    return (2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) * mp.gamma(1 + g) * mp.sin(mp.pi * (b / 2 - g))
            / (mp.gamma(2 + g - b) * mp.sin(mp.pi * (b - g))))


def plain_W1(b, g):
    """For -1 < g < b-1: W(1) = int k(1-tau) tau^g dtau - int_1^oo k(-tau) tau^g dtau (both absolutely convergent).
    int k(1-tau) tau^g = B(g+1,1-b) - int_1^oo (tau-1)^{-b} tau^g dtau; compute the last one by series too:
    int_1^2 (tau-1)^{-b} tau^g dtau = int_0^{1/2} v^{-b} (1-v)^{-p-1} dv and
    int_2^oo (tau-1)^{-b} tau^g dtau = sum_{n>=0} (b)_n/n! 2^{p-n}/(n-p)   (here p < 0)."""
    p = 1 + g - b
    s_mid = mp.mpf(0)
    c = mp.mpf(1)
    m = 0
    while True:
        if m > 0:
            c *= (p + m) / m
        term = c * mp.power(2, -(m + 1 - b)) / (m + 1 - b)
        s_mid += term
        if abs(term) < EPS and m > 10:
            break
        m += 1
    s_tail = mp.mpf(0)
    c = mp.mpf(1)
    n = 0
    while True:
        if n > 0:
            c *= (b + n - 1) / n
        term = c * mp.power(2, p - n) / (n - p)
        s_tail += term
        if abs(term) < EPS and n > 10:
            break
        n += 1
    plain = mp.beta(g + 1, 1 - b) - (s_mid + s_tail)
    renorm = -1 / p  # -int_1^oo k(-tau) tau^g dtau = int_1^oo tau^{g-b} dtau = -1/p
    return plain + renorm


def main():
    print("=== (1) beta-1 < gamma < beta: the 21 points of check_powerfield_beta_form.py, 50 digits ===")
    worst = 0
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for f in ['-0.9', '-0.5', '0', '0.25', '0.5', '0.75', '0.95']:
            g = b / 2 + mp.mpf(f) * (b / 2) if mp.mpf(f) >= 0 else b / 2 + mp.mpf(f) * (b / 2 - (b - 1))
            p = 1 + g - b
            a_series = W1_series(b, g) + 1 / p
            a1 = A_beta(b, g)
            a2 = A_gamma_form(b, g)
            d1 = abs(a1 - a_series)
            worst = max(worst, d1)
            print(f"beta={mp.nstr(b, 2)} gamma={mp.nstr(g, 6)}  W(1)+1/p={mp.nstr(a_series, 25)}  "
                  f"|A_Beta-series|={mp.nstr(d1, 3)}  |A_Gamma-series|={mp.nstr(abs(a2 - a_series), 3)}")
    print("max |A_Beta - (W(1)+1/p) by series| =", mp.nstr(worst, 3))

    print("=== (2) gamma close to beta (p close to 1), where quadrature is hardest ===")
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for eps in ['1e-2', '1e-3', '1e-5']:
            g = b - mp.mpf(eps)
            p = 1 + g - b
            a_series = W1_series(b, g) + 1 / p
            print(f"beta={mp.nstr(b, 2)} gamma=beta-{eps}  |A_Beta - series|={mp.nstr(abs(A_beta(b, g) - a_series), 3)}"
                  f"  A={mp.nstr(a_series, 15)}")

    print("=== (3) -1 < gamma < beta-1 (plain field), series ===")
    worst = 0
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for f in ['0.1', '0.3', '0.5', '0.7', '0.9']:
            g = -1 + mp.mpf(f) * b
            p = 1 + g - b
            a_series = plain_W1(b, g) + 1 / p
            d = abs(A_beta(b, g) - a_series)
            worst = max(worst, d)
    print("max |A_Beta - (W(1)+1/p) by series| over 15 points =", mp.nstr(worst, 3))

    print("=== (4) gamma = beta/2: W(1) = -2/(2-beta) by series ===")
    for b in ['0.3', '0.5', '0.8', '0.95', '0.05']:
        b = mp.mpf(b)
        w1 = W1_series(b, b / 2)
        print(f"beta={mp.nstr(b, 3)}  W(1)={mp.nstr(w1, 30)}  W(1)+2/(2-beta)={mp.nstr(w1 + 2 / (2 - b), 3)}")


if __name__ == "__main__":
    main()
