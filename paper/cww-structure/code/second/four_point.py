# Curated by Paata Ivanisvili
"""Certified statement (used in Section 3 of the report).
Put a=s3-T, c=s3-T*y, b=a+th*(c-a) with T in [0,0.7321], y in [0,1], th in [0,1] (s3=sqrt 3), h_ac=(c-a)/2=T(1-y)/2,
  Theta_R(a,b,c)=R(a,c)+R(M(a,b),M(a,c))-R(a,M(b,c))-R(b,c),
  Theta_P(a,b,c)=-P(a,c)-P(M(a,c),M(b,c))+P(M(a,b),c)+P(a,b).
Then -d^2 Theta_R/(da dc) >= m_R*T*h_ac and -d^2 Theta_P/(da dc) >= m_P*T*h_ac
with m_R, m_P > 0 printed below.  (The quotients are continuous up to T=0 and y=1.)
All boxes are closed and cover the whole parameter domain."""
import sys, numpy as np
from ivec import *
def beta_all(C,H,T):
    """beta/T, d beta/d mu, d beta/d h at mu=s3-T*C, h=T*H (H may be negative):
       beta=mu(3-mu^2+h^2)/(dV)-h(mu^2-d)(1/V+1/d)/d , d=1+h^2, V=d-mu h ; R_b=h^2 beta/2 ;
       alpha(mu,h)=beta(mu,-h), P_a=h^2 alpha/2"""
    mu=S3-T*C; h=T*H; h2=h.sq(); mu2=mu.sq(); d=1.0+h2; V=d-mu*h
    N1=mu*(3.0-mu2+h2); N1hat=mu*(C*(S3+mu)+T*H.sq())
    q=mu2-d; iV=1.0/V; idd=1.0/d; s=iV+idd
    bh=N1hat*idd*iV-H*q*idd*s
    bmu=(3.0-3.0*mu2+h2)*idd*iV+N1*h*idd*iV*iV-h*(2.0*mu*s+q*h*iV*iV)*idd
    k=2.0*h-mu
    bhh=2.0*mu*h*idd*iV-N1*2.0*h*idd*idd*iV-N1*k*idd*iV*iV-q*s*idd-h*(q*(-(k*iV*iV)-2.0*h*idd*idd)-2.0*h*s)*idd+2.0*h2*q*s*idd*idd
    return bh,bmu,bhh
def R_quant(C,H,T):
    bh,bmu,bhh=beta_all(C,H,T)
    om=0.5*(bh-0.5*H*(bmu-bhh)); rbb=0.5*(bh+0.5*H*(bmu+bhh)); rb=0.5*bh
    return om,rbb,rb            # -R_ab/(hT), R_bb/(hT), R_b/(h^2 T)
def P_quant(C,H,T):
    ah,amu,mah=beta_all(C,-H,T); a_h=-mah
    pab=0.5*(ah+0.5*H*(amu+a_h)); paa=0.5*(0.5*H*(amu-a_h)-ah); pa=0.5*ah
    return pab,paa,pa           # P_ab/(hT), P_aa/(hT), P_a/(h^2 T)
def pair(C,H,T):
    mu=S3-T*C;h=T*H;d=1.0+h.sq();sd=d.sqrt()
    z=mu*h/d
    e=mu*T/(sd*(1.0+sd))        # y(M)=C+e*H^2
    Ma=(1.0+z)/(2.0*sd); Mb=(1.0-z)/(2.0*sd); Mab=mu*(1.0-2.0*h.sq())/(4.0*d.sq()*sd)
    return e,Ma,Mb,Mab
