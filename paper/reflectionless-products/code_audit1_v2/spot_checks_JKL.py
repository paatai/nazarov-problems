"""Paper audit 1 (version 2): independent spot checks of Lemma 8.5, Theorem J, Lemma 8.11 and Remark 8.12(b).

(1) Lemma 8.5:  c_b int_0^oo k(t-tau) tau^{b/2}/(1+tau) dtau = -(1+t)^{-b},  c_b = sin(pi b/2)/pi.
(2) Theorem J:  W(-1) - W(t) for nu^C = delta_{-1} + c_b rho_1 dt + c_b C t_+^{b/2} dt, by direct quadrature of
    int [k(-1-tau) - k(t-tau)] dnu^C(tau); expected c_b B(1+b/2,b/2) (2b/(2-b) C - 1).
(3) Lemma 8.11 / Remark 8.12(b): D(kappa) = W(lambda) - W(1) for nu = sum_{q in lambda^Z} q^kappa delta_q, computed
    (a) from the field series directly (both W(1) and W(lambda), m in [-M, M]) and
    (b) from a binomially resummed form of the series over q = lambda^m, m >= 2:
        sum_{m>=2} lambda^{m kappa}[(lambda^m-lambda)^-b - (lambda^m-1)^-b]
          = sum_{n>=1} (b)_n/n! (lambda^n-1) lambda^{2(kappa-b-n)} / (1-lambda^{kappa-b-n}).
    Checks: D(b) = 1, the recursion W(lambda) = lambda^{kappa-b}(W(1)+1), the zero for b = 1/2, lambda = 2,
    and the number of sign changes of D on a grid of 100 points of (b, 1+b).
"""
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x == 0:
        return mp.mpf(0)
    return mp.sign(x) * abs(x) ** (-b)


K_SUB = 24


def q_right(f, a, h):
    """int_a^{a+h} f, f with an integrable power singularity at a (passed as f(a, s), s = tau - a exact)."""
    return mp.quad(lambda w: f(a, h * w ** K_SUB) * h * K_SUB * w ** (K_SUB - 1) if w > 0 else mp.mpf(0), [0, 1])


def q_left(f, a, h):
    """int_{a-h}^a f, singular at a (passed as f(a, -s))."""
    return mp.quad(lambda w: f(a, -h * w ** K_SUB) * h * K_SUB * w ** (K_SUB - 1) if w > 0 else mp.mpf(0), [0, 1])


def q_tail(g, T):
    """int_T^oo g(tau) dtau for g(tau) ~ tau^{-1-a}, a > 0, via tau = T / w^K."""
    return mp.quad(lambda w: g(T / w ** K_SUB) * T * K_SUB * w ** (-K_SUB - 1) if w > 0 else mp.mpf(0), [0, 1])


def integrate_halfline(F, t):
    """int_0^oo F(tau, s) dtau, F singular at tau = 0 and tau = t; F(base, s) is evaluated at tau = base + s."""
    h = t / 2
    return (q_right(F, mp.mpf(0), h) + q_left(F, t, h) + q_right(F, t, t)
            + mp.quad(lambda tau: F(tau, mp.mpf(0)), [2 * t, 2 * t + 1]) + q_tail(lambda tau: F(tau, mp.mpf(0)), 2 * t + 1))


def lemma_screening(b, t):
    cb = mp.sin(mp.pi * b / 2) / mp.pi

    def F(base, s):
        tau = base + s
        return k(-s if base == t else t - tau, b) * tau ** (b / 2) / (1 + tau)

    return cb * integrate_halfline(F, t) + (1 + t) ** (-b)


def thmJ_difference(b, C, t):
    cb = mp.sin(mp.pi * b / 2) / mp.pi
    atom = k(0, b) - k(t + 1, b)

    def dk(base, s):
        tau = base + s
        if base != t and tau > 2 * t:
            # k(-1-tau) - k(t-tau) = (tau-t)^-b - (tau+1)^-b, without cancellation
            return (tau - t) ** (-b) * (-mp.expm1(-b * mp.log1p((1 + t) / (tau - t))))
        return k(-1 - tau, b) - k(-s if base == t else t - tau, b)

    dens = integrate_halfline(lambda base, s: dk(base, s) * (base + s) ** (b / 2) / (1 + base + s), t)
    power = integrate_halfline(lambda base, s: dk(base, s) * (base + s) ** (b / 2), t)
    return atom + cb * dens + cb * C * power


def W_series(t, b, kap, lam, M):
    s = mp.mpf(0)
    for m in range(-M, M + 1):
        q = lam ** m
        if q > 1 and q > 2 * t:
            # k(t-q) - k(-q) = q^-b - (q-t)^-b, without cancellation
            br = -q ** (-b) * mp.expm1(-b * mp.log1p(-t / q))
        else:
            br = k(t - q, b) - (k(-q, b) if q > 1 else 0)
        s += q ** kap * br
    return s


