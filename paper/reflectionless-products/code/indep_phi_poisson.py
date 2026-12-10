"""Hostile audit D: independent checks (scipy, double precision) for Theorem HL' and Lemma 3(a).

(A) Phi(lam) = int_0^inf u^(lam-1) p(u) du, p(u) = c (theta^2/((u-1)^2-theta^2))^sigma / |u-1| on |u-1| > theta,
    on a grid of lam in (0, 1+2 sigma): the roots of Phi = 1 must be exactly sigma and 1+sigma, Phi convex.
    Singularities handled by scipy.quad's algebraic weights (weight='alg') at u = 1 -+ theta.
(B) Off-centre Poisson formula (P) for the screened atom omega_{-1} = delta_{-1} + c t^sigma/(1+t) dt on intervals
    I = (x0-r, x0+r) inside (0, inf):  rho(x) = P_I(x,-1) + int_{(0,inf) \\ I} P_I(x,y) rho(y) dy, rho(x) = c x^sigma/(1+x).
    This tests the interval kernel and the sigma-harmonicity of omega_{-1} used in Lemma 3(a) and Lemma SA.
(C) Mixed density x^(sigma-1) + 3 x^sigma (Theorem HL' form) on off-centre intervals.
"""
import numpy as np
from scipy import integrate

def c_sig(s):
    return np.sin(np.pi * s) / np.pi


def Phi(lam, beta, theta):
    s = beta / 2
    c = c_sig(s)
    a, b = 1 - theta, 1 + theta
    # u in (0, a): p(u) = c theta^(2s) ((a-u)(b-u))^(-s) / (1-u)
    # small-u singularity u^(lam-1) on (0, a/2) by the alg weight at the left end, (a-u)^(-s) on (a/2, a)
    f1b = lambda u: c * theta ** (2 * s) * ((a - u) * (b - u)) ** (-s) / (1 - u)
    I1a, _ = integrate.quad(f1b, 0, a / 2, weight='alg', wvar=(lam - 1, 0), limit=400)
    I1b, _ = integrate.quad(lambda u: u ** (lam - 1) * c * theta ** (2 * s) * (b - u) ** (-s) / (1 - u),
                            a / 2, a, weight='alg', wvar=(0, -s), limit=400)
    I1 = I1a + I1b
    # u in (b, 2b): weight (u-b)^(-s)
    f2 = lambda u: u ** (lam - 1) * c * theta ** (2 * s) * (u - a) ** (-s) / (u - 1)
    I2, _ = integrate.quad(f2, b, 2 * b, weight='alg', wvar=(-s, 0), limit=400)
    # tail (2b, inf): u = 1/w gives u^(lam-1) p(u) du = w^(2s-lam) * c theta^(2s) ((1-w)^2 - theta^2 w^2)^(-s) / (1-w) dw
    h = lambda w: c * theta ** (2 * s) * ((1 - w) ** 2 - theta ** 2 * w ** 2) ** (-s) / (1 - w)
    I3, _ = integrate.quad(h, 0, 1 / (2 * b), weight='alg', wvar=(2 * s - lam, 0), limit=400)
    return I1 + I2 + I3


def PI(x, y, x0, r, s):
    return c_sig(s) * ((r * r - (x - x0) ** 2) / ((y - x0) ** 2 - r * r)) ** s / abs(x - y)


def poisson_rhs(x, x0, r, s, rho, atom=None):
    lo, hi = x0 - r, x0 + r
    tot = 0.0
    if atom is not None:
        tot += atom[1] * PI(x, atom[0], x0, r, s)
    num = r * r - (x - x0) ** 2
    # (0, lo): weight (lo - y)^(-s) at the right end; (y-x0)^2 - r^2 = (lo-y)(hi-y)
    if lo > 0:
        f = lambda y: rho(y) * c_sig(s) * (num / (hi - y)) ** s / abs(x - y)
        I, _ = integrate.quad(f, 0, lo, weight='alg', wvar=(0, -s), limit=400)
        tot += I
    f = lambda y: rho(y) * c_sig(s) * (num / (y - lo)) ** s / abs(x - y)
    I, _ = integrate.quad(f, hi, hi + 1, weight='alg', wvar=(-s, 0), limit=400)
    tot += I
    I, _ = integrate.quad(lambda y: rho(y) * PI(x, y, x0, r, s), hi + 1, np.inf, limit=400)
    tot += I
    return tot


if __name__ == "__main__":
    print("(A) roots of Phi(lam) = 1 on a grid (Phi - 1 sign changes) and values at sigma, 1+sigma")
    for beta in (0.3, 0.5, 0.8):
        s = beta / 2
        for theta in (0.3, 0.6, 0.95):
            lams = np.linspace(0.02, 1 + 2 * s - 0.02, 97)
            vals = np.array([Phi(l, beta, theta) for l in lams])
            sc = [(lams[i], lams[i + 1]) for i in range(len(lams) - 1) if (vals[i] - 1) * (vals[i + 1] - 1) < 0]
            d2 = np.diff(vals, 2)
            print(f" beta={beta} theta={theta}: Phi(sig)-1={Phi(s, beta, theta) - 1:.2e}, Phi(1+sig)-1={Phi(1 + s, beta, theta) - 1:.2e}, "
                  f"sign changes in {[(round(a, 3), round(b, 3)) for a, b in sc]}, min second difference {d2.min():.2e}")
    print("(B) Poisson formula for omega_{-1} = delta_{-1} + c t^s/(1+t) dt on off-centre points of intervals in (0,inf)")
    for beta in (0.3, 0.5, 0.8):
        s = beta / 2
        rho = lambda y, s=s: c_sig(s) * y ** s / (1 + y)
        for (x0, r, x) in ((1.0, 0.5, 0.7), (3.0, 2.5, 5.2), (0.2, 0.15, 0.33)):
            lhs = rho(x)
            rhs = poisson_rhs(x, x0, r, s, rho, atom=(-1.0, 1.0))
            print(f" beta={beta} I=({x0 - r},{x0 + r}) x={x}: rho={lhs:.12f}, Poisson={rhs:.12f}, rel.err={abs(rhs / lhs - 1):.1e}")
    print("(C) Poisson formula for x^(s-1) + 3 x^s")
    for beta in (0.3, 0.5, 0.8):
        s = beta / 2
        rho = lambda y, s=s: y ** (s - 1) + 3 * y ** s
        for (x0, r, x) in ((1.0, 0.5, 0.7), (3.0, 2.5, 5.2)):
            lhs = rho(x)
            rhs = poisson_rhs(x, x0, r, s, rho)
            print(f" beta={beta} I=({x0 - r},{x0 + r}) x={x}: rho={lhs:.12f}, Poisson={rhs:.12f}, rel.err={abs(rhs / lhs - 1):.1e}")
