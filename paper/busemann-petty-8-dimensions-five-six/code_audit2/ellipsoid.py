# Curated by Paata Ivanisvili
# Proposition 2.1 and Remark 2.2(b) tested on ellipsoids (they satisfy (P8)); the formula |K cap u^perp| = kappa_{n-1} prod(a_i)/h(u)
import numpy as np
rng=np.random.default_rng(5)
def test(n,ax,m=400000):
    Z=rng.normal(size=(m,n)); w=Z/np.linalg.norm(Z,axis=1)[:,None]; ax=np.array(ax,float); wt=1.0
    rho=lambda w:1/np.sqrt(((w/ax)**2).sum(1)); h=lambda u:np.sqrt(((u*ax)**2).sum(1))
    # exact normalisation via E rho^{n-1}: use V: sample estimate
    r=rho(w); c=np.mean(r**(n-1))**(-1/(n-1)); ax=ax*c; r=r*c; H=h(w); prod=np.prod(ax); a=prod/H; N=prod; l=N**(1/n)      # N=|K|/kappa_n=prod a_i exactly
    a=a/np.mean(a); hb=H/l
    # normal at rho w: nu ~ w/ax^2 ; z = rho/h(nu)=1/<w,nu>
    nu=w/ax**2; nu/=np.linalg.norm(nu,axis=1)[:,None]; z=1/(w*nu).sum(1)
    out=[]
    for name,P in (('P=0',lambda x:0*x),('P=(1-x)^2/2x',lambda x:(1-x)**2/(2*x)),('P=0.3(1-x)+',lambda x:.3*np.maximum(1-x,0))):
        e=a**(n+1)*(1-hb+P(hb))+(1-hb**-n)/n; Psi=r**(n-1)*(z-1)+r**(n-1)*z*P(r/(l*z)); out.append((name,1+Psi.mean(),l**(n-1)*(1+e.mean())))
    P=lambda x:(1-x)**2/(2*x); lhs=l**-(n-2)*np.mean(r**(n-2)*z**2); rhs=1+np.mean(a**(n+1)*(1/hb-hb)+2/n*(1-hb**-n)); out.append(('Remark 2.2(b)',lhs,rhs)); return out
for n,ax in ((5,[1,1,1,1,1.3]),(5,[1,1.2,1.5,.8,2]),(6,[1,1,1,1,1,1.4]),(6,[1,1.2,1.5,.8,2,.6])):
    print(n,ax,[(k,round(a,4),'<=',round(b,4),a<=b+2e-3) for k,a,b in test(n,ax)])
