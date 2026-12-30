# Curated by Paata Ivanisvili
# Finite statement for d=4,5 (Section 4): for all rho>0, chi>0 the lower bound That(rho,chi) of the functional is > 0 or (rho,chi) is not admissible.
# Cells [r1,r2]x[c1,c2]; all functions are monotone in each argument and are taken at the unfavourable end; safety 1e-7 per cell.
import sys, numpy as np
from math import sqrt,pi,gamma
d=int(sys.argv[1]); n=d-1; al=sqrt(2/pi); E=lambda m: sqrt(2)*gamma((m+1)/2)/gamma(m/2)
En,Ed=E(n),E(d); ka=(d-2)/(2*d*al); vp=al/2-ka; gd=al/Ed; cA=(d-2)/(2*d)/(d*gd); pi0=vp/(cA*(1/al-al))+1e-9
A0=ka+pi0*cA/al; A1=.5-pi0*cA; x1=1-1/d; tau=n*((1-x1**d)/d-x1*(1-x1**n)/n); lam=1-tau/(A0*al/2)-1e-9
def GamW(s):   # E (rho s-|t|)_+ (A0+A1|t|), closed form
    p=np.arctan(s); S,C=np.sin(p),np.cos(p)
    if n==3: k=4/pi; I=[S-S**3/3,(1-C**3)/3,(1-C**4)/4,p/8-np.sin(4*p)/32]
    else: k=1.5; I=[3*p/8+np.sin(2*p)/4+np.sin(4*p)/32,(1-C**4)/4,(1-C**5)/5,S**3/3-S**5/5]
    return k*(A0*Ed*(s*I[0]-I[1])+A1*d*(s*I[2]-I[3]))
sg=np.geomspace(3e-3,1e7,60001); gg=GamW(sg)*(1-1e-9)-1e-13; assert (np.diff(gg)>0).all()
# below s=3e-3: Gamma_W(s) >= Gamma_W(3e-3)*(s/3e-3)^2 * 0.99 is not needed: use inverse <= sg[0]
def inv_up(y): return sg[np.minimum(np.searchsorted(gg,y),len(sg)-1)]      # upper bound of the inverse function
CMAX=(d-1)*(A0+A1*al)*En+.01   # for chi>=CMAX both caps are active and That increases with chi
print('d=%d pi0=%.6f A0=%.6f A1=%.6f lam=%.6f tau=%.6f slope at infinity %.5f'%(d,pi0,A0,A1,lam,tau,(A0+A1*al)*En))
def That(r1,r2,c1,c2,u):   # c1,c2 arrays (chi cells), u: grid of [0,1/d] increasing (top), returns lower bound, infeasible flag
    k=lam*d*c1[:,None]
    V=lambda u,r: (u/r)*inv_up(c2[:,None]*r/u)        # upper bound of q(1-u)/rho, increasing in u, decreasing in rho
    # top region: cells u in [ua,ub], x in [1-ub,1-ua]
    ua,ub=u[:-1],u[1:]; h=ub-ua; xa,xb=1-ub,1-ua; Vb=V(ub[None,:],r1)
    zl=(d-1)*ua[None,:]; zu=np.minimum(xb[None,:],Vb); inf=(Vb<(d-1)*ua[None,:]-1e-9).any(1); zu=np.maximum(zu,zl)
    full=Vb>=xb[None,:]
    ct=(d/n)*(2*xa**(-n)-1+pi0)[None,:]; f=lambda z: z**(n-1)*(k-ct*z)
    first=np.minimum(f(zl),f(zu)); ex=xa[None,:]**(n-1)*k-(d/n)*np.maximum(2+(pi0-1)*xa**n,2+(pi0-1)*xb**n)[None,:]
    first=np.where(full,np.minimum(f(zl),ex),first)
    sec=np.maximum(0,xa[None,:]**(n-1)-np.minimum(xa[None,:],Vb)**(n-1))*np.maximum(0,1-d*ub)[None,:]/r2
    T=((first+sec)*h[None,:]).sum(1)
    if u[0]>0: T+=np.minimum(0,-(d/n)*(2/(1-u[0])**n+pi0))*u[0]
    # lower region x in [0,x1]
    x=np.linspace(0,x1,161); xa,xb=x[:-1],x[1:]; h=xb-xa; ch=(d/n)*pi0; Vb=V((1-xa)[None,:],r1); U=np.minimum((d-1)*(1-xa)[None,:],Vb); inf|=(Vb<xa[None,:]-1e-9).any(1); U=np.maximum(U,xb[None,:])
    g=lambda z: z**(n-1)*(k-ch*z); w=(d*(1-xb)-1)[None,:]
    v=np.minimum(np.minimum(g(xa[None,:]),g(xb[None,:])),g(U)+np.maximum(0,U**(n-1)-xb[None,:]**(n-1))*np.maximum(w,0)/r2)
    return T+(v*h[None,:]).sum(1),inf
