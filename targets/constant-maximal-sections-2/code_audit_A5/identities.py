# Curated by Paata Ivanisvili
# Independent test of (1.4) (general form) and of Lemma 23 (also |sigma|>1) for the invariant body with radial function
# r = 1 + a F + b (2F^2-1) in R^5 = traceless symmetric 3x3 matrices; quasi-random points on S^4 and S^3, no group integration.
import numpy as np, sys
from scipy.stats import qmc, norm
sys.argv=['x','3000']; import direct as d
aa,bb=0.06,0.012
B=np.zeros((5,3,3)); s2,s6=np.sqrt(2),np.sqrt(6)
B[0]=np.diag([1,0,-1])/s2; B[1]=np.diag([-1,2,-1])/s6; B[2][0,1]=B[2][1,0]=1/s2; B[3][0,2]=B[3][2,0]=1/s2; B[4][1,2]=B[4][2,1]=1/s2
C3=np.sqrt(6)*np.einsum('aij,bjk,cki->abc',B,B,B)          # F(x)=C3(x,x,x)
F=lambda x:np.einsum('abc,na,nb,nc->n',C3,x,x,x,optimize=True)
gF=lambda x:3*np.einsum('abc,nb,nc->na',C3,x,x,optimize=True)
R=lambda f:1+aa*f+bb*(2*f*f-1); dR=lambda f:aa+4*bb*f
def e(psi): return np.sqrt(2/3)*np.array([np.cos(psi),np.cos(psi-2*np.pi/3),np.cos(psi+2*np.pi/3)])
def vec(diag): return np.array([np.trace(b @ np.diag(diag)) for b in B])
us=lambda s:vec(e(np.pi/6-np.arcsin(s)/3))
print('F(u_s):',[round(float(F(us(s)[None])[0]),10) for s in (0.,.3,.9)])
def sphere(n,m,seed):
    z=norm.ppf(np.clip(qmc.Sobol(n,seed=seed).random_base2(m),1e-15,1-1e-15)); return z/np.linalg.norm(z,axis=1)[:,None]
# ---- (1.4)
psi,w=np.polynomial.legendre.leggauss(80); psi=(psi+1)*np.pi/6; w=w*np.pi/6
f=np.cos(3*psi); r=R(f); rp=dR(f)*(-3*np.sin(3*psi)); T=-rp/r; dl=np.arctan(T); b=3/16*np.sin(3*psi)
Q=319/320*(1-np.cos(dl))-3/320*(np.cos(6*(psi+dl))-np.cos(6*psi)*np.cos(dl)+6*np.sin(6*psi)*np.sin(dl))
rhs=4*np.pi**2*np.sum(w*r**4*b/np.cos(dl)*Q)
gs,gw=np.polynomial.legendre.leggauss(14); gs=(gs+1)/2; gw=gw/2
def PA(s,seed):
    u=us(s); th=sphere(5,18,seed); ff=F(th); g=gF(th); g=g-(g*th).sum(1)[:,None]*th; rr=R(ff)
    P=.5*(8*np.pi**2/3)*np.mean(rr**3*np.abs((rr[:,None]*th-dR(ff)[:,None]*g) @ u))
    q3=sphere(4,17,seed+99); O=np.linalg.svd(u[None])[2][1:]; A=.25*2*np.pi**2*np.mean(R(F(q3 @ O))**4); return P-A
D=lambda s:np.mean([PA(s,k) for k in range(4)]); D0=D(0.)
print('(1.4): left %.6f  right %.6f'%(np.sum(gw*(2+1/gs**2-3*gs**2)*np.array([D(s)-D0 for s in gs])),rhs))
# ---- Lemma 23
def A(s,t,seed):
    u=us(s); O=np.linalg.svd(u[None])[2][1:]; th=sphere(4,17,seed) @ O; lo=np.zeros(len(th)); hi=np.full(len(th),2.5)
    for _ in range(45):
        m=(lo+hi)/2; x=t*u+m[:,None]*th; n=np.linalg.norm(x,axis=1); ins=n<R(F(x/n[:,None])); lo=np.where(ins,m,lo); hi=np.where(ins,hi,m)
    return .25*2*np.pi**2*np.mean(lo**4)
J=d.J; j=np.arange(1,J+1); n=3*j+1
psi2,w2=np.polynomial.legendre.leggauss(400); psi2=(psi2+1)*np.pi/6; w2=w2*np.pi/6
def right(s,t):
    X=np.cos(3*psi2); r=R(X); T=dR(X)*3*np.sin(3*psi2)/r; sg=t/r; PX=d.leg(J+1,X); v=PX[:J]-PX[2:J+2]; Ps=d.leg(J,np.array([s]))[1:,0]
    W=lambda y:(lambda P:(P[n-1]-P[n+1])/(2*n+1)[:,None])(d.leg(3*J+2,y)); Ds=.5*np.sum(v*Ps[:,None]*(W(np.clip(sg,-1,1))-W(np.zeros(1))),axis=0)
    m=np.where(abs(sg)<1,sg**2-sg**4/2,.5); return 4*np.pi**2*np.sum(w2*r**4*(T*Ds-2*3/16*np.sin(3*psi2)*m))
for s,t in ((.3,-.1),(.6,.25),(.9,-.4),(.9,.97),(.9,1.0),(.99,1.03)):
    L=np.mean([A(s,t,k)-A(s,0.,k) for k in range(3)]); print('Lemma 23 s=%.2f t=%.2f (r in [%.3f,%.3f]): direct %.6f  formula %.6f'%(s,t,R(f).min(),R(np.array([1.]))[0],L,right(s,t)))
