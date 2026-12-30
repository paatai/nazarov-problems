# Curated by Paata Ivanisvili
# Numerical sanity checks (NOT part of the proof), numpy only.
# (1) formula (3.4): pi(u) int_{S(E) cap u^perp} f = C int_{S^2} f pi |<x,u>|^5 with one constant C, by Monte Carlo in E=R^15
# (2) int_{S(E)} f*(<nu,grad g>-form): for a star body with rho^14=f: int_{dL}<nu,grad g>dS computed in two ways
# (3) the pointwise inequality g(nu)<=<nu,grad g(x)> for random pairs of the chamber
import numpy as np
rng=np.random.default_rng(5)
def Ups(x,y):
    x=np.abs(x);y=np.abs(y); return np.abs(x*x-y*y)*(x**3-y**3)*np.minimum(x,y)**2
def pif(X,Y,Z): return (X*X-Y*Y)*(X*X-Z*Z)*(Y*Y-Z*Z)
def g(X,Y,Z): return (Ups(X,Y)+Ups(Y,Z)+Ups(Z,X))/pif(X,Y,Z)
f=lambda P,q: 1+0.8*(q-0.5)+3.0*P       # P=XYZ=tr x^3/3, q=X^4+Y^4+Z^4=3/2-2 tr x^4 on the unit sphere
def herm(n):
    A=rng.normal(size=(n,4,4))+1j*rng.normal(size=(n,4,4)); A=(A+A.conj().transpose(0,2,1))/2
    # Gaussian for <x,y>=tr xy: diagonal N(0,1), off-diagonal re,im N(0,1/2)
    A-=np.trace(A,axis1=1,axis2=2)[:,None,None]*np.eye(4)/4; return A
def diag(u): X,Y,Z=u; return np.array([X+Y+Z,X-Y-Z,-X+Y-Z,-X-Y+Z])/2
# quadrature on S^2: gauss in z, uniform in angle
zz,wz=np.polynomial.legendre.leggauss(400); ph=(np.arange(1600)+0.5)*2*np.pi/1600
ZZ,PH=np.meshgrid(zz,ph,indexing='ij'); R=np.sqrt(1-ZZ**2); XX=R*np.cos(PH); YY=R*np.sin(PH); WW=wz[:,None]*np.ones_like(PH)*2*np.pi/1600
FF=f(XX*YY*ZZ,XX**4+YY**4+ZZ**4); PP=pif(XX,YY,ZZ)
print('(1) ratio  pi(u)*mean_{u^perp} f / int f pi |<x,u>|^5   (must not depend on u or f)')
for th in (0.15,0.35,0.6,0.72):
    u=np.array([-np.sin(th),np.cos(th),0]); U=np.diag(diag(u)).astype(complex)
    A=herm(400000); A-=np.einsum('nij,ji->n',A,U).real[:,None,None]*U
    n2=np.einsum('nij,nji->n',A,A).real; A2=A @ A; t3=np.einsum('nij,nji->n',A2,A).real/n2**1.5; t4=np.einsum('nij,nji->n',A2,A2).real/n2**2
    v=f(t3/3,1.5-2*t4); K=np.abs(XX*u[0]+YY*u[1])**5
    print('  theta',th,' f:',round(pif(*u)*v.mean()/(FF*PP*K*WW).sum(),5),'+-',round(abs(pif(*u))*v.std()/np.sqrt(len(v))/abs((FF*PP*K*WW).sum()),5),'  f=1:',round(pif(*u)/(PP*K*WW).sum(),5))
# (2) int_{dL}<nu,grad g>dS = c_E int_{S^2} [rho^14 g - rho^13 <grad rho,grad g>] pi^2  versus 3 c_E/14 int rho^14 pi (Delta Upsilon)(on S^2)
rho=FF**(1/14)
def dtheta(F): return (np.roll(F,-1,1)-np.roll(F,1,1))/(2*2*np.pi/1600)
def G(X,Y,Z):
    a,b,c=np.abs(X),np.abs(Y),np.abs(Z); s=np.sort(np.stack([a,b,c]),0); z,y,x=s
    return x-y*y*z*z/((x+y)*(x*x-z*z))-(y**4+y**3*z+y*y*z*z+y*z**3+z**4)/((x*x-z*z)*(y+z))
h=1e-5
def tang(fun):
    # derivatives along two tangent directions by central differences
    e1=(-np.sin(PH),np.cos(PH),0*PH); e2=(-ZZ*np.cos(PH),-ZZ*np.sin(PH),R)
    r=[]
    for e in (e1,e2):
        p=[(XX+s*h*e[0],YY+s*h*e[1],ZZ+s*h*e[2]) for s in (1,-1)]
        r.append((fun(*p[0])-fun(*p[1]))/(2*h))
    return r
def rhof(X,Y,Z):
    n=np.sqrt(X*X+Y*Y+Z*Z); return f(X*Y*Z/n**3,(X**4+Y**4+Z**4)/n**4)**(1/14)
dg=tang(G); dr=tang(rhof); lhs=((FF*G(XX,YY,ZZ)-rho**13*(dg[0]*dr[0]+dg[1]*dr[1]))*PP**2*WW).sum()
def lapU(X,Y):
    k=1e-4; return (Ups(X+k,Y)+Ups(X-k,Y)+Ups(X,Y+k)+Ups(X,Y-k)-4*Ups(X,Y))/k**2
rhs=3/14*(FF*PP*lapU(XX,YY)*WW).sum(); print('(2)',lhs,rhs)
print('    mean of g: int_{S^2} g pi^2 =',(G(XX,YY,ZZ)*PP**2*WW).sum(),'  3*int pi Upsilon =',3*(PP*Ups(XX,YY)*WW).sum(),'  3*8*(I10/672)*J =',24*np.pi*np.prod([(2*k-1)/(2*k) for k in range(1,6)])/672*(64/63-26*2**.5/105))
# (3)
worst=-1e9
for _ in range(40):
    a=np.sort(np.abs(rng.normal(size=(3,200000)))**rng.choice([.5,1,3]),0)[::-1]; b=np.sort(np.abs(rng.normal(size=(3,200000)))**rng.choice([.5,1,3]),0)[::-1]
    a=a/np.linalg.norm(a,axis=0); b=b/np.linalg.norm(b,axis=0); sg=rng.choice([-1,1],size=200000)
    e=1e-6; gr=[(G(*(a+e*np.eye(3)[i][:,None]))-G(*(a-e*np.eye(3)[i][:,None])))/(2*e) for i in range(3)]
    gr=np.array(gr); ok=(a[0]-a[1]>1e-3)&(a[1]-a[2]>1e-3)&(a[2]>1e-3)&(b[0]-b[2]>1e-3)
    b2=b.copy(); b2[2]*=sg      # nu may lie on the other side of Z=0
    val=(G(*b2)-(b2*gr).sum(0))/(1+np.abs(gr).sum(0)); worst=max(worst,val[ok].max())
print('(3) max of (g(nu)-<nu,grad g(x)>)/(1+|grad g|) over 8*10^6 random pairs:',worst)
