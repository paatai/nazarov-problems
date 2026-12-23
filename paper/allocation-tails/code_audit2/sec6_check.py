# Lemma 2.1 (coefficients at the bounds), scalar inequalities of Section 6.3, Lemma 6.2 constant. Evidence only.
import numpy as np, math
rng=np.random.default_rng(1)
w=0
for rho in (1.0,1.5,2.0,3.0,4.0):
    for eps in (math.exp(-rho**2),0.5*(1+math.exp(-rho**2)),0.999):
        if rho**2<math.log(1/eps)-1e-12: continue
        K=math.ceil(8*math.e*rho**2); r=np.linspace(0,rho,400); tot=np.zeros_like(r); lt=np.zeros_like(r)
        for k in range(0,K+400):
            a=eps/(2*math.sqrt(K+1)) if k<=K else None
            lg=(k*np.log(np.maximum(r,1e-300)) if k else 0)-0.5*math.lgamma(k+1)-r**2/2
            tot+= (a*np.exp(lg) if k<=K else np.exp(lg+0.5*k*math.log(2)))
        w=max(w,np.max(tot)/eps)
print("Lemma 2.1: max of sup[f]/eps with all coefficients at the bound:",round(w,4))
bad=0; mn=9; 
for _ in range(200000):
    R=math.exp(rng.uniform(math.log(2),math.log(1e5))); Tm=R*R/math.log(R); T=math.exp(rng.uniform(0,math.log(Tm)))
    s=8*R/T; kap=min(1,s)/(70*(1+s)); rho=2+math.sqrt(4+2*math.log(1/kap)); x0=s+rho; x1=x0+2*R+2*s+4; b=x1-s+rho
    r0=1/(4*(1+s)); d=r0/2; t1=R/(0.9*s); t2=t1+1
    c=[abs(math.exp(2-(rho-2)**2/2)-kap)<1e-9*kap+1e-15, 6.1*kap<=0.1*min(1,s), kap<r0, abs(t1-T/7.2)<1e-9*T, 1.1*s*t2+d+math.sqrt(2*t2)<=2*R+2*s+2,
       x1-kap-(2*R+2*s+2)>=x0-1.5, max(x1,abs(b-x1))<=x1, 2*kap/(2-kap)<=1.1*kap, 2.2*kap/(1-1.1*kap)<=3*kap, math.pi/4*(1-math.exp(-2))*math.exp(-T/3.6)>=math.exp(-T)]
    bad+= not all(c); mn=min(mn,(2*R+2*s+2-(1.1*s*t2+d+math.sqrt(2*t2)))/(2*R+2*s+2))
print("Section 6.3: violations in 200000 random (R,T):",bad," smallest relative reserve of the bound for |X|:",round(mn,4))
print("Lemma 6.2: log(3/2)/log 24 =",math.log(1.5)/math.log(24),">1/8;  D/36-0.99D/8 =",1/36-0.99/8,"<= -1/12 =",-1/12, "; 1/200+9/400=",1/200+9/400,"<=1/36=",1/36)
