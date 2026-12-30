# Curated by Paata Ivanisvili
# Paper audit 1: Propositions 3.1 and 3.4 in dimension n = 2 with m = 1 (example (B)), against finite differences of log F.
import numpy as np
from numpy.polynomial import hermite_e as He
import math
M=36; X,W=He.hermegauss(M); W=W/W.sum()
def h2p(c):  # Hermite coefficients -> monomials (2D)
    n=c.shape[0]; T=np.array([np.pad(He.herme2poly([0]*k+[1]),(0,n-k-1)) for k in range(n)]).T
    return T @ c @ T.T
def p2h(c):
    n=c.shape[0]; T=np.array([np.pad(He.poly2herme([0]*k+[1]),(0,n-k-1)) for k in range(n)]).T
    return T @ c @ T.T
def P(t,c): n=c.shape[0]; k=np.add.outer(np.arange(n),np.arange(n)); return np.exp(-t*k)*c   # Hermite coefficients
def dx(c): r=np.zeros_like(c); n=c.shape[0]; r[:-1]=c[1:]*np.arange(1,n)[:,None]; return r     # He_k' = k He_{k-1}
def dy(c): return dx(c.T).T
def ev(c,x,y): return He.hermeval2d(x,y,c)
def mul(a,b):
    pa,pb=h2p(a),h2p(b); n=a.shape[0]; out=np.zeros((2*n-1,2*n-1))
    for i in range(n):
        for j in range(n): out[i:i+n,j:j+n]+=pa[i,j]*pb
    return p2h(out)
def setup(u0,s,T,l):
    u=P(s,u0); t=T+l*s
    K0=P(t,mul(u,u)); ux,uy=dx(u),dy(u); J=P(t,mul(ux,ux)+mul(uy,uy))
    J2=P(t,mul(dx(ux),dx(ux))+2*mul(dx(uy),dx(uy))+mul(dy(uy),dy(uy)))+J
    return K0,J,J2
g=np.meshgrid(X,X,indexing='ij'); GX,GY=g[0].ravel(),g[1].ravel(); GW=np.outer(W,W).ravel()
def logF(s,u0,T,l,lam,r):
    K0,_,_=setup(u0,s,T,l); R=lam*(1+l)*s; e=math.exp(-R); sg=math.sqrt(1-e*e)
    x=e*GX[:,None]+sg*GX[None,:]; y=e*GY[:,None]+sg*GY[None,:]
    K1=(ev(K0,x,y)**r) @ GW
    return math.log((K1**r) @ GW)
