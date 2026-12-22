# Curated by Paata Ivanisvili
# The linear relation l_m(P_K-A_K) = 0 for the Taylor coefficients at q, exactly and for every invariant convex body (m = 4 and m = 8), from the section formula (1.1) only:
#   P side:  f_(0) - sum L_k f_(k) = c * xi  on the chamber, so  P_(0) - sum L_k P_(k) = (c/2) C_W int (xi z)^m d eta   (N_xi ds = d eta, dH = C_W pi^m ds)
#   A side:  the integrand of A_(0) - sum L_k A_(k) equals (c/2) C_W (z+3 eta^2)^(m/2) z^m as a polynomial in z, eta.
import sympy as sp, pickle, os, tempfile
from sympy import Rational as Q
z,h,tau,v=sp.symbols('z h tau v'); D=pickle.load(open(os.path.join(tempfile.gettempdir(),'a5_exact.pkl'),'rb')); loc={'z':z,'h':h,'tau':tau,'v':v}
A=[sp.sympify(p,locals=loc) for p in D['Apol']]; L=[sp.sympify(p) for p in D['L']]; phi=[sp.sympify(p,locals=loc) for p in D['phi']]
c=sp.expand(phi[0]-sum(L[k]*phi[k] for k in range(1,5))); lhs=sp.expand(A[0]-sum(L[k]*A[k] for k in range(1,5))); rhs=sp.expand(c/2*Q(2048,5)*(z+3*h**2)**4*z**8)
print('m = 8: c =',c,'| A side - (c/2)(C_W/U)(z+3 eta^2)^4 z^8 =',sp.expand(lhs-rhs)); assert sp.expand(lhs-rhs)==0
# m = 4: coefficients from the fourth report's programs (code_audit_A/a4_relation_polygons.out)
R=sp.sqrt(2); FR=[Q(139,640),-Q(7,1280),Q(187,15360)]; F2=[Q(11,320),Q(57,640),-Q(279,2560)]; F4=[-Q(1,640),-Q(161,3840),-Q(2011,5120)]      # times sqrt2: coefficients of R, l^2/R, l^4/R^3 at eps^0, eps^2, eps^4
L4=[None,Q(28,81),-Q(8,243)]     # l_4(w) = w0 - (28/81) w2 + (8/243) w4
f=[sp.expand(R*(FR[k]/R+F2[k]*Q(3,2)*v**2*R+F4[k]*Q(9,4)*v**4*2*R)) for k in range(3)]     # R = xi/sqrt2, l^2 = 3 eta^2/2, v = eta/xi: f/xi
c4=sp.expand(f[0]-L4[1]*f[1]-L4[2]*f[2])
g6=[Q(1,12288),Q(1,73728),-Q(13,884736)]; g5=[Q(1,3840),-Q(1,1536),-Q(79,92160)]           # A_K: coefficients of int z^6, int z^5 eta^2 (eps^0,2,4), unit C1 = 960 U, C_W = 2U/3 (code_audit_A/a4_relation_polygons.py)
a4=[960*(g6[k]*z**6+g5[k]*z**5*h**2) for k in range(3)]; a4[2]+=960*2*Q(1,24)*Q(1,64)*(2*h)**4*z**4
lhs=sp.expand(a4[0]-L4[1]*a4[1]-L4[2]*a4[2]); rhs=sp.expand(c4/2*Q(2,3)*(z+3*h**2)**2*z**4); print('m = 4: c =',c4,'| difference =',sp.expand(lhs-rhs)); assert sp.expand(lhs-rhs)==0
