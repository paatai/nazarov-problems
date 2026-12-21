# Curated by Paata Ivanisvili
# Exact (symbolic) check of the identities used in Lemma 2 of constructor_A.md (N013).
import sympy as sp
s, u, e, f, p, q = sp.symbols('s u e f p q', real=True)
red = lambda ex: sp.expand(sp.rem(sp.rem(sp.expand(ex), e**2-1, e), f**2-1, f))
a = lambda y: y**2+y
b = lambda y: y**2-y
c = lambda y: -y**4/2-y**3+y**2/2+2*y
k = lambda p, q: c(q)-c(p)+b(p)*(a(q)-a(p))
print("(3.1):", sp.expand(k(p, q)-((p-q)**2/2-(p**2-q**2)**2/2+(p+q)*(p**2-q**2)-2*(p-q))) == 0)
P0, P1, P2, P3 = (s**2+u**2)/2-(s**2-u**2)**2/2, s*(s**2-u**2-2), u*(s**2-u**2+2), -s*u
print("(3.2):", red(k(e*s, f*u)-(P0+e*P1+f*P2+e*f*P3)) == 0)
# Lambda_g for monomials: Lambda_1=-s/2, Lambda_{u g}=int g rho + s Lambda_g ; moments of the semicircle law
rho = sp.sqrt(4-u**2)/(2*sp.pi)
mom = [sp.simplify(sp.integrate(u**n*rho, (u, -2, 2))) for n in range(4)]
L = [-s/2]
for n in range(4): L.append(sp.expand(mom[n]+s*L[n]))
print("moments:", mom, " Lambda_{u^2} =", L[2], " Lambda_{u^4} =", L[4])
A, B, C = red(a(e*s)), red(b(e*s)), red(c(e*s))
Lg1 = -L[4]/2+L[2]/2
print("a,b,c at y=es:", A, "|", B, "|", C)
print("L_1 =", red(Lg1-C*L[0]+B*(L[2]-A*L[0])), "  L_2 =", red(Lg1-C*L[0]-A*L[2]+L[4]-L[2]))
print("e_0 = 2 pi int s^2 rho^2 =", sp.simplify(2*sp.pi*sp.integrate(s**2*(4-s**2)/(4*sp.pi**2), (s, -2, 2))))
