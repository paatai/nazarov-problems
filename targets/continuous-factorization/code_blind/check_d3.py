"""Evidence-only checks (d = 3, phi = indicator of B(0,1/2), so rho = 1, R supported in B(0,1)).

1. e_1 - e_1^v  vs  |v| ||R||_1 / (8 pi)   (remark after M2).
2. First-order (k = 1) bridge term: int_0^T E R(X^br_r) dr <= 2^{3/2} * 2 e_1 (Lemma 8(1) at k = 1),
   and its middle part int_l^{T-l} E R(X^br_r) dr against the Lemma 8(2) bound 2^{3/2} * 2 * b_1(l),
   b_1(l) <= c_1 l^{-1/2} (Lemma 7 with m = 1).
"""
import numpy as np
from scipy.integrate import quad

a = 0.5
R = lambda r: np.pi * (4 * a + r) * (2 * a - r) ** 2 / 12.0 if r <= 2 * a else 0.0
R1 = 4 * np.pi * quad(lambda r: R(r) * r * r, 0, 1)[0]          # ||R||_1
print("||R||_1 =", R1, " (vol B(0,1/2))^2 =", (np.pi / 6) ** 2)

e1 = quad(lambda r: R(r) * r, 0, 1)[0]                          # int G R, G = 1/(4 pi |z|)
print("e_1 =", e1)

print("\n1. slope term in d=3")
for v in [0.3, 0.1, 0.03, 0.01, 0.003]:
    f = lambda r: R(r) * r * (1 - (-np.expm1(-v * r)) / (v * r))
    diff = quad(f, 0, 1)[0]
    print(f"  |v|={v:7.3f}  e1-e1^v={diff:.6e}   |v| R1/(8pi)={v * R1 / (8 * np.pi):.6e}   ratio={diff / (v * R1 / (8 * np.pi)):.4f}")


def heat_avg(s):
    """int q_s(x) R(x) dx for covariance-2I heat kernel q_s, radial integral."""
    return quad(lambda r: R(r) * 4 * np.pi * r * r * (4 * np.pi * s) ** -1.5 * np.exp(-r * r / (4 * s)), 0, 1)[0]


c1 = 2 * R1 / ((3 - 2) * (4 * np.pi) ** 1.5)
print("\n2. bridge, k=1 term")
for T in [10.0, 100.0, 1000.0]:
    s = lambda r: r * (T - r) / T
    full = quad(lambda r: heat_avg(s(r)), 0, T, limit=400)[0]
    print(f"  T={T:7.0f}  int_0^T E R(X^br) = {full:.5f}   2 e_1 = {2 * e1:.5f}   Lemma-8 bound 2^1.5*2e_1 = {2 ** 1.5 * 2 * e1:.5f}")
    for l in [1.0, 3.0, 10.0]:
        if l < T / 4:
            mid = quad(lambda r: heat_avg(s(r)), l, T - l, limit=400)[0]
            b1 = quad(lambda r: heat_avg(r), l, np.inf, limit=400)[0]
            print(f"     l={l:5.1f}  middle={mid:.5f}  bound 2^1.5*2*b_1(l)={2 ** 1.5 * 2 * b1:.5f}"
                  f"  b_1(l)={b1:.5f} <= c_1 l^-1/2={c1 * l ** -0.5:.5f}   middle*l^1/2={mid * l ** 0.5:.4f}")
