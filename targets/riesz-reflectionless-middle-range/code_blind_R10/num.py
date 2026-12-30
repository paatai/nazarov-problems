# Curated by Paata Ivanisvili
import numpy as np
from fractions import Fraction as Fr
import sys
F=sys.argv[1]   # path of n047_R10_cert_s1400.txt
L=open(F).read().splitlines()
par=[int(v) for v in L[1].split()]
s,s1,e,m,i0,j0,eta,eta1,eta2=[v/1000 for v in par[:9]]
T=[]
for l in L[2:]:
    w=l.split()
    T.append((w[0],int(w[1]),int(w[2])/1000,int(w[3])/1000,int(w[4])/1000,int(w[5]),int(w[6])/1e9))
assert len(T)==par[9]
kap=s1-s; n0=1-kap/2; N=s1+1; jd=s+1-e-m; cz=-2*jd-2+j0
print('kappa,n0,N,jd,cz',kap,n0,N,jd,cz)
S=sum(int(l.split()[6]) for l in L[2:] if l.split()[0]=='B' and l.split()[1]=='0' and l.split()[2]=='-2400')
print('sum of B, q=0, l=-2.4 (1e-9 units):',S,' n0*e/2 =',Fr(405,1000)*Fr(110,1000)/2*10**9)
def mats(r,P,wr,wt):   # wr = cos-type: p.omega , wt = p.tau ; arrays
    C=(1+P*P)/2; Vp=(r*r+P*P-1)/2
    lr,lP,lC=np.log(r),np.log(P),np.log(C); Q=P*P-1
    def f(l,j,g,k): return np.exp(l*lr+j*lP+g/2*lC)*Q**k
    def fP(l,j,g,k):  # P f_P
        b=np.exp(l*lr+j*lP+g/2*lC)
        return b*((j+g*P*P/(2*C))*Q**k+(2*k*P*P*Q**(k-1) if k>0 else 0))
    z=np.zeros_like(r)
    H=z.copy(); Hr=z.copy(); Ht=z.copy(); H0=z.copy();H0r=z.copy();H0t=z.copy()
    Fv={t:[z.copy(),z.copy(),z.copy()] for t in 'ABC'}
    for (t,q,l,j,g,k,c) in T:
        if t=='H':
            v=c*r**l*P**j; H+=v; Hr+=v*(l/r+j*wr/P**2); Ht+=v*j*wt/P**2
            jj=e-s-1-l-j; v=c*r**l*P**jj; H0+=v; H0r+=v*(l/r+jj*wr/P**2); H0t+=v*jj*wt/P**2
        else:
            v=c*f(l,j,g,k); vP=c*fP(l,j,g,k); A=Fv[t]
            if q==1: A[0]+=v*r; A[2]+=(N+l)*v+Vp/P**2*vP
            else: A[0]+=v*wr; A[1]+=v*wt; A[2]+=N*v+l*v*Vp/r**2+vP
    G1=n0*(P**e-1)*r**(-s-1)
    Gr=H0r+n0*r**(-s-1)*(e*P**(e-2)*wr-(s+1)*(P**e-1)/r); Gt=H0t+n0*r**(-s-1)*e*P**(e-2)*wt
    chi=(1+r*r)**-.5; chr_=-r*(1+r*r)**-1.5; beta=chr_+n0*(r/(np.sqrt(1+r*r)*(1+np.sqrt(1+r*r))))*1.0
    # (1-chi)/r = r/(sqrt(1+r^2)(1+sqrt(1+r^2)))
    a,b,c=Fv['A'],Fv['B'],Fv['C']; q0=(s+1)*r**(-s-1)
    M=np.zeros(r.shape+(4,4))
    M[...,0,0]=q0+H; M[...,1,1]=H
    M[...,2,2]=H*n0**2/r**2+n0*Hr/r+2*n0*a[0]/r+a[2]
    M[...,3,3]=q0*beta**2+H*chr_**2+chi*chr_*Hr-Gr*chr_+c[2]
    M[...,0,2]=H*n0/r+.5*Hr+a[0]
    M[...,0,3]=q0*beta+H*chr_+.5*chi*Hr-.5*Gr+b[0]
    M[...,1,2]=.5*Ht+a[1]
    M[...,1,3]=.5*chi*Ht-.5*Gt+b[1]
    M[...,2,3]=H*n0*chr_/r+.5*Hr*chr_+.5*chi*n0*Hr/r-.5*n0*Gr/r+n0*b[0]/r+b[2]
    for i in range(4):
        for k in range(i): M[...,i,k]=M[...,k,i]
    return M,H
