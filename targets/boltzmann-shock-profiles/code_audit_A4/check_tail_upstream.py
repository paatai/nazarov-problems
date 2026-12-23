# Curated by Paata Ivanisvili
# S2 (C) on a solvable linear model, evidence only: xi d_x f = nu(v)(G(x,v)-f), nu=1+|v|, G=M_- for x<0 and M_+ for x>0 (Mach 3, v=(xi,0,0)). For xi<0, x<0: f = M_- + e^{-nu|x|/|xi|}(M_+ - M_-).
# Printed: log(f/M_-^{1/2}) at |xi| = 5,10,20,40,80 sqrt(T_-): it tends to +oo, i.e. f is not in L^2(M_-^{-1}dv), although f -> M_- in L^1 exponentially fast.
import numpy as np, math
M=3.; u0=M*math.sqrt(5/3); a=u0+1/u0; u1=1.25*a-u0; T1=u1*(a-u1); r1=u0/u1; print(f'Mach {M}: T_+/T_- = {T1:.3f} (>2)')
xi=-np.array([5.,10,20,40,80])
for x in (-1.,-5.,-20.):
    lm=-1.5*math.log(2*math.pi)-(xi-u0)**2/2; lp=math.log(r1)-1.5*math.log(2*math.pi*T1)-(xi-u1)**2/(2*T1); lf=np.logaddexp(lm+np.log1p(-np.exp((1+abs(xi))*x/abs(xi))),lp+(1+abs(xi))*x/abs(xi)); print(f'x={x}: log f - (1/2) log M_- =',np.round(lf-lm/2,1))
