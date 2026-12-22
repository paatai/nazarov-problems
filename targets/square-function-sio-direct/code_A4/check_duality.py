# Curated by Paata Ivanisvili
# constructor_A4.md, Theorem 1 (duality s <-> d-s): the dual of a kernel of order kap in dimension d has the multipliers
#   b^D_l(tau) = b_l(tau) |Gamma((l+s+i tau)/2)|^2 / |Gamma((l+kap+i tau)/2)|^2,   s = d-kap.
# Test: the kernel D is computed from these multipliers alone (sum over l, integral over tau), and its vertex sum is
# compared with 0 (dual of a null form) or with const * p_s (dual of the kernel VL_0 and of the positive form of order 5).
import numpy as np
from scipy.special import loggamma, gammaln

def bhat(L, d, l, tau):                         # (2.9) of riesz-null-forms-integer/constructor_A.md, without 2 pi^{d/2}
    Dl, x, eta = d/2 + 1, (l - 1)/2, tau/2
    G = lambda u: np.exp(loggamma(x + u + 1j*eta) - loggamma(x + Dl - u - 1j*eta))
    out = 0.0
    for (u, v), be in L.items():
        if u + v >= 2:
            out = out + be*np.exp(gammaln(Dl - u - v) - gammaln(u + v - 1))*np.imag(np.conj(G(v))*G(u))
    return tau*out

def dual_kernel(L, kap, d, tri, lmax=400, T=400.0, nt=80001):
    s = d - kap
    tau = np.linspace(-T, T, nt) + 1e-9
    h = tau[1] - tau[0]
    res = np.zeros(len(tri))
    P, Q, R = np.array(tri).T
    t = .5*np.log(P/Q); c = (P + Q - R)/(2*np.sqrt(P*Q))
    lam = d/2 - 1
    pm, pc = np.zeros_like(c), np.ones_like(c)      # P_l(1)=1
    for l in range(lmax):
        w = np.exp(2*np.real(loggamma((l + s + 1j*tau)/2) - loggamma((l + kap + 1j*tau)/2)))
        b = bhat(L, d, l, tau)*w
        bt = np.array([np.sum(b*np.cos(tau*tt))*h for tt in t])
        dim = (2*l + d - 2)/(d - 2)*np.exp(gammaln(l + d - 2) - gammaln(l + 1) - gammaln(d - 2)) if l else 1.0
        damp = np.exp(-(l/(lmax/5.0))**4)           # smooth summation
        res += dim*damp*pc*bt
        pm, pc = pc, ((2*l + d - 2)*c*pc - l*pm)/(l + d - 2)
    return res*(P*Q)**(-s/2)

def p_s(s, P, Q, R):
    H = (s + 1)/2
    return .5*((P + Q - R)*(P*Q)**-H + (P + R - Q)*(P*R)**-H + (Q + R - P)*(Q*R)**-H)

kap, d = 5, 7                                    # order 5, H = 3; dual order s = 2
L0 = {(3, 0): 1.0, (1, 0): -1.0}
N = {(2, 1): 1.0, (2, 0): -1.0, (1, 0): 1.0}     # null form V[(P-Q)(P-R)(Q-R)R(PQR)^{-3}]
B5 = {(3, 0): 1.0, (1, 0): -1.0 + 1.5, (2, 1): 1.5, (2, 0): -1.5}
sides = [(1, 1, 1), (1, 1.3, 1.7), (1, .8, .6), (1, 2, 2.4), (1.5, .7, 1.1)]
for name, L in (("null form", N), ("VL_0", L0), ("positive form of order 5", B5)):
    tri = []
    for a, b, c in sides:
        P, Q, R = a*a, b*b, c*c
        tri += [(P, Q, R), (P, R, Q), (Q, R, P)]
    D = dual_kernel(L, kap, d, tri).reshape(-1, 3)
    for (a, b, c), v in zip(sides, D):
        ps = p_s(d - kap, a*a, b*b, c*c)
        print(f"{name:26s} sides {a,b,c}: values {v[0]: .5e} {v[1]: .5e} {v[2]: .5e}  sum {v.sum(): .3e}  sum/p_s {v.sum()/ps: .6f}")
