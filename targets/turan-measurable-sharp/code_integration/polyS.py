# Curated by Paata Ivanisvili
# condition (S) for algebraic polynomials: delta^{-(2N+1)} kappa_0(delta) nondecreasing, kappa_0(delta)=delta/sum_{k<=N}(2k+1)P_k(2/delta-1)^2 (exact polynomials in 1/delta)
from sympy import symbols, legendre, expand, diff, Poly, Rational, together, fraction
d,s=symbols('d s',positive=True)
for N in range(1,9):
    f=expand(d**(2*N)*sum((2*k+1)*legendre(k,2/d-1)**2 for k in range(N+1)))      # must be nonincreasing on (0,1]
    g=Poly(expand(-diff(f,d).subs(d,1-s)),s)                                      # derivative in terms of s=1-d>=0
    print(N,'coefficients of -f\'(1-s) in s all >=0:',all(c>=0 for c in g.all_coeffs()),'value at d=1:',g.eval(0), 'min on grid', min(g.eval(Rational(j,40)) for j in range(41)))
