"""Two-atom configurations with support {0} u {p} u [1, inf), 0 < p < 1 (Theorem G with n = 2, both bounded components
degenerate).  By Theorem G(ii) such a measure is
    nu = w0 delta_0 + wp delta_p + f(x) 1_{(1,inf)}(x) dx,
    f(x) = w0 P(x-1, -1) + wp P(x-1, -(1-p)) + b (x-1)^sigma,   P(u, -a) = c_sigma (u/a)^sigma / (u + a),
and it is k-reflectionless iff W(0) = W(1) and W(p) = W(1) (W is continuous at 1 with the a.e. value on (1, inf)).
Both conditions are linear in (w0, wp, b):
    row(t) . (w0, wp, b) = 0,   t in {0, p},
    row(0) = ( -1 + J(1, g0),  -p^-beta - (1-p)^-beta + J(1, gp),  J(1, gb) ),
    row(p) = ( p^-beta - 1 + J(1-p, g0),  -(1-p)^-beta + J(1-p, gp),  J(1-p, gb) ),
    J(a, g) = int_0^inf [u^-beta - (u+a)^-beta] g(u) du,  g0 = P(., -1), gp = P(., -(1-p)), gb = u^sigma.
A configuration exists for this p iff the null vector row(0) x row(p) has three entries of one sign.
Check: with wp = 0, row(0) gives b/w0 = c_sigma (2-beta)/(2 beta) (Theorem J, C_* = (2-beta)/(2 beta)).
"""
import sys
import mpmath as mp

mp.mp.dps = 25


def make(beta):
    beta = mp.mpf(beta)
    s = beta / 2
    c = mp.sin(mp.pi * s) / mp.pi

    def diff(u, a):
        # u^-beta - (u+a)^-beta, stable for large u
        return -u ** (-beta) * mp.expm1(-beta * mp.log1p(a / u))

    def J(a, g, m):
        # g(u) ~ u^sigma at 0; integrand ~ u^(-1-m) at infinity
        e = 1 / (1 - s)
        I0 = mp.quad(lambda v: diff(v ** e, a) * g(v ** e) * e * v ** (e - 1), [0, 1])
        I1 = mp.quad(lambda v: diff(v ** (-1 / m), a) * g(v ** (-1 / m)) * v ** (-1 / m - 1) / m, [0, 1])
        return I0 + I1

    def P(u, a):
        return c * (u / a) ** s / (u + a)

    def rows(p):
        p = mp.mpf(p)
        g0 = lambda u: P(u, 1)
        gp = lambda u: P(u, 1 - p)
        gb = lambda u: u ** s
        r0 = [-1 + J(1, g0, 1 + s), -p ** (-beta) - (1 - p) ** (-beta) + J(1, gp, 1 + s), J(1, gb, s)]
        rp = [p ** (-beta) - 1 + J(1 - p, g0, 1 + s), -(1 - p) ** (-beta) + J(1 - p, gp, 1 + s), J(1 - p, gb, s)]
        return r0, rp

    return beta, s, c, J, P, rows


def cross(r, q):
    return [r[1] * q[2] - r[2] * q[1], r[2] * q[0] - r[0] * q[2], r[0] * q[1] - r[1] * q[0]]


if __name__ == "__main__":
    betas = [float(x) for x in sys.argv[1:]] or [0.3, 0.5, 0.8]
    for beta in betas:
        B, s, c, J, P, rows = make(beta)
        # Theorem J check
        r0, _ = rows(mp.mpf('0.5'))
        ratio = -r0[0] / r0[2]
        print(f"beta={beta}: b/w0 from row(0) with wp=0: {mp.nstr(ratio, 15)}; "
              f"c_sigma*C_* = {mp.nstr(c * (2 - B) / (2 * B), 15)}")
        for p in ['0.02', '0.05', '0.1', '0.2', '0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '0.9', '0.95', '0.98', '0.995']:
            r0, rp = rows(mp.mpf(p))
            n = cross(r0, rp)
            nrm = max(abs(x) for x in n)
            n = [x / nrm for x in n]
            signs = ''.join('+' if x > 0 else '-' for x in n)
            print(f"  p={p}: row0={[mp.nstr(x, 6) for x in r0]} rowp={[mp.nstr(x, 6) for x in rp]} "
                  f"null=({', '.join(mp.nstr(x, 6) for x in n)}) signs={signs}")
        sys.stdout.flush()