def That0(r2,c1,c2):   # cell 0<rho<=r2: top layer in the variable s=u/rho, where V(s)=s*inv(chi/s) does not depend on rho
    k=lam*d*c1[:,None]; u=np.concatenate([[0.],np.geomspace(1e-4,1/d,400)]); ua,ub=u[:-1],u[1:]; h=ub-ua; xa,xb=1-ub,1-ua
    zl=(d-1)*ua[None,:]; ct=(d/n)*(2*xa**(-n)-1+pi0)[None,:]; f=lambda z: z**(n-1)*(k-ct*z)
    ex=xa[None,:]**(n-1)*k-(d/n)*np.maximum(2+(pi0-1)*xa**n,2+(pi0-1)*xb**n)[None,:]
    T=(np.minimum(f(zl),ex)*h[None,:]).sum(1)
    s=np.geomspace(1e-3,1/(d*r2),1500); sa,sb=s[:-1],s[1:]; Vs=sb[None,:]*inv_up(c2[:,None]/sb[None,:])
    T+=(np.maximum(0,(1-r2*sb)[None,:]**(n-1)-Vs**(n-1))*np.maximum(0,1-d*r2*sb)[None,:]*(sb-sa)[None,:]).sum(1)
    x=np.linspace(0,x1,161); xa,xb=x[:-1],x[1:]; h=xb-xa; ch=(d/n)*pi0; U=np.maximum((d-1)*(1-xa),xb)[None,:]; g=lambda z: z**(n-1)*(k-ch*z); w=(d*(1-xb)-1)[None,:]
    v=np.minimum(np.minimum(g(xa[None,:]),g(xb[None,:])),g(U)+np.maximum(0,U**(n-1)-xb[None,:]**(n-1))*np.maximum(w,0)/r2)
    return T+(v*h[None,:]).sum(1),np.zeros(len(c1),bool)
def run(r1,r2,u,lev=0,cs=None):
    if cs is None: cs=np.concatenate([np.linspace(0,1.3 if d==4 else 1.5,131),np.linspace(1.3 if d==4 else 1.5,CMAX,41)[1:]])
    c1,c2=cs[:-1],cs[1:]; tot=0; mn=9
    while len(c1):
        T,inf=That(r1,r2,c1,np.maximum(c2,1e-9),u) if r1>0 else That0(r2,c1,np.maximum(c2,1e-9)); tot+=len(c1); bad=(~inf)&(T<=1e-7); g=(~inf)&~bad
        if g.any(): mn=min(mn,(T[g]).min())
        if bad.any() and (c2-c1)[bad].min()<2e-5: return False,tot,mn,(r1,r2,c1[bad][0],T[bad].min())
        m=.5*(c1+c2)[bad]; c1,c2=np.concatenate([c1[bad],m]),np.concatenate([m,c2[bad]])
    return True,tot,mn,None
def ugrid(r1,N): 
    lo=min(r1*2e-3,1e-3); return np.concatenate([np.geomspace(lo,1/d,N+1)])
rs=np.concatenate([[0.],np.geomspace(2e-3,100,int(sys.argv[2])+1),[np.inf]]); tot=0; mn=9; fails=[]
for r1,r2 in zip(rs[:-1],rs[1:]):
    ok,t,m,b=run(r1,r2,ugrid(r1,260) if r1>0 else None); tot+=t; mn=min(mn,m)
    if not ok: fails.append(b)
print('all rho>0, chi in [0,%.3f]: rho-cells'%CMAX,len(rs)-1,'cells',tot,'fails',len(fails),fails[:3],'min lower bound on accepted cells %.7f'%mn)