def both(T,y,th):
    w=1.0-y                                   # c-a = T*w
    H_ac=0.5*w; C_ac=0.5*(1.0+y)
    H_ab=0.5*th*w; C_ab=1.0-H_ab
    H_bc=0.5*(1.0-th)*w; C_bc=0.5*(1.0+y)-0.5*th*w+0.0
    C_bc=1.0-0.5*(1.0+th)*w
    e_ac,Ma_ac,Mb_ac,Mab_ac=pair(C_ac,H_ac,T)
    e_ab,Ma_ab,Mb_ab,_=pair(C_ab,H_ab,T)
    e_bc,Ma_bc,Mb_bc,_=pair(C_bc,H_bc,T)
    Y_ab=C_ab+e_ab*H_ab.sq(); Y_ac=C_ac+e_ac*H_ac.sq(); Y_bc=C_bc+e_bc*H_bc.sq()
    one=IV(1.0)
    # Theta_R
    om_ac,_,_=R_quant(C_ac,H_ac,T)
    r1=0.5*(1.0+th)-0.25*w*(1.0-th).sq()*e_bc
    om1,_,_=R_quant(0.5*(one+Y_bc),0.5*w*r1,T)
    r2=0.5*(1.0-th)+0.25*w*(e_ab*th.sq()-e_ac)
    H2=0.5*w*r2
    om2,rbb2,rb2=R_quant(0.5*(Y_ab+Y_ac),H2,T)
    A=om_ac-r1*om1*Mb_bc-r2*((rbb2*Ma_ac-om2*Ma_ab)*Mb_ac+rb2*T*H2*Mab_ac)
    # Theta_P
    pab,_,_=P_quant(C_ac,H_ac,T)
    s1=1.0-0.5*th+0.25*w*th.sq()*e_ab
    pab1,_,_=P_quant(0.5*(Y_ab+y),0.5*w*s1,T)
    s2=0.5*th+0.25*w*(e_ac-e_bc*(1.0-th).sq())
    H3=0.5*w*s2
    pab2,paa2,pa2=P_quant(0.5*(Y_ac+Y_bc),H3,T)
    B=pab-s1*pab1*Ma_ab+s2*((paa2*Mb_ac+pab2*Mb_bc)*Ma_ac+pa2*T*H3*Mab_ac)
    return A,B
def run(n0,target,maxdepth=8):
    TT=np.linspace(0,0.7321,n0+1); G=np.linspace(0,1,n0+1)
    I,J,K=np.meshgrid(np.arange(n0),np.arange(n0),np.arange(n0),indexing='ij')
    b=[TT[I.ravel()],TT[I.ravel()+1],G[J.ravel()],G[J.ravel()+1],G[K.ravel()],G[K.ravel()+1]]
    mn=[np.inf,np.inf]; total=0
    for dep in range(maxdepth):
        n=len(b[0]); total+=n
        bad=np.zeros(n,bool)
        for s in range(0,n,200000):
            sl=slice(s,min(n,s+200000))
            A,B=both(IV(b[0][sl],b[1][sl]),IV(b[2][sl],b[3][sl]),IV(b[4][sl],b[5][sl]))
            f=~((A.lo>=target[0])&(B.lo>=target[1]))
            bad[sl]=f
            if np.any(~f):
                mn[0]=min(mn[0],A.lo[~f].min()); mn[1]=min(mn[1],B.lo[~f].min())
        print("depth",dep,"boxes",n,"undecided",int(bad.sum()),flush=True)
        if not bad.any(): return mn,total
        c=[x[bad] for x in b]
        mT=(c[0]+c[1])/2;my=(c[2]+c[3])/2;mt=(c[4]+c[5])/2
        new=[[],[],[],[],[],[]]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    v=[mT if i else c[0],c[1] if i else mT,my if j else c[2],c[3] if j else my,mt if k else c[4],c[5] if k else mt]
                    for q in range(6): new[q].append(v[q])
        b=[np.concatenate(x) for x in new]
    raise RuntimeError("not certified")
if __name__=="__main__":
    mn,total=run(40,(0.1,0.1))
    print("CERTIFIED: m_R >= %.6f, m_P >= %.6f ; boxes %d"%(mn[0],mn[1],total))