def scal(M,w):
    return M*np.stack(w,-1)[...,:,None]*np.stack(w,-1)[...,None,:]
if __name__=='__main__':
    th=np.linspace(0,np.pi,361)
    # chart I
    for lo,hi in [(-12,-6),(-6,-3),(-3,-1.5),(-1.5,np.log(.5))]:
        sg=np.linspace(lo,hi,241); R,TH=np.meshgrid(np.exp(sg),th,indexing='ij')
        P=np.sqrt(1+2*R*np.cos(TH)+R*R)
        M,H=mats(R,P,np.cos(TH)+R,-np.sin(TH))
        o=[R**((s+1)/2),R**(i0/2),R**((s+3-eta)/2),R**((s+1+eta1)/2)]
        ev=np.linalg.eigvalsh(scal(M,o)); k=np.unravel_index(ev[...,0].argmin(),R.shape)
        print('chart I log r in [%.2f,%.2f]: min eig %.3e at r=%.4g theta=%.3f; max eig %.3g; min H %.3g'%(lo,hi,ev[...,0].min(),R[k],TH[k],ev[...,3].max(),H.min()))
    for lo,hi in [(-40,-20),(-20,-10),(-10,-5),(-5,-2),(-2,-1),(-1,0)]:
        ta=np.linspace(lo,hi,241); P,PS=np.meshgrid(np.exp(ta),th,indexing='ij')
        r=np.sqrt(1-2*P*np.cos(PS)+P*P); r=np.maximum(r,1e-300)
        ok=r>.3
        r=np.where(ok,r,1.); 
        M,H=mats(r,P,P*(P-np.cos(PS))/r,-P*np.sin(PS)/r)
        o=[P**(j0/2),P**(j0/2),P**(j0/2+1),P**(-cz/2)]
        ev=np.linalg.eigvalsh(scal(M,o)); ev[~ok]=9; k=np.unravel_index(ev[...,0].argmin(),r.shape)
        print('chart 0 log P in [%.2f,%.2f]: min eig %.3e at P=%.4g psi=%.3f; max eig %.3g; min H %.3g'%(lo,hi,ev[...,0].min(),P[k],PS[k],np.where(ok,ev[...,3],0).max(),H.min()))
    for lo,hi in [(0,1),(1,2),(2,5),(5,10),(10,20),(20,40),(40,80)]:
        ta=np.linspace(lo,hi,241); P,PS=np.meshgrid(np.exp(ta),th,indexing='ij')
        r=np.sqrt(1-2*P*np.cos(PS)+P*P); ok=r>.3; r=np.where(ok,r,1.)
        M,H=mats(r,P,P*(P-np.cos(PS))/r,-P*np.sin(PS)/r)
        o=[P**(m/2),P**(m/2),P**(m/2+1),P**((N+eta2)/2)]
        ev=np.linalg.eigvalsh(scal(M,o)); ev[~ok]=9; k=np.unravel_index(ev[...,0].argmin(),r.shape)
        print('chart inf log P in [%.2f,%.2f]: min eig %.3e at P=%.4g psi=%.3f; max eig %.3g; min H*P^m %.3g'%(lo,hi,ev[...,0].min(),P[k],PS[k],np.where(ok,ev[...,3],0).max(),(H*P**m)[ok].min()))
