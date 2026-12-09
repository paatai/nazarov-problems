"""Paper audit 2 (version 2): independent checks of Lemma 8.5, Theorem J and Theorem L(ii).

(1) Lemma 8.5: c_b int_0^oo k(t-tau) tau^{b/2}/(1+tau) dtau = -(1+t)^{-b}, c_b = sin(pi b/2)/pi,
    by quadrature split at tau = t, with tau = a/u on the tail (algebraic endpoint singularity only).
(2) Theorem J: fields of nu^C = delta_{-1} + c_b t_+^{b/2}(1/(1+t) + C) dt computed from the definition (eq. (1.3)),
    W(t) = int [k(t-tau) - k(-tau) 1_{|tau|>1}] dnu(tau), k(0) = 0; check that W is the same at t = 0.5 and t = 3 and that
    W(-1) - W(t) = c_b B(1+b/2, b/2) (2 b C/(2-b) - 1), for C = f (2-b)/(2b), f in {0.5, 1, 1.5}.
(3) Theorem L(ii): W(1) for nu_{lam,kappa} = sum_j lam^{-j kappa} delta_{lam^{-j}} by binomial series summed over j in
    closed form (a different method from the scripts in code/), D(kappa) = (lam^{kappa-b} - 1) W(1) + lam^{kappa-b},
    its zero kappa*, and the field at the atoms lam^{-i}, |i| <= 3, at kappa* by direct summation.
"""
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x == 0:
        return mp.mpf(0)
    return mp.sign(x) * abs(x) ** (-b)


def integral(f, a, c, pa=1, pc=1):
    """int_a^c f; an algebraic endpoint singularity (x-a)^{-alpha} is removed by x - a = h w^{pa} with pa = 1/(1-alpha),
    and likewise at c with pc."""
    m = (a + c) / 2
    h = m - a
    left = mp.quad(lambda w: f(a + h * w ** pa) * h * pa * w ** (pa - 1) if w > 0 else mp.mpf(0), [0, 1])
    right = mp.quad(lambda w: f(c - h * w ** pc) * h * pc * w ** (pc - 1) if w > 0 else mp.mpf(0), [0, 1])
    return left + right


def tail(f, a, b):
    """int_a^oo f(tau) dtau for f(tau) = O(tau^{-1-b/2}), via tau = a u^{-M}, M = 4/b (integrand O(u) at u = 0)."""
    M = 4 / b
    return mp.quad(lambda u: f(a * u ** (-M)) * a * M * u ** (-M - 1) if u > 0 else mp.mpf(0), [0, 1])


def renorm_bracket(x, tau, b):
    """k(x - tau) - k(-tau) for tau > max(1, 2|x|), without cancellation:
    = tau^{-b} [1 - (1 - x/tau)^{-b}] = -tau^{-b} expm1(-b log1p(-x/tau))."""
    return -tau ** (-b) * mp.expm1(-b * mp.log1p(-x / tau))


def sing0(G, L, b):
    """int_0^L v^{-b} G(v) dv = L^{1-b} p int_0^1 G(L w^p) dw with p = 1/(1-b); the offset v is passed exactly."""
    p = 1 / (1 - b)
    return L ** (1 - b) * p * mp.quad(lambda w: G(L * w ** p), [0, 1])


def kernel_part(t, dens, a, b):
    """int_0^a k(t - tau) dens(tau) dtau, with the singularity at tau = t (if 0 < t < a) integrated in v = |t - tau|."""
    if t <= 0:
        return mp.quad(lambda tau: k(t - tau, b) * dens(tau), [0, 1, a])
    left = mp.quad(lambda tau: (t - tau) ** (-b) * dens(tau), [0, t / 2])
    near_left = sing0(lambda v: dens(t - v), t / 2, b)
    near_right = sing0(lambda v: dens(t + v), a - t, b)
    return left + near_left - near_right


def screening(b, t):
    cb = mp.sin(mp.pi * b / 2) / mp.pi
    dens = lambda tau: tau ** (b / 2) / (1 + tau)
    a = 2 * t + 2
    val = kernel_part(t, dens, a, b) + tail(lambda tau: k(t - tau, b) * dens(tau), a, b)
    return cb * val + (1 + t) ** (-b)


def field_J(b, C, t):
    cb = mp.sin(mp.pi * b / 2) / mp.pi
    dens = lambda tau: cb * tau ** (b / 2) * (1 / (1 + tau) + C)
    a = 2 * max(abs(t), 1) + 2
    val = kernel_part(t, dens, a, b)
    val += mp.quad(lambda tau: tau ** (-b) * dens(tau), [1, a])  # -int_1^a k(-tau) dens
    val += tail(lambda tau: renorm_bracket(t, tau, b) * dens(tau), a, b)
    atom = k(t + 1, b)  # atom at -1; |-1| = 1 is not > 1, so no renormalisation term
    return atom + val


