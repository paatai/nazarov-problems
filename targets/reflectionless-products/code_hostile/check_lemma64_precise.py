"""Re-check of Lemma 6.4 and Theta with singularity-removing substitutions (|x-v|^{-beta} dv = dr/(1-beta)
after x-v = r^{1/(1-beta)}), since plain tanh-sinh loses accuracy for beta near 1 / small lambda+1."""
import mpmath as mp

mp.mp.dps = 30


def F_lemma64(x, beta):
    rho = lambda v: (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)
    p = 1 / (1 - beta)
    left = mp.quad(lambda r: rho(x - r ** p), [0, (1 + x) ** (1 - beta)]) * p
    right = mp.quad(lambda r: rho(x + r ** p), [0, (1 - x) ** (1 - beta)]) * p
    return left - right


def getoor_integral(y, beta):
    rho = lambda v: (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)
    p = 1 / (1 - beta)
    # near part |v-y|<eta via v = y +- r^p ; |y-v|^{-1-beta} dv = p r^{-p} dr
    eta = min(1 - abs(y), mp.mpf('0.5')) / 2
    R = eta ** (1 - beta)
    near = mp.quad(lambda r: (2 * rho(y) - rho(y + r ** p) - rho(y - r ** p)) * p * r ** (-p), [0, R])
    far = mp.quad(lambda v: (rho(y) - rho(v)) * abs(y - v) ** (-1 - beta), [-mp.inf, -1, y - eta])
    far += mp.quad(lambda v: (rho(y) - rho(v)) * abs(y - v) ** (-1 - beta), [y + eta, 1, mp.inf])
    return near + far


if __name__ == "__main__":
    for beta in [mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.95'), mp.mpf('0.99')]:
        C = mp.pi * beta / mp.sin(mp.pi * beta / 2)
        err = max(abs(F_lemma64(mp.mpf(x), beta) - C * mp.mpf(x)) for x in ['-0.9', '-0.3', '0.1', '0.55', '0.97'])
        G = getoor_integral(mp.mpf('0.3'), beta)
        print(f"beta={float(beta)}: max|F(x)-C_beta x| = {float(err):.1e};  Getoor integral(y=0.3) - pi/sin(pi beta/2) = "
              f"{float(G - mp.pi / mp.sin(mp.pi * beta / 2)):.1e}")
    for beta in [mp.mpf('0.1'), mp.mpf('0.3')]:
        lam = beta / 2 - 1
        q = 1 / (lam + 1)  # u = w^q: u^lam du = q dw
        Th_log = mp.quad(lambda w: (1 - w ** q) ** (-beta) * mp.log(1 / w ** q) * q, [0, mp.mpf('0.5'), 1])
        Th_closed = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
        print(f"beta={float(beta)}: Theta log-integral={float(Th_log):.12f} closed={float(Th_closed):.12f}")


def getoor_integral_sym(y, beta):
    rho = lambda v: (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)
    eta = (1 - abs(y)) / 2
    near = mp.quad(lambda u: (2 * rho(y) - rho(y + u) - rho(y - u)) * u ** (-1 - beta), [0, eta])
    far = mp.quad(lambda v: (rho(y) - rho(v)) * abs(y - v) ** (-1 - beta), [-mp.inf, -1, y - eta])
    far += mp.quad(lambda v: (rho(y) - rho(v)) * abs(y - v) ** (-1 - beta), [y + eta, 1, mp.inf])
    return near + far


if __name__ == "__main__":
    for beta in [mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.95'), mp.mpf('0.99')]:
        for y in [mp.mpf('0.3'), mp.mpf('-0.7')]:
            G = getoor_integral_sym(y, beta)
            print(f"(symmetric 2nd difference) beta={float(beta)} y={float(y)}: Getoor integral - pi/sin(pi beta/2) = "
                  f"{float(G - mp.pi / mp.sin(mp.pi * beta / 2)):.1e}")
