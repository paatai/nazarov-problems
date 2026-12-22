"""Symbolic checks: (5.3) as an identity in D=d-1; the cancellation in Lemma 5.1; S(x,z) in Lemma 5.1; the exact relation T'(y0)=nu(y0) for d=4."""
import sympy as sp
D, w = sp.symbols('D w', positive=True)
c = [sp.Integer(1)]
for i in range(4): c.append(c[-1]*(2*i+1)/(2*i+D))
rho = [sp.simplify(ci/(1-ci)) if k else None for k, ci in enumerate(c)]
dl = sp.Poly(sp.expand(w**2*(w-1)**2), w).all_coeffs()[::-1]
sig = sp.together(sum(j*dl[j]*rho[j] for j in range(1, 5)))
f = 6*D*(D-3)*(D+1)*(D+2)*(D+5)/((D-1)*(D+3)*(D+7)*(D**2+7*D+15)*(D**2+6*D+15))
print('(5.3), d>=5, identity in D:', sp.simplify(sig-f) == 0, '| numerator:', sp.expand(D*(D-3)*(D+1)*(D+2)*(D+5)))
d3 = sp.Poly(sp.expand(w*(w-1)**2*(w-sp.Rational(4, 5))), w).all_coeffs()[::-1]
print('sigma_3 =', sum(j*d3[j]*rho[j].subs(D, 2) for j in range(1, 5)))
print('rho_2, rho_3, rho_4 =', [sp.factor(r) for r in rho[2:]])
print('D=3 (d=4): sum j delta_j rho_j for w^k(w-1)^2, k=1,2:', [sp.simplify(sum(j*q*rho[j].subs(D, 3) for j, q in enumerate(sp.Poly(sp.expand(w**k*(w-1)**2), w).all_coeffs()[::-1]) if j)) for k in (1, 2)])
z, a, A, A1, t1, d = sp.symbols('z a A A1 tau1 d'); x = z**2; m = (d-2)/2
S = x*(1-z**2)*(a-z*A)+(1-x)*z*(t1-z*a-(1-z**2)*A); print('S(x,z) = z(1-x)(tau1-A):', sp.expand(S-z*(1-x)*(t1-A)) == 0)
br = (1-x)*(t1-A)+x*z*(a-z*A)+(1-x)*(z*a+(1-x)*A-t1); print('bracket for |dN|: z(a-zA):', sp.expand(br-z*(a-z*A)) == 0)
ell = (m-1)*(2*(a-z*A)+(1-z**2)*A1)+(a-z*A)+(1-z**2)*A1-(1-z**2)*(t1-A)/z-(d-3)*(a-z*A)
print('Lemma 5.1, sum of the logarithmic terms:', sp.simplify(ell-(1-z**2)*(m*A1+(A-t1)/z)) == 0)
y = sp.symbols('y'); H = sp.Function('H'); p = H(y)-y*sp.diff(H(y), y); q = p+(1-y**2)*sp.diff(H(y), y, 2); X = y*H(y)+(1-y**2)*sp.diff(H(y), y)
print("(1.1): X'=q:", sp.simplify(sp.diff(X, y)-q) == 0, " ((1-y^2)p^2)'=-2ypq:", sp.simplify(sp.diff((1-y**2)*p**2, y)+2*y*p*q) == 0, " r'=-yq/sqrt(1-y^2):", sp.simplify(sp.diff(sp.sqrt(1-y**2)*p, y)+y*q/sp.sqrt(1-y**2)) == 0)
G = sp.Function('G'); dp = G(y)-y*sp.diff(G(y), y); dX = y*G(y)+(1-y**2)*sp.diff(G(y), y); print('Lemma 1.5: (1-y^2)dp+y dX = G:', sp.simplify((1-y**2)*dp+y*dX-G(y)) == 0)