def W1_geometric(b, lam, kap):
    """W(1) for nu_{lam,kappa}, by sum over n of binomial coefficients times geometric sums over j."""
    s = mp.mpf(0)
    c = mp.mpf(1)
    n = 0
    while True:
        if n > 0:
            c *= (b + n - 1) / n
        p = lam ** (-(kap + n))
        term = c * p / (1 - p)  # atoms lam^{-j}, j >= 1: lam^{-j kappa} (1 - lam^{-j})^{-b}
        if n >= 1:
            q = lam ** (kap - b - n)
            term -= c * q / (1 - q)  # atoms lam^m, m >= 1, renormalised
        s += term
        if n > 20 and abs(term) < mp.mpf(10) ** (-mp.mp.dps - 5):
            break
        n += 1
    return s


def D(b, lam, kap):
    r = lam ** (kap - b)
    return (r - 1) * W1_geometric(b, lam, kap) + r


def W_atom_direct(b, lam, kap, i, J=4000):
    """W at the atom lam^{-i}, by direct summation over |j| <= J (renormalised)."""
    t = lam ** (-i)
    s = mp.mpf(0)
    for j in range(-J, J + 1):
        tau = lam ** (-j)
        m = lam ** (-j * kap)
        if m < mp.mpf(10) ** (-mp.mp.dps - 5) and j > 0:
            continue
        if tau > 2 * t + 2:
            s += m * renorm_bracket(t, tau, b)
        else:
            s += m * (k(t - tau, b) - (k(-tau, b) if tau > 1 else 0))
    return s


def main():
    print("=== (1) Lemma 8.5 screening identity: c_b int k(t-tau) tau^{b/2}/(1+tau) + (1+t)^{-b} ===")
    worst = 0
    for b in ['0.25', '0.6', '0.9']:
        for t in ['0.003', '0.3', '2.5', '17']:
            d = abs(screening(mp.mpf(b), mp.mpf(t)))
            worst = max(worst, d)
    print("max deviation over beta in {0.25,0.6,0.9}, t in {0.003,0.3,2.5,17}:", mp.nstr(worst, 3))

    print("=== (2) Theorem J: fields from the definition ===")
    for b in ['0.25', '0.6', '0.9']:
        b = mp.mpf(b)
        cb = mp.sin(mp.pi * b / 2) / mp.pi
        Cstar = (2 - b) / (2 * b)
        for f in ['0.5', '1', '1.5']:
            C = mp.mpf(f) * Cstar
            Wm1 = field_J(b, C, mp.mpf(-1))
            Wa = field_J(b, C, mp.mpf('0.5'))
            Wb = field_J(b, C, mp.mpf(3))
            pred = cb * mp.beta(1 + b / 2, b / 2) * (2 * b * C / (2 - b) - 1)
            print(f"beta={mp.nstr(b, 3)} C={f}*C*: W(-1)-W(0.5)={mp.nstr(Wm1 - Wa, 12)}  predicted={mp.nstr(pred, 12)}"
                  f"  |diff|={mp.nstr(abs(Wm1 - Wa - pred), 3)}  |W(0.5)-W(3)|={mp.nstr(abs(Wa - Wb), 3)}")

    print("=== (3) Theorem L(ii): kappa* by geometric summation ===")
    for b, lam in [('0.5', '2'), ('0.3', '30'), ('0.8', '1.25')]:
        b = mp.mpf(b)
        lam = mp.mpf(lam)
        Db = D(b, lam, b)
        kstar = mp.findroot(lambda x: D(b, lam, x), (b + mp.mpf('0.01'), 1 + b - mp.mpf('0.01')), solver='anderson')
        print(f"beta={mp.nstr(b, 2)} lambda={mp.nstr(lam, 3)}: D(beta)={mp.nstr(Db, 20)}  kappa*={mp.nstr(kstar, 18)}  "
              f"in (1+b/2,1+b): {1 + b / 2 < kstar < 1 + b}")
        if lam == 2:
            vals = [W_atom_direct(b, lam, kstar, i) for i in range(-3, 4)]
            spread = max(vals) - min(vals)
            print(f"   field at atoms lam^-i, |i|<=3, direct sums (|j|<=4000): spread {mp.nstr(spread, 3)}; "
                  f"value {mp.nstr(vals[3], 15)}; predicted r/(1-r) with r=lam^(kappa*-b): "
                  f"{mp.nstr(lam ** (kstar - b) / (1 - lam ** (kstar - b)), 15)}")


if __name__ == "__main__":
    main()
