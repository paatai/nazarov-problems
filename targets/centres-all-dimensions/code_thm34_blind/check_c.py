# Curated by Paata Ivanisvili
# Rigorous check (interval arithmetic, mpmath.iv) of the ten inequalities (6.4) for Theorem 3(c), N121.
# F_m(a) and F'_m(a) are the functions in the definitions of E_m and E'_m; their derivatives are <= 1 in absolute value for 2 <= m <= 7.
from mpmath import iv
iv.dps = 25
G = 2000                      # grid a_j = a_max*j/G
def I(k, x):                  # int_0^x sin^k, closed form by recursion
    if k == 0: return x
    if k == 1: return 1 - iv.cos(x)
    return (-iv.cos(x)*iv.sin(x)**(k-1) + (k-1)*I(k-2, x))/k
def F(m, a):
    c = 1/I(m-2, iv.pi); t = (iv.pi + a)/2
    return 1 + c*(iv.sin(a)**(m-1)/(m-1) + iv.cos(a)*(I(m-2, t) - I(m-2, a)) - (I(m-2, iv.pi) - I(m-2, t)))
def Fp(m, a):
    c = 1/I(m-2, iv.pi)
    return c*(iv.sin(a)**(m-1)/(m-1) + iv.cos(a)*(I(m-2, a + iv.pi/2) - I(m-2, a)))
def bounds(f, m, amax):       # [lower, upper] for the maximum of f(m, .) on [0, amax]
    lo = 0; up = 0
    for j in range(G + 1):
        v = f(m, amax*j/G)
        lo = max(lo, v.a); up = max(up, v.b)
    return iv.mpf(lo), iv.mpf(up) + amax/(2*G)
E = {m: bounds(F, m, iv.pi/2) for m in range(2, 8)}
P = {m: bounds(Fp, m, iv.pi/6) for m in range(2, 8)}
for m in range(2, 8):
    print("m=%d  E in [%.6f, %.6f]   E' in [%.6f, %.6f]" % (m, float(E[m][0].a), float(E[m][1].b), float(P[m][0].a), float(P[m][1].b)))
ok = True
for d in range(3, 8):
    N = 4*d if d % 2 else 4*(d + 1)
    A0 = 1 - iv.sqrt(N)/(2*iv.pi)
    kap = 2*A0/(A0**2 + iv.mpf(N)/4 + 1)
    for name, T in (("R", E), ("D", P)):
        lhs = T[d][1] - T[d-1][0]; rhs = kap*T[d-1][0]
        good = lhs.b < rhs.a; ok = ok and good
        print("d=%d %s N=%d: E_d-E_{d-1} <= %.6f < %.6f <= kappa_d E_{d-1}: %s" % (d, name, N, float(lhs.b), float(rhs.a), good))
print("ALL TEN INEQUALITIES HOLD:", ok)