def D_resummed(b, kap, lam, nmax=None):
    lam = mp.mpf(lam)
    head = (lam - 1) ** (-b) * (1 + lam ** kap)
    j_sum = mp.nsum(lambda j: lam ** (-j * kap) * ((1 - lam ** (-j)) ** (-b) - (lam - lam ** (-j)) ** (-b)), [1, mp.inf])
    m_sum = mp.mpf(0)
    coef = mp.mpf(1)
    n = 0
    while True:
        n += 1
        coef = coef * (b + n - 1) / n
        term = coef * (lam ** n - 1) * lam ** (2 * (kap - b - n)) / (1 - lam ** (kap - b - n))
        m_sum += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 3) and n > 5:
            break
    return head - j_sum - m_sum


def main():
    print(f"mp.dps = {mp.mp.dps}")
    print("=== (1) Lemma 8.5: c_b int k(t-tau) rho_1 dtau + (1+t)^-b ===")
    worst = 0
    for b in ['0.3', '0.5', '0.8']:
        for t in ['0.1', '1', '7.5']:
            r = lemma_screening(mp.mpf(b), mp.mpf(t))
            worst = max(worst, abs(r))
            print(f"beta={b} t={t}: residual {mp.nstr(r, 3)}")
    print("max residual", mp.nstr(worst, 3))

    print("=== (2) Theorem J: W(-1) - W(t) ===")
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        cb = mp.sin(mp.pi * b / 2) / mp.pi
        Cstar = (2 - b) / (2 * b)
        for C in [mp.mpf(0), Cstar, 2 * Cstar]:
            expected = cb * mp.beta(1 + b / 2, b / 2) * (2 * b / (2 - b) * C - 1)
            devs = [abs(thmJ_difference(b, C, mp.mpf(t)) - expected) for t in ['0.3', '2', '10']]
            print(f"beta={mp.nstr(b, 2)} C={mp.nstr(C, 6)}: expected {mp.nstr(expected, 12)}, "
                  f"max deviation over t in {{0.3,2,10}}: {mp.nstr(max(devs), 3)}")

    print("=== (3) Lemma 8.11 and Remark 8.12(b) ===")
    b, lam = mp.mpf('0.5'), mp.mpf(2)
    for kap in [b, mp.mpf('0.9'), mp.mpf('1.27')]:
        M = 700
        W1 = W_series(mp.mpf(1), b, kap, lam, M)
        Wl = W_series(lam, b, kap, lam, M)
        print(f"beta=0.5 lambda=2 kappa={mp.nstr(kap, 4)}: |W(lambda) - lambda^(kappa-beta)(W(1)+1)| = "
              f"{mp.nstr(abs(Wl - lam ** (kap - b) * (W1 + 1)), 3)};  "
              f"|(W(lambda)-W(1)) - D_resummed| = {mp.nstr(abs(Wl - W1 - D_resummed(b, kap, lam)), 3)}")
    for b in ['0.3', '0.5', '0.8']:
        for lam in ['1.25', '2', '5', '30']:
            print(f"beta={b} lambda={lam}: D(beta) - 1 = {mp.nstr(D_resummed(mp.mpf(b), mp.mpf(b), mp.mpf(lam)) - 1, 3)}")
    zero = mp.findroot(lambda kp: D_resummed(mp.mpf('0.5'), kp, 2), (mp.mpf('1.26'), mp.mpf('1.28')), solver='anderson')
    print("zero of D for beta=0.5, lambda=2:", mp.nstr(zero, 15))
    print("sign changes of D on the grid kappa_i = beta + (i+1/2)/100, i = 0..99:")
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        row = []
        for lam in ['1.25', '2', '5', '30']:
            lam = mp.mpf(lam)
            grid = [b + (i + mp.mpf(1) / 2) / 100 for i in range(100)]
            vals = [D_resummed(b, kp, lam) for kp in grid]
            changes = [(grid[i], grid[i + 1]) for i in range(99) if mp.sign(vals[i]) != mp.sign(vals[i + 1])]
            z = (mp.findroot(lambda kp: D_resummed(b, kp, lam), changes[0], solver='anderson')
                 if changes else None)
            row.append(f"lambda={mp.nstr(lam, 3)}: {len(changes)} change(s), zero {mp.nstr(z, 8)}")
        print(f"  beta={mp.nstr(b, 2)} (1+beta/2={mp.nstr(1 + b / 2, 3)}): " + "; ".join(row))
    print("D(beta/2) and max D at kappa = beta*f, f in {0.02, 0.1, 0.25, 0.4}, for all 12 combinations:")
    for b in ['0.3', '0.5', '0.8']:
        b = mp.mpf(b)
        for lam in ['1.25', '2', '5', '30']:
            lam = mp.mpf(lam)
            below = max(D_resummed(b, b * mp.mpf(f), lam) for f in ['0.02', '0.1', '0.25', '0.4'])
            print(f"  beta={mp.nstr(b, 2)} lambda={mp.nstr(lam, 3)}: D(beta/2) = {mp.nstr(D_resummed(b, b / 2, lam), 3)}"
                  f"   max of the four values below beta/2 = {mp.nstr(below, 6)}")


if __name__ == "__main__":
    main()
