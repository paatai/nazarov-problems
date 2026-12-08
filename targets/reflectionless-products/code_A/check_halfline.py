"""Half-line measure nu = t_+^(lambda) dt, lambda = beta/2 - 1 (constructor A, Proposition 4).

(1) W(t) = int k(t-tau) dnu(tau) = t^(-beta/2) * M(lambda) with M(lambda) = B(lambda+1,1-beta) - B(beta-lambda-1,1-beta) = 0.
    Checked by direct quadrature at a few t.
(2) Boundary constant Theta = int_0^inf e(x) x^lambda dx, e(x) = int_{y>0,|x-y|<=1} sign(x-y)|x-y|^-beta y^lambda dy,
    and the closed form Theta = int_1^inf int_0^1 (X-Y)^-beta (XY)^lambda dY dX.  Both must agree and be > 0.
    e(x) is evaluated with incomplete beta / 2F1 closed forms.
"""
import mpmath as mp

mp.mp.dps = 15


def W_direct(t, beta):
    lam = beta / 2 - 1
    left = mp.quad(lambda tau: (t - tau) ** (-beta) * tau ** lam, [0, t / 2, t])
    right = mp.quad(lambda tau: (tau - t) ** (-beta) * tau ** lam, [t, 2 * t, mp.inf])
    return left - right


def e_fun(x, beta):
    lam = beta / 2 - 1
    if x <= 1:
        left = x ** (1 - beta + lam) * mp.beta(lam + 1, 1 - beta)
    else:
        left = x ** (1 - beta + lam) * mp.betainc(lam + 1, 1 - beta, (x - 1) / x, 1)
    right = x ** lam * mp.hyp2f1(-lam, 1 - beta, 2 - beta, -1 / x) / (1 - beta)
    return left - right


def theta_via_e(beta):
    lam = beta / 2 - 1
    return mp.quad(lambda x: e_fun(x, beta) * x ** lam, [0, 0.25, 1, 4, 30, mp.inf])


def theta_closed(beta):
    lam = beta / 2 - 1
    # inner(X) = X^lam * int_0^1 (X-Y)^-beta Y^lam dY = X^lam * X^(1-beta+lam) * betainc(lam+1,1-beta,0,1/X)
    inner = lambda X: X ** lam * X ** (1 - beta + lam) * mp.betainc(lam + 1, 1 - beta, 0, 1 / X)
    return mp.quad(inner, [1, 2, 10, 100, mp.inf])


if __name__ == "__main__":
    for beta in [0.2, 0.5, 0.8]:
        lam = beta / 2 - 1
        Mlam = mp.beta(lam + 1, 1 - beta) - mp.beta(beta - lam - 1, 1 - beta)
        print(f"beta={beta}: M(lambda)={mp.nstr(Mlam, 5)}, W(1)={mp.nstr(W_direct(mp.mpf(1), beta), 5)}, "
              f"W(3.7)={mp.nstr(W_direct(mp.mpf(3.7), beta), 5)}")
        print(f"   e(1e-6)={mp.nstr(e_fun(mp.mpf('1e-6'), beta), 8)} (limit 2/beta={2 / beta}),  e(0.5)={mp.nstr(e_fun(mp.mpf(0.5), beta), 6)}, "
              f"e(5)={mp.nstr(e_fun(mp.mpf(5), beta), 6)}")
        print(f"   Theta via e: {mp.nstr(theta_via_e(beta), 10)}   Theta closed form: {mp.nstr(theta_closed(beta), 10)}")
