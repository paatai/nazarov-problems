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
gs=np.linspace(0,1,17); dv=np.array([D(s) for s in gs])
for deg in (3,4,5):
    V=np.array([gs**(2*k) for k in range(deg+1)]).T; c=np.linalg.lstsq(V,dv,rcond=None)[0]; res=np.max(np.abs(V @ c-dv))
    # int_0^1 (2+s^-2-3s^2)(s^{2k}) ds, k>=1
    I=[2/(2*k+1)+1/(2*k-1)-3/(2*k+3) for k in range(1,deg+1)]
    print('(1.4): left %.6f (even polynomial of degree %d, max residual %.1e)  right %.6f'%(np.dot(c[1:],I),2*deg,res,rhs))
