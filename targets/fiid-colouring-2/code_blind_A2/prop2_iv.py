# Curated by Paata Ivanisvili
"""Second, independent rigorous check of the inequality of Proposition 2 (F >= E1/2) with the interval arithmetic of mpmath (iv, 60 bits), other formulas:
  H(nu) = log Z - log(s) S/Z,  S = sum_xx' (D+D') s^(D+D');   H(mu) = log Z - sum_a (n_a s^a G_a/Z) log(s^a G_a);   counts from closed formulas for the types.
On (0,s0]:  |F(s) - E1| is bounded by explicit monotone terms (report, Section 3)."""
import time
from mpmath import iv, mp
iv.prec = 60
def types(k, m):
    if m == 2: return [(0, k, [k - 1, (k - 1) * (k - 2)]), (1, k * (k - 1), [k - 2, k * k - 3 * k + 3])]
    A = [k - 1, 3 * (k - 1) * (k - 2), (k - 1) * (k - 2) * (k - 3)]                       # from aaa
    # from aab: x' = ccc: c not in {a,b}; exactly two equal: c c e, c e c, e c c ; all distinct = (k-1)^3 - rest
    B0 = k - 2
    B2 = ((k - 1) * (k - 1) - (k - 2)) + 2 * ((k - 2) * (k - 2))                          # positions (1,2) equal: value c != a, third != b, != c ; positions (1,3) or (2,3) equal: value c != a,b, other != a, != c
    B = [B0, B2, (k - 1) ** 3 - B0 - B2]
    C0 = k - 3; C2 = 3 * ((k - 2) * (k - 1) - (k - 3)); C = [C0, C2, (k - 1) ** 3 - C0 - C2]    # from abc: two equal positions i,j: value c not in {x_i,x_j}, third != x_l, != c
    return [(0, k, A), (2, 3 * k * (k - 1), B), (3, k * (k - 1) * (k - 2), C)]
def F(d, k, m, T, s):
    L = [t[0] for t in T]; G = [sum((t[2][j] * s ** L[j] for j in range(len(T))), iv.mpf(0)) for t in T]
    w = [t[1] * s ** t[0] * g for t, g in zip(T, G)]; Z = sum(w, iv.mpf(0)); ls = iv.log(s)
    S = sum((t[1] * t[2][j] * (t[0] + L[j]) * s ** (t[0] + L[j]) for t in T for j in range(len(T))), iv.mpf(0))
    Hn = iv.log(Z) - ls * S / Z; Hm = iv.log(Z) - sum((wi / Z * (t[0] * ls + iv.log(g)) for wi, t, g in zip(w, T, G)), iv.mpf(0))
    return iv.mpf(d) / 2 * Hn - (d - 1) * Hm
def near0(d, k, m, T, s0):
    """upper bound of |F(s)-E1| for 0 < s <= s0 <= 1/e: with Z = N0 (1+z), N0 = k(k-1), mass of the pairs (x,x') not both constant = z/(1+z) <= z"""
    N0 = k * (k - 1); s = iv.mpf(s0); L = [t[0] for t in T]
    z = sum((iv.mpf(t[1] * t[2][j]) / N0 * s ** (t[0] + L[j]) for t in T for j in range(len(T)) if t[0] + L[j] > 0), iv.mpf(0))
    zl = sum((iv.mpf(t[1] * t[2][j]) / N0 * (t[0] + L[j]) * s ** (t[0] + L[j]) * (-iv.log(s)) for t in T for j in range(len(T)) if t[0] + L[j] > 0), iv.mpf(0))
    eH = lambda q, r: q * iv.log(iv.mpf(r)) + (-q * iv.log(q) + q)     # |H - H_0| <= h(q) + q log(number of other states), h(q) <= -q log q + q
    st = sum(t[1] for t in T); pairs = k ** m * (k - 1) ** m
    return iv.mpf(d) / 2 * eH(z, pairs) + (d - 1) * eH(z, st), z
good = True
for d, k in ((5, 3), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5)):
    for m in (2, 3):
        t0 = time.time(); T = types(k, m); assert sum(t[1] for t in T) == k ** m and all(sum(t[2]) == (k - 1) ** m and min(t[2]) >= 0 for t in T)
        E1 = iv.log(k) + iv.mpf(d) / 2 * iv.log(1 - iv.mpf(1) / k); s0 = mp.mpf(2) ** -20
        dev, z = near0(d, k, m, T, s0); ok = dev.b < E1.a / 2 and z.b < mp.mpf(1) / 3
        a = s0; N = 0; h = mp.mpf(2) ** -21
        while a < 1 and ok:
            b = min(mp.mpf(1), a + h); f = F(d, k, m, T, iv.mpf([a, b])) - E1 / 2; N += 1
            if f.a > 0: a = b; h = min(h * 2, mp.mpf(1) / 64)
            else:
                h /= 2
                if h < mp.mpf(2) ** -50: ok = False
        good &= ok; print('(d,k) = (%d,%d), m = %d: |F - E1| <= %.6f < E1/2 = %.4f on (0,2^-20];  F > E1/2 on [2^-20,1]: %s (%d intervals tried)  %.1fs' % (d, k, m, float(dev.b), float(E1.a) / 2, ok, N, time.time() - t0), flush=True)
print('all rigorous checks passed:', good)
