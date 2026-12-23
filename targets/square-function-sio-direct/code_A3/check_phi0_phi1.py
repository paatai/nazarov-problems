# Curated by Paata Ivanisvili
# constructor_A3.md, Step 3 of Section 4: Phi_0 and Phi_1 of the one-scale Taylor forms T_k[a,b;1,1] vanish
# for unrelated radial profiles a, b and every odd degree n.
# Every coefficient of sigma^k in G(sigma;X,Y,Z) is a polynomial in c = cos(theta_x); the c-integrals are Beta functions.
import numpy as np
from math import comb, factorial
from scipy.special import beta, digamma

ORD, DEG = 6, 14            # powers of sigma: 0..5, powers of c: 0..13

def mul(A, B):
    C = np.zeros((ORD, DEG))
    for i in range(ORD):
        for j in range(ORD - i):
            C[i + j] += np.convolve(A[i], B[j])[:DEG]
    return C

def const(v):
    A = np.zeros((ORD, DEG)); A[0, 0] = v; return A

def power_1p(eps, alpha):   # (1+eps)^alpha, eps = O(sigma)
    out, term, co = const(1.0), const(1.0), 1.0
    for j in range(1, ORD):
        term = mul(term, eps); co *= (alpha - j + 1) / j
        out = out + co * term
    return out

def gegen(n, d):            # P_n for R^d, P_n(1)=1, coefficients in increasing powers
    P0, P1 = np.array([1.0]), np.array([0.0, 1.0])
    if n == 0: return P0
    for m in range(1, n):
        # (m+d-2) P_{m+1} = (2m+d-2) c P_m - m P_{m-1}
        Q = np.zeros(m + 2); Q[1:] = (2*m + d - 2) * P1; Q[:m] -= m * P0
        P0, P1 = P1, Q / (m + d - 2)
    return P1

def T(p, q, a, b, n, d):    # array [k][power of c]: coefficient d^k/dsigma^k G(0) (without c_d D_n)
    Z, Y = np.zeros((ORD, DEG)), const(q*q)
    Z[0, 1] = -p*q
    sig = np.zeros((ORD, DEG)); sig[1, 0] = 1.0
    eps = (2*mul(sig, Z) + mul(sig, mul(sig, Y))) / p**2
    w = p * power_1p(eps, 0.5); winv = power_1p(eps, -0.5) / p
    dw = w - const(p)
    aw, term = const(a(p)), const(1.0)
    for j in range(1, ORD):
        term = mul(term, dw); aw = aw + a.deriv(j)(p) / factorial(j) * term
    arg = mul(Z + mul(sig, Y), winv) / q
    Pn, pw = np.zeros((ORD, DEG)), const(1.0)
    for co in gegen(n, d):
        Pn = Pn + co * pw; pw = mul(pw, arg)
    R = b(q) * mul(aw, Pn)
    return np.array([factorial(k) * R[k] for k in range(ORD)])

def bump(rng):
    P = np.poly1d([1.0, -0.5])**7 * np.poly1d([-1.0, 2.0])**7
    P = P * np.poly1d(rng.normal(size=4))
    x = np.linspace(.5, 2, 200)
    return P / np.abs(P(x)).max()

x, wt = np.polynomial.legendre.leggauss(30)
x = 1.25 + 0.75*x; wt = 0.75*wt
rng = np.random.default_rng(1)
for d, s in [(3, 1.4), (4, 2.5), (5, 3.0), (8, 5.7), (20, 13.2)]:
    ev = np.arange(DEG) % 2 == 0
    J = np.arange(DEG) / 2
    W = np.where(ev, beta(J + .5, (s - 1)/2), 0.0)
    dW = np.where(ev, .5*W*(digamma((s - 1)/2) - digamma(J + s/2)), 0.0)
    for n in (1, 3, 5):
        a, b = bump(rng), bump(rng)
        f0, f1, size = np.zeros(ORD), np.zeros(ORD), np.zeros(ORD)
        for p, wp in zip(x, wt):
            for q, wq in zip(x, wt):
                t = T(p, q, a, b, n, d); m = wp*wq*(p*q)**(s - 1)
                f0 += m * t @ W
                f1 += m * (t @ dW + np.log(p*q/2) * (t @ W))
                size += m * np.abs(t) @ np.abs(W)
        k = np.array([1, 3, 5])     # for even k the form is odd in cos(theta_x): nothing to check
        print(f"d={d} s={s} n={n}: k=1,3,5  |Phi_0|/size =", " ".join(f"{abs(v):.0e}" for v in f0[k]/size[k]),
              "  |Phi_1|/size =", " ".join(f"{abs(v):.0e}" for v in f1[k]/size[k]))
# control: for k=0 and even degree n the functional Phi_0 does not vanish
d, s = 4, 2.5
ev = np.arange(DEG) % 2 == 0; J = np.arange(DEG)/2
W = np.where(ev, beta(J + .5, (s - 1)/2), 0.0)
a, b = bump(rng), bump(rng)
val = sum(wp*wq*(p*q)**(s-1)*(T(p, q, a, b, 2, d) @ W) for p, wp in zip(x, wt) for q, wq in zip(x, wt))
siz = sum(wp*wq*(p*q)**(s-1)*(np.abs(T(p, q, a, b, 2, d)) @ np.abs(W)) for p, wp in zip(x, wt) for q, wq in zip(x, wt))
print(f"control: d={d} s={s} n=2, k=0: |Phi_0|/size = {abs(val[0]/siz[0]):.0e}")
