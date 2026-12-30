# Curated by Paata Ivanisvili
# Merge of the audits: numerical minimum of F minus the cost (Proposition 7.12) from (7.55), all variables. Evidence only.
import numpy as np
rng=np.random.default_rng(2)
tG=lambda G:((8-16*G*G)/(2*G)-1)/3
def val(p):
    eta,r1,r2,xi,S,G,s1f,s2f,gLf,gRf=p; C=np.sqrt(1-S*S); chi=np.sqrt(1-eta**2); q1=1-eta**2-2*eta*r1*np.cos(xi)-r1**2; q2=1-eta**2+2*eta*r2*np.cos(xi)-r2**2
    if q1<0 or q2<0: return 9
    x1,x2=np.sqrt(q1),np.sqrt(q2); nu=(r2*x1+r1*x2)/(r1+r2) if r1+r2>0 else chi; ns=max(nu,x1); X=max(x1,x2); t=tG(G)
    if eta>t or C<eta/t: return 9
    d12=np.hypot(x1-x2,r1+r2); d13=np.hypot(x1+chi,r1); d23=np.hypot(x2+chi,r2)
    if d12>min(d13,d23)+1e-12 or d12+d13+d23>8*G: return 9
    if (S>=0 and chi*S+eta*C>t) or (S<0 and -S*ns+eta*C>t): return 9
    s1=chi+(1-chi)*s1f; s2=X+(1-X)*s2f; gm=.7 if abs(S)<=.5 else .6; gL=gm+(1-gm)*gLf; gR=gm+(1-gm)*gRf; k=gL+gR; I=s1+s2; mR=.75*k*(s2-ns)/I; mL=.75*k*(s1-chi)/I
    Ga=max(x1+eta+r1*np.cos(xi),eta+.5*(r1*(1+np.cos(xi))+r2*(1-np.cos(xi)))+(1-xi/np.pi)*x1+xi/np.pi*x2); Sp,Sm=max(S,0),max(-S,0); BL=2-gL+9*k/8*Sp/C; BR=2-gR+9*k/8*Sm/C
    F=gL*(chi+eta-1)+gR*(Ga-1)+.5*k*eta-(1-s1)*BL-(1-s2)*BR-(mL+mR)*eta-mR*max(1-Ga,0)-max(gL+mL-1,0)*np.sqrt(1-s1**2)-max(gR+mR-1,0)*np.sqrt(1-s2**2)
    return F-(8-1.5*k)*.1711*Sm*(1-ns)
lo=np.array([0,0,0,0,-.72,.56,0,0,0,0.]); hi=np.array([.5545,1,1.75,np.pi/2,.72,.6,1,1,1,1]); 
best=(9,None)
for rep in range(60):
    p=np.array([0,.456,.456,rng.random()*np.pi/2,-.3245,.6]+list(rng.integers(0,2,4)),float); f=val(p); h=.05
    for it in range(6000):
        q=np.clip(p+h*(hi-lo)*rng.normal(size=10)*(rng.random(10)<.35),lo,hi)
        if rng.random()<.6: # stay on the constraints: G from the perimeter, |S| maximal
            e,r1,r2,xi=q[:4]; a=1-e*e-2*e*r1*np.cos(xi)-r1*r1; b=1-e*e+2*e*r2*np.cos(xi)-r2*r2
            if a>=0 and b>=0:
                x1,x2=np.sqrt(a),np.sqrt(b); chi=np.sqrt(1-e*e); per=np.hypot(x1-x2,r1+r2)+np.hypot(x1+chi,r1)+np.hypot(x2+chi,r2); q[5]=min(.6,max(.56,per/8*(1+1e-12)))
                nu=(r2*x1+r1*x2)/(r1+r2) if r1+r2>0 else chi; ns=max(nu,x1); t=tG(q[5]); R=np.hypot(ns,e)
                if t<R: q[4]=-np.sin(max(0,np.arcsin(t/R)-np.arctan2(e,ns)))*(1-1e-12)
        g=val(q)
        if g<f: p,f,h=q,g,min(.3,h*1.4)
        else: h=max(1e-6,h*.985)
    if f<best[0]: best=(f,p)
print('min(F - cost) = %.5f at eta %.4f rho1 %.4f rho2 %.4f xi %.3f S %.4f G %.4f'%(best[0],*best[1][:6]),np.round(best[1][6:],3))
