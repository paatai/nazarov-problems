# Curated by Paata Ivanisvili
"""Perturbations of the ball, h = 1 + eps Y_k (Y_k zonal harmonic of even degree k), in exact arithmetic (evidence for consistency only).
R_k: multiplier of the normalized spherical Radon transform; T_k = (n-1)-k(k+n-2): multiplier of h -> f_K; C_k: multiplier of the cosine
transform relative to k = 0.  First order residuals:
   P8:  T_k - (n^2-1) R_k ;    P5:  1+(n-1) R_k ;    PI^2:  (T_k C_k)^2 - 1.
Expected: 0 exactly for k = 2 (directions tangent to the ellipsoids) and non-zero for every even k >= 4 when n >= 3.  For n = 2: P5 and PI^2 have
further zeros (Radon curves; Pi^2 K = 4K in the plane), P8 has none.
"""
from fractions import Fraction as Fr


def R(n, k):
    r = Fr(1)
    for j in range(1, k // 2 + 1):
        r *= -Fr(2 * j - 1, n - 3 + 2 * j)
    return r


def C(n, k):
    """int |<u,v>| Y_k(v) dv / int |<u,v>| dv ; recursion C_{k+2} = -C_k (k-1)/(n+k+1), C_2 = 1/(n+1)"""
    if k == 0:
        return Fr(1)
    c = Fr(1, n + 1)
    for j in range(2, k, 2):
        c *= -Fr(j - 1, n + j + 1)
    return c


for n in range(2, 13):
    z8, z5, zp, s8, s5, sp = [], [], [], 0, 0, 0
    for k in range(2, 201, 2):
        T = (n - 1) - k * (k + n - 2)
        a, b, c = T - (n * n - 1) * R(n, k), 1 + (n - 1) * R(n, k), (T * C(n, k)) ** 2 - 1
        if a == 0: z8.append(k)
        if b == 0: z5.append(k)
        if c == 0: zp.append(k)
        if k >= 4:
            s8 = max(s8, abs((n * n - 1) * R(n, k) / T)); s5 = max(s5, abs((n - 1) * R(n, k))); sp = max(sp, abs(T * C(n, k)))
    print("n=%2d: zeros for k<=200: P8 %s, P5 %s, PI^2 %s; largest multiplier of one loop for k>=4: P8 %s, P5 %s, PI %s" % (
        n, z8, z5[:6], zp[:6], s8, s5, sp))
