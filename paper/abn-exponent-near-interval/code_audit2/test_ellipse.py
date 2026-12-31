# Curated by Paata Ivanisvili
# Lemma 6.5 (i): on the half ellipse u_{K_0}+P_2 >= b_j + 2 X_j |y|, P_2 bounded below by the half-plane Poisson integral
# of 4 b_j on Z and 2 b_j on [p-8c/e_2,p+8c/e_2] (if |p|>1/2+r/2). Also a_j, and the factor in (P1).
import numpy as np
rng=np.random.default_rng(5)
worst=9; w1=0
for it in range(20000):
    epsp=rng.uniform(.01,1); r=min(.01,epsp/32)*10**rng.uniform(-3,0); e2=epsp*r/32
    eta=10**rng.uniform(-6,-3)*e2; c=eta*rng.uniform(1e-3,1); ell=1-eta*rng.uniform(0,1); c0=(1-ell)/2*rng.uniform(-1,1)
    b=c*rng.uniform(1e-3,1); rho=10**rng.uniform(1.1,3)
    p=r*10**rng.uniform(0,5); xi=.5+p; X=xi+e2/8*rng.uniform(0,1)
    g=2*(1+e2)*X; tau=np.arccosh(rho/ell); gs=1/np.tanh(tau); gam=max(g,gs)
    a=ell/2*gam/np.sqrt(gam**2-1); assert a<=rho/2*(1+1e-9)
    y0=b/(2*e2*X)
    cs=min(1,gam*y0/a)*np.concatenate([np.linspace(0,1.5,40)]); cs=np.minimum(cs,1)
    y=a/gam*cs; x=c0+a*np.sqrt(1-cs**2)
    P=c0+a
    def hm(lo,hi): return (np.arctan((hi-x)/np.maximum(y,1e-300))-np.arctan((lo-x)/np.maximum(y,1e-300)))/np.pi
    P2=4*b*hm(.5-3*r,.5+r)
    if P>.5+r/2: P2=P2+2*b*hm(P-8*c/e2,P+8*c/e2)
    worst=min(worst,np.min((gam*y+P2-b-2*X*y)/b))
    lam=xi/np.sqrt(xi**2-.25)
    w1=max(w1,((1/(2*max(.5,a-eta)))-2/rho)*lam/(1+epsp/8))
print("min of (u+P_2-b-2Xy)/b on the ellipses:",worst,"(must be >= 0)")
print("max of (1/(2a')-2/rho) lambda/(1+eps'/8):",w1,"(must be <= 1)")
