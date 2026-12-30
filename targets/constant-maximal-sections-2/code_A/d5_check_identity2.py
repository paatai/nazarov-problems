# Curated by Paata Ivanisvili
# finer check of (1.4) (general form) and Lemma 22 of constructor_A5.md for the body h(e_psi)=1+0.08 cos 3psi: quasi-random rotations.
import numpy as np, d5_phi as F, d5_final_test as FT, sys
from scipy.stats import qmc
A0=0.08; n=120; x,w=np.polynomial.legendre.leggauss(n); al=(x+1)*np.pi/6; wa=w*np.pi/6
H=1+A0*np.cos(3*al); D=-3*A0*np.sin(3*al); r=np.hypot(H,D); de=-np.arctan2(D,H); psi=al-de; ds=(1-8*A0*np.cos(3*al))*wa
meas=4*np.pi**2*r**3*np.sin(3*psi)*ds
def e(p): return np.sqrt(2/3)*np.array([np.cos(p),np.cos(p-2*np.pi/3),np.cos(p+2*np.pi/3)])
E=e(psi); EN=e(al); m=int(sys.argv[1]) if len(sys.argv)>1 else 18
U=qmc.Sobol(3,seed=3).random_base2(m); z=2*U[:,0]-1; f=2*np.pi*U[:,1]; c=2*np.pi*U[:,2]; S=np.sqrt(1-z*z)
v3=np.stack([S*np.cos(f),S*np.sin(f),z],1); e1=np.stack([-np.sin(f),np.cos(f),0*f],1); e2=np.cross(v3,e1); k1=e1*np.cos(c)[:,None]+e2*np.sin(c)[:,None]; k2=-e1*np.sin(c)[:,None]+e2*np.cos(c)[:,None]
K2=np.stack([k1**2,k2**2,v3**2],1); NN=len(z)
def run(fun,eps):
    u=e(np.pi/6-eps); tot=0
    for i in range(0,NN,20000): q=K2[i:i+20000] @ u; tot+=np.sum(fun(q @ E,q @ EN),0)
    return tot/NN
def PmA(eps): return np.sum(run(lambda X,Y:np.abs(Y)*(X*Y<0),eps)*meas)
def dA(eps,t): return np.sum(run(lambda X,Y:-np.sign(t)*Y*((X*r>min(0,t))&(X*r<max(0,t))),eps)*meas)
T=np.tan(de); b=3/16*np.sin(3*psi); dpsi=ds*np.cos(de)/r
gs,gw=np.polynomial.legendre.leggauss(8); ss=(gs+1)/2; ws=gw/2; P0=PmA(0.0)
lhs=sum(wt*(2+s**-2-3*s*s)*(PmA(np.arcsin(s)/3)-P0) for s,wt in zip(ss,ws)); rhs=4*np.pi**2*np.sum(r**4*b/np.cos(de)*FT.Q(psi,de)*dpsi)
print("(1.4) for a general body: lhs %.5f rhs %.5f"%(lhs,rhs),flush=True)
for s,t in ((0.3,-0.1),(0.6,-0.25),(0.6,0.2),(0.9,-0.4)):
    a=np.arcsin(s); g,gwt=np.polynomial.legendre.leggauss(40); tot=0
    for i in range(n):
        sig=t/r[i]; et=np.arcsin(sig); y=(g+1)/2*et; wy=gwt/2*et
        tot+=dpsi[i]*r[i]**4*(T[i]*(-0.5)*np.sum(wy*np.cos(y)*F.series(np.full(40,np.cos(3*psi[i])),np.full(40,a),y,J=60))-2*b[i]*(sig**2-sig**4/2))
    print("Lemma 22: s %.1f t %.2f direct %.5f formula %.5f"%(s,t,dA(a/3,t),4*np.pi**2*tot),flush=True)
