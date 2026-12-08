"""Numerical checks of Lemma 8.2 and of the last step in the proof of Proposition G(ii), Section 8.3(e).

(1) Lemma 8.2: F(x) = int_{-1}^1 k(x-v) (1-v^2)^(beta/2) dv = C_beta x, C_beta = pi beta / sin(pi beta/2), at five
    points x; the substitution x - v = +-r^(1/(1-beta)) removes the singularity |x-v|^(-beta).
(2) The singular integral in the proof of Lemma 8.2,
        int_R (rho(y) - rho(v)) |y-v|^(-1-beta) dv = pi / sin(pi beta/2),   rho(v) = (1-v^2)_+^(beta/2),
    at two points y: the part |v - y| < eta as a symmetric second difference (evaluated with expm1/log1p, so that
    rounding errors stay integrable), the part |v| > 1 in closed form, and the rest by quadrature.
(3) Proposition G(ii): int_0^1 (1-u)^(-beta) u^lambda log(1/u) du = B(beta/2, 1-beta) pi cot(pi beta/2),
    lambda = beta/2 - 1, with the substitution u = w^(1/(lambda+1)).
"""
import mpmath as mp

mp.mp.dps = 30


def rho(v, beta):
    return (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)


def free_field(x, beta):
    p = 1 / (1 - beta)
    left = mp.quad(lambda r: rho(x - r ** p, beta), [0, (1 + x) ** (1 - beta)]) * p
    right = mp.quad(lambda r: rho(x + r ** p, beta), [0, (1 - x) ** (1 - beta)]) * p
    return left - right


def second_difference(y, u, beta):
    """2 rho(y) - rho(y+u) - rho(y-u) for |y| + u < 1."""
    A = 1 - y * y
    ep = (-2 * y * u - u * u) / A
    em = (2 * y * u - u * u) / A
    return -A ** (beta / 2) * (mp.expm1(beta / 2 * mp.log1p(ep)) + mp.expm1(beta / 2 * mp.log1p(em)))


def singular_integral(y, beta):
    eta = (1 - abs(y)) / 2
    near = mp.quad(lambda u: second_difference(y, u, beta) * u ** (-1 - beta), [0, eta])
    g = lambda v: (rho(y, beta) - rho(v, beta)) * abs(y - v) ** (-1 - beta)
    mid = mp.quad(g, [-1, y - eta]) + mp.quad(g, [y + eta, 1])
    outer = rho(y, beta) * ((1 + y) ** (-beta) + (1 - y) ** (-beta)) / beta
    return near + mid + outer


if __name__ == "__main__":
    print("(1) Lemma 8.2 and (2) the singular integral in its proof")
    for beta in [mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.95'), mp.mpf('0.99')]:
        C = mp.pi * beta / mp.sin(mp.pi * beta / 2)
        err = max(abs(free_field(mp.mpf(x), beta) - C * mp.mpf(x)) for x in ['-0.9', '-0.3', '0.1', '0.55', '0.97'])
        target = mp.pi / mp.sin(mp.pi * beta / 2)
        dev = [singular_integral(mp.mpf(y), beta) - target for y in ['0.3', '-0.7']]
        print(f"   beta={float(beta)}: max|F(x) - C_beta x| over 5 points = {float(err):.1e};  singular integral - "
              f"pi/sin(pi beta/2) at y=0.3, -0.7: {float(dev[0]):.1e}, {float(dev[1]):.1e}")
    print("(3) Proposition G(ii): logarithmic integral vs closed form of Theta")
    for beta in [mp.mpf('0.1'), mp.mpf('0.3')]:
        lam = beta / 2 - 1
        q = 1 / (lam + 1)  # u = w^q: u^lam du = q dw
        Th_log = mp.quad(lambda w: (1 - w ** q) ** (-beta) * mp.log(1 / w ** q) * q, [0, mp.mpf('0.5'), 1])
        Th_closed = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
        print(f"   beta={float(beta)}: log-integral={float(Th_log):.12f}  closed form={float(Th_closed):.12f}  "
              f"difference={float(Th_log - Th_closed):.1e}")