def rhs(s,u0,T,l,lam,r):
    a=r-1; rho=[1+l,lam*(1+l)]; K0c,Jc,J2c=setup(u0,s,T,l); R=rho[1]*s; e=math.exp(-R); sg=math.sqrt(1-e*e)
    x=e*GX[:,None]+sg*GX[None,:]; y=e*GY[:,None]+sg*GY[None,:]
    K=ev(K0c,x,y); kx,ky=ev(dx(K0c),x,y),ev(dy(K0c),x,y); kxx,kxy,kyy=ev(dx(dx(K0c)),x,y),ev(dx(dy(K0c)),x,y),ev(dy(dy(K0c)),x,y)
    th=ev(Jc,x,y)/K; j2=ev(J2c,x,y)/K
    xi0=np.array([kx/K,ky/K]); S0=np.array([[kxx/K-xi0[0]**2,kxy/K-xi0[0]*xi0[1]],[kxy/K-xi0[0]*xi0[1],kyy/K-xi0[1]**2]])
    Lw0=S0[0,0]+S0[1,1]-x*xi0[0]-y*xi0[1]; q0=(xi0**2).sum(0); nu0=Lw0+q0
    Kr=K**r; K1=Kr @ GW; c=lambda f:(Kr*f) @ GW/K1        # conditional expectation M_1
    m0=np.array([c(xi0[0]),c(xi0[1])]); xi1=r*e*m0
    S1=np.array([[e*e*c(r*S0[i,k]+r*r*xi0[i]*xi0[k])-xi1[i]*xi1[k] for k in (0,1)] for i in (0,1)])
    Lw1=S1[0,0]+S1[1,1]-GX*xi1[0]-GY*xi1[1]; q1=(xi1**2).sum(0); nu1=Lw1+q1
    X1=xi1[:,:,None]; cr=(xi0*X1).sum(0)
    chi0=a*Lw0+a*Lw1[:,None]+a*a*(q0+q1[:,None]+2*e*cr); chi1=a*Lw1+a*a*q1
    eta0,eta1=nu0-chi0,nu1-chi1; Y0,Y1=a*nu0+chi0,a*nu1+chi1
    G0=rho[0]*eta0; d1=c(G0); G1=rho[1]*eta1+d1
    k0=rho[0]*nu0-2*th; k1=rho[1]*nu1+r*c(k0); Z0=r*k0-G0; Z1=r*k1-G1
    F=(K1**r) @ GW; E1=lambda f:(K1**r*f) @ GW/F; E=lambda f:E1(c(f))
    Q0=rho[0]**2*eta0*Y0; Q1=rho[1]**2*eta1*Y1+2*rho[1]*d1*Y1+a*d1**2
    base=E1(Z1**2)-E1(Z1)**2+r*E1(c(Z0**2)-c(Z0)**2)+4*r*r*E(j2-th**2); Qsum=r*E(Q0)+E1(Q1)
    first=r*r*rho[0]*E(nu0)+r*rho[1]*E1(nu1)-2*r*r*E(th)
    # Proposition 3.4: coefficient vectors in the basis (w_0,w_1)
    h1=(1-a)*rho[0]/r-a*rho[0]; om0=(1-a)*rho[0]
    psi=[(1-a,-a),(0,1-a)]; hP=[(0,0),(0,h1)]; phi=[(0,a),(0,0)]
    S1e=S1[:,:,:,None]; g1={(0,0):E(q0),(0,1):e*E(cr),(1,1):E1(q1)}
    g2={(0,0):E((S0**2).sum((0,1))),(0,1):e*e*E((S0*S1e).sum((0,1))),(1,1):E1((S1**2).sum((0,1)))}
    def ip(u,v,gg): return u[0]*v[0]*gg[0,0]+(u[0]*v[1]+u[1]*v[0])*gg[0,1]+u[1]*v[1]*gg[1,1]
    tot=0
    for j in (0,1):
        u=[rho[j]**2*psi[j][i]+2*rho[j]*hP[j][i] for i in (0,1)]; v=[2*a*(i==j)+phi[j][i] for i in (0,1)]
        for gg in (g1,g2): tot+=r**(1-j)*(ip(u,v,gg)+a*ip(hP[j],hP[j],gg))
    cS0=np.array([[c(S0[i,k]) for k in (0,1)] for i in (0,1)])
    tot+=r*a*om0**2/r**2*E1((S1*(S1-r*e*e*cS0)).sum((0,1)))
    return first,base+Qsum,Qsum,tot
rng=np.random.default_rng(3)
for t in range(5):
    D=3; u0=np.zeros((D+1,D+1))
    for i in range(D+1):
        for k in range(D+1-i):
            if i+k>=1: u0[i,k]=rng.normal()/math.sqrt(math.factorial(i)*math.factorial(k))
    r=[1.5,1.3,1.8,1.6,1.9][t]; T,l,lam,s=.9,1.2,[1.,2.,1.5,.7,1.2][t],.12
    f=lambda z: logF(z,u0,T,l,lam,r); hh=4e-3
    d1=(8*(f(s+hh)-f(s-hh))-(f(s+2*hh)-f(s-2*hh)))/(12*hh); d2=(-f(s+2*hh)+16*f(s+hh)-30*f(s)+16*f(s-hh)-f(s-2*hh))/(12*hh*hh)
    A,B,Q,Q34=rhs(s,u0,T,l,lam,r)
    print('r=%.1f lam=%.1f: (log F)\' %.8f / %.8f   (log F)\'\' %.6f / %.6f   sum r^(m-j) M Q_j: 3.1 %.8f / 3.4 %.8f'%(r,lam,d1,A,d2,B,Q,Q34))
