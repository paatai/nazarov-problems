# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): necessary condition at a zero of F of order N>=3: mu(0)=0 (V is conformal there).
# Leading terms: F_N=Re(c z^N), DV(0)z=a z+b zbar; w_N=p F_N+Re((a z+b zbar) c N z^(N-1)) must be harmonic (Delta w=eF=O(|z|^N)).
import sympy as sp
x,y=sp.symbols('x y',real=True); a1,a2,b1,b2,c1,c2,p=sp.symbols('a1 a2 b1 b2 c1 c2 p',real=True)
z=x+sp.I*y; zb=x-sp.I*y; a=a1+sp.I*a2; b=b1+sp.I*b2; c=c1+sp.I*c2
for N in (2,3,4,5):
    w=p*sp.re(sp.expand(c*z**N))+sp.re(sp.expand((a*z+b*zb)*c*N*z**(N-1)))
    L=sp.Poly(sp.expand(sp.diff(w,x,2)+sp.diff(w,y,2)),x,y)
    sol=sp.solve(L.coeffs(),[b1,b2],dict=True) if L.coeffs()!=[0] else 'none'
    print('N=%d: Laplacian coefficients'%N,[sp.factor(q) for q in L.coeffs()],' => b =',sol)
