# Curated by Paata Ivanisvili
# N104 paper H, audit 2. The sharp inequality (S) is false for |x|^d dx on narrow cones, for caps.
# n=2, d=2 (alpha=4), Gamma_eps: |x_2| < x_1 tan(eps). Body L = {(u, 1+rho*u*y): a<=u<=T, |y|<=1}, a convex quadrilateral.
# mu(L,{u<=s}) = 2 rho [ (1+rho^2/3)(s^4-a^4)/4 + (s^2-a^2)/2 ]  (exact, density x_1^2+x_2^2). Cap {u<=z}, z=delta*eta+(1-delta)*T, core {u<=eta}.
from fractions import Fraction as F
from mpmath import mp, iv, mpf, tan
mp.dps = 60; iv.dps = 60
def W(s, a, rho): return 2*rho*((1+rho*rho/3)*(s**4-a**4)/4 + (s*s-a*a)/2)
def polygon_measure(a, s, rho):     # independent exact integration of x^2+y^2 over the quadrilateral (triangle formula)
    P = [(a, 1-rho*a), (s, 1-rho*s), (s, 1+rho*s), (a, 1+rho*a)]
    def tri(A, B, C):
        ar = abs((B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1]))/2
        q = lambda i: (A[i]**2+B[i]**2+C[i]**2+A[i]*B[i]+B[i]*C[i]+C[i]*A[i])/6
        return ar*(q(0)+q(1))
    return tri(P[0], P[1], P[2]) + tri(P[0], P[2], P[3])
I = lambda x: iv.mpf(x.numerator)/iv.mpf(x.denominator)
print(" eps     delta   a      eta     T        (rhs-lhs)/rhs in (S), rigorous interval;  cone condition;  violation")
for eps in (F(3,10), F(1,10), F(1,50)):
    for dl in (F(1,10), F(1,2), F(9,10)):
        a = F(int(2/eps)); eta = 4*a*a; T = 40*a*a; rho = eps/100; z = dl*eta+(1-dl)*T
        for s in (z, eta, T): assert W(s, a, rho) == polygon_measure(a, s, rho)
        inside = 1/float(a) + float(rho) < float(tan(mpf(eps.numerator)/eps.denominator)) and 1-rho*a > 0
        r = lambda s: iv.sqrt(iv.sqrt(I(W(s, a, rho))))
        rhs = I(dl)*r(eta)+(1-I(dl))*r(T); d = (rhs-r(z))/rhs
        print(f"{float(eps):5.2f}  {float(dl):5.2f}  {int(a):4d}  {int(eta):7d} {int(T):8d}   [{mp.nstr(mpf(d.a),8)}, {mp.nstr(mpf(d.b),8)}]   {inside}   {d.a > 0}")
