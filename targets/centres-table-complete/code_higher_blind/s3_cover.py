# Curated by Paata Ivanisvili
# Covering for S3: for all (r,gam,C,phi), r in [.5,.5971], cos(gam)>=.42, 0<=C<=pi/3, 0<=phi<=min(C/2+gam,(pi-3C)/2),
# outside {r<=.505, gam<=.1, C<=.1}: max(B1,B2,B3) > 2r or sin(gam) > T (no such configuration). Monotone bounds on boxes, safety 1e-7.
import numpy as np, sys
from numpy import sin,cos,sqrt
Q=[(.6,1.855),(.8,1.83),(1.05,1.80),(1.5,1.76),(2.,1.70),(3.4,1.6)]
def half(l,Y):   # lower bound of l*p(Y/l)
    u=Y/l+1e-12; q=np.select([u<=a for a,_ in Q],[b for _,b in Q],4/3); return .5*l+.5*sqrt(l*l+(q*Y)**2)
def lower(b):
    r1,r2,g1,g2,C1,C2,p1,p2=b
    B3=.5*cos(g2)*(sin(C1)+2*cos(C2/2)*cos(np.minimum(p2,np.pi/2)))-2*r2
    den=cos(C2)+cos(np.minimum(2*p2,np.pi)); num=cos(2*np.maximum(p1-g2,0))-cos(C2)
    mu=np.where(den>1e-6,np.minimum(1/3,np.maximum(num,0)/np.maximum(den,1e-6)),1/3)
    db=2*cos(g1)*mu/(1+mu); t=(4-8*r1*r1-r1)/(3*r1); T=np.where(db<.999,np.minimum(1,t/np.maximum(1-db,1e-3)),1.)
    Y0=r1*(cos(g1)*sqrt(np.maximum(0,1-T*T))+sin(g1)*T)+sin(g1)
    B1=half(cos(g2),Y0/(1+.3516*mu))-g2**3/24-2*r2
    B2=half(cos(g2)/(1+mu),Y0)-2*r2
    m=np.maximum(np.maximum(B1,B2),B3)
    return np.where(sin(g1)>T+1e-7,9.,m)
g=np.arccos(.42)
def outside(b):   # box contains no admissible point of the region
    r1,r2,g1,g2,C1,C2,p1,p2=b
    return (p1>np.minimum(C2/2+g2,(np.pi-3*C1)/2)+1e-9)|((r2<=.505+1e-12)&(g2<=.1+1e-12)&(C2<=.1+1e-12))
r=np.concatenate([[.5,.505],np.linspace(.505,.5971,24)[1:]]); gg=np.concatenate([np.linspace(0,.1,5),np.linspace(.1,g+1e-9,21)[1:]]); CC=np.concatenate([np.linspace(0,.1,5),np.linspace(.1,np.pi/3+1e-9,21)[1:]]); pp=np.linspace(0,np.pi/2,17)
A=np.array([(r[i],r[i+1],gg[j],gg[j+1],CC[k],CC[k+1],pp[l],pp[l+1]) for i in range(len(r)-1) for j in range(len(gg)-1) for k in range(len(CC)-1) for l in range(len(pp)-1)]).T
tot=0; depth=0; mn=9
while A.shape[1]:
    A=A[:,~outside(A)]; tot+=A.shape[1]
    lo=[lower(A[:,i:i+2000000]) for i in range(0,A.shape[1],2000000)]; lo=np.concatenate(lo) if lo else np.zeros(0)
    ok=lo>1e-7; mn=min(mn,lo[ok].min()) if ok.any() else mn
    A=A[:,~ok]; print('depth',depth,'boxes so far',tot,'left',A.shape[1],flush=True)
    if A.shape[1]==0 or depth>60: break
    w=np.array([(A[2*i+1]-A[2*i])*s for i,s in enumerate((3.,1.,1.,.7))]); k=w.argmax(0); mid=.5*(A[2*k,np.arange(A.shape[1])]+A[2*k+1,np.arange(A.shape[1])])
    L=A.copy(); R=A.copy(); L[2*k+1,np.arange(A.shape[1])]=mid; R[2*k,np.arange(A.shape[1])]=mid; A=np.concatenate([L,R],1); depth+=1
print('DONE' if A.shape[1]==0 else 'NOT DONE',' total boxes',tot)
