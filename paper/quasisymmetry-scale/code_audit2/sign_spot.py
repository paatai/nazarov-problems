"""Independent spot check of the sign mechanism (Prop. 4.8 / Prop. 7.1) with the surrogate F(zeta)=exp(e^R(e^zeta-1)).

Ball arithmetic (python-flint). Evidence only. Single-threaded.
u(eps*w) = Re sum_{j=1}^N phi_j rho^j w^j F_{n,j}(xi),  xi = eps^2|w|^2/(1+eps^2|w|^2),  eps = tan(c/(2n)).
"""
import flint
from flint import arb, acb, arb_series

flint.ctx.prec = 500
n, N, rho, R, a = 480, 470, arb(5) / 2, arb(3) / 2, arb(3)
flint.ctx.cap = N + 1  # default series length is 10

eR = R.exp()
inner = arb_series([0] + [eR / arb(k).fac() for k in range(1, N + 1)], prec=N + 1)
_ser = inner.exp()
phi = [_ser[j] for j in range(N + 1)]  # Taylor coefficients of exp(e^R(e^z - 1))
_z = -rho
print("check: truncated series at zeta=-rho:", sum(phi[j] * _z ** j for j in range(N + 1)).str(10),
      " exact:", (eR * (_z.exp() - 1)).exp().str(10))


def Fnj(j, xi):
    s, term = arb(0), arb(1)
    for k in range(0, n + 1):
        s += term
        term = term * (-n + k) * (n + 1 + k) / ((k + 1) * (1 + j + k)) * xi
    return s


def u_at(c, w):
    eps = (arb(c) / (2 * n)).tan()
    xi = eps ** 2 * abs(w) ** 2 / (1 + eps ** 2 * abs(w) ** 2)
    tot = acb(0)
    wp = acb(1)
    rp = arb(1)
    for j in range(1, N + 1):
        wp *= w
        rp *= rho
        tot += phi[j] * rp * wp * Fnj(j, xi)
    theta = 2 * (eps * abs(w)).atan()
    from flint import arb as A
    # P_n(cos theta) = F_{n,0}(sin^2(theta/2))
    Pn = Fnj(0, (theta / 2).sin() ** 2)
    return tot.real, -Pn


def in_H(w):
    z = acb(rho) * w
    return abs(z.imag) <= arb.pi() / 2 and z.real >= -a * (-R).exp()


pts = [acb(-1), acb(-0.5), acb(0, 0.9), acb(0.6, 0.75), acb(-0.3, 0.9), acb(0.8), acb(0.3, 0.2)]
for c in [1.0, 2.0, 2.7]:
    for w in pts:
        u, mP = u_at(c, w)
        print("c=%.1f w=%s inH=%s  u=%s  -P_n(cos theta)=%s" % (c, w.str(3), in_H(w), u.str(6, radius=False), mP.str(6, radius=False)))
