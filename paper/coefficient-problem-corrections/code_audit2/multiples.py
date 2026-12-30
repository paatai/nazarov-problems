# Curated by Paata Ivanisvili
# The opponent of Section 3.4 against a solver who may use a multiple s*u, 0<s<1 (allowed for bodies V by convexity,
# not allowed in the game). One level k = 0 is enough. The mass is divisible, as in one_move.py.
import numpy as np
eta=0.5; lam=eta**2/30; c4=eta**4/9000; S=1.0; kap=c4/S**2; t0=.5; t1=.5*(1+lam); rho1=lam/20; rho0=kap*rho1**2
f=lambda y,t: np.maximum(0,1-(y/t)**2)
# state: mass 2 rho0 at 0, and enough mass just below t_1 to have n_1 >= rho_1
y=t1*(1-lam/20); M1=1.01*rho1/f(y,t1); s=lam/10
beta0=1.01*t0/s; b=np.sqrt(2*rho0)*beta0
print('k=0 is low:',b*b>lam/4*rho1*t0**2,' cost b = %.3g <= S'%b,' beta at 0 admissible for H_0:',beta0**2<=4*b*b/rho1)
# H_0: mass 5 rho_0 from {|x|<t_1, beta^2 <= 4b^2/rho_1}, that is from the atom y (beta=0), |u| = y there; |u| = beta elsewhere
for sc in (1.0,s):
    N=2*rho0*.5*(f(sc*beta0,t0)*2)+5*rho0*.5*(f(y+sc*y,t0)+f(y-sc*y,t0))+(M1-5*rho0)*f(y,t0)
    print('multiple s = %.4g: mean of n_0 after the move / rho_0 = %.4f'%(sc,N/rho0))
print('price/(eta b)^2 = %.3f'%(5*rho0*y*y/(eta*b)**2))
