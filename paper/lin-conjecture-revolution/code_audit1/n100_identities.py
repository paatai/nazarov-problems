# Curated by Paata Ivanisvili
# Symbolic check of the identities used in paper/lin-conjecture-revolution/main.tex (Sections 2.4, 3, 6, 7)
import sympy as sp
r,z,r0,z0,R0,c=sp.symbols('rho z rho0 z0 r0 c',positive=True)
k,d,l,d1,d2,lam=sp.symbols('k d l d1 d2 lambda',positive=True)
mu=k*(k+d-3)
# Section 3: L_k beta
P2=(r-r0)**2+(z-z0)**2
beta=sp.exp(c*k*(P2-16*R0**2))
L=lambda f:sp.diff(f,r,2)+sp.diff(f,z,2)+(d-2)/r*sp.diff(f,r)-mu/r**2*f
expr=sp.simplify(L(beta)/beta-(4*c*k+4*c**2*k**2*P2+2*c*k*(d-2)*(r-r0)/r-mu/r**2))
print("L_k beta identity:",expr)
# Section 6: v = rho^{-k} h
v=sp.Function('v')(r,z)
h=r**k*v
print("eq (6.1):",sp.simplify(sp.expand(L(h)/r**k)-(sp.diff(v,r,2)+sp.diff(v,z,2)+(2*k+d-2)/r*sp.diff(v,r))))
# w = v_rho - i v_z = rho^{-k}(a - k/rho h)
hh=sp.Function('h')(r,z)
vv=r**(-k)*hh
w=sp.diff(vv,r)-sp.I*sp.diff(vv,z)
print("w identity:",sp.simplify(w-r**(-k)*((sp.diff(hh,r)-sp.I*sp.diff(hh,z))-k/r*hh)))
dbar=lambda f:(sp.diff(f,r)+sp.I*sp.diff(f,z))/2
print("dbar w:",sp.simplify(dbar(sp.diff(v,r)-sp.I*sp.diff(v,z))-(sp.diff(v,r,2)+sp.diff(v,z,2))/2))
# Section 7.1 : f = r^k rho^l v (r->r, rho->z here)
mu1=k*(k+d1-2); mu2=l*(l+d2-2)
f=r**k*z**l*v
L2=sp.diff(f,r,2)+sp.diff(f,z,2)+(d1-1)/r*sp.diff(f,r)+(d2-1)/z*sp.diff(f,z)-(mu1/r**2+mu2/z**2)*f
print("7.1:",sp.simplify(sp.expand(L2/(r**k*z**l))-(sp.diff(v,r,2)+sp.diff(v,z,2)+(2*k+d1-1)/r*sp.diff(v,r)+(2*l+d2-1)/z*sp.diff(v,z))))
# Section 7.2 : f = e^{lam x1} v
f=sp.exp(lam*r)*v
print("7.2:",sp.simplify(sp.expand((sp.diff(f,r,2)+sp.diff(f,z,2)-lam**2*f)/sp.exp(lam*r))-(sp.diff(v,r,2)+sp.diff(v,z,2)+2*lam*sp.diff(v,r))))
b2=sp.exp(c*lam*(P2-16*R0**2))
print("7.2 barrier:",sp.simplify((sp.diff(b2,r,2)+sp.diff(b2,z,2))/b2-(4*c*lam+4*c**2*lam**2*P2)))
