# Curated by Paata Ivanisvili
"""Evidence for Theorem A (d=2, s=1+beta): Newton's method for the truncated system.
Unknowns k, h=al*(cos th+h3 cos 3th+h5 cos 5th), sigma=s2 cos 2th+s4 cos 4th; equations: vertical field N_0 (modes 1,3,5), horizontal field T_0 (sine modes 2,4)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
beta=.5; s=1+beta; gx,gw=leggauss(40)
from scipy.special import gamma, zeta
c0=np.sqrt(np.pi)*gamma(s/2)/gamma((s+1)/2); kap=lambda t:c0*np.sign(t)*abs(t)**(-beta)
TH=(np.arange(24)+.5)*np.pi/12
def H(p,th): return p[0]*(np.cos(th)+p[1]*np.cos(3*th)+p[2]*np.cos(5*th))
def DH(p,th,x): return -2*p[0]*sum(c*np.sin(m*th-m*x/2)*np.sin(m*x/2) for m,c in((1,1),(3,p[1]),(5,p[2])))
def S(p,th): return p[3]*np.cos(2*th)+p[4]*np.cos(4*th)
def field(k,p,mimg=40,J0=14,J1=4000):
    P=2*np.pi/k; T=np.zeros(24); N=np.zeros(24)
    # own layer, z>0 symmetrized, substitution z=P v^4 on the first period
    v=(gx+1)/2; z1=P*v**2; w1=gw/2*P*2*v; zs=[z1]; ws=[w1]
    for m in range(1,mimg): zs.append(P*(m+v)); ws.append(gw/2*P)
    z=np.concatenate(zs); w=np.concatenate(ws); Z=mimg*P
    for a,th in enumerate(TH):
        for sg in(1,-1):
            D=DH(p,th,sg*k*z); r=(z*z+D*D)**(-(s+1)/2); dens=1+S(p,th-sg*k*z)
            N[a]+=(w*D*r*dens).sum(); T[a]+=(w*sg*z*r*dens).sum()
        u=np.arange(64)*2*np.pi/64; N[a]+=2*np.mean((H(p,th)-H(p,u))*(1+S(p,u)))*Z**(-s)/s
    M=64; u=np.arange(M)*2*np.pi/M; img=np.arange(-mimg,mimg)
    for j in list(range(1,J0+1))+list(range(-J0,0)):
        hj=(-1)**j*H(p,u); dens=1+S(p,u)
        for a,th in enumerate(TH):
            t=H(p,th)-j-hj; x=((th-u)[:,None]/k-img[None,:]*P); r=(x*x+t[:,None]**2)**(-(s+1)/2)
            N[a]+=(r*(t*dens)[:,None]).sum()*P/M; T[a]+=(r*x*dens[:,None]).sum()*P/M
            L=mimg*P; x0=th/k
            N[a]+=np.mean(t*dens)*((L-x0)**(-s)+(L+x0)**(-s))/s; T[a]+=np.mean(dens)*((L+x0)**(1-s)-(L-x0)**(1-s))/(s-1)
    js=np.arange(J0+1,J1+1)
    for a,th in enumerate(TH):
        d=(H(p,th)-H(p,u)); N[a]+=np.mean([(kap(dd-js)+kap(dd+js)).sum() for dd in d]) -np.mean(d)*2*beta*c0*(J1+.5)**(-beta)/beta
    return T,N
def G(q,al):
    k=q[0]; p=[al]+list(q[1:]); T,N=field(k,p); T0,N0=field(k,[0,0,0,0,0]); T=T-T0; N=N-N0;   # flat layers: exact value 0, so this removes the quadrature error
    c=lambda m:(N*np.cos(m*TH)).mean()*2; e=lambda m:(T*np.sin(m*TH)).mean()*2
    return np.array([c(1)/al,c(3)/al,c(5)/al,e(2),e(4)]),T,N
T,N=field(1.858247,[1e-3,0,0,0,0]); print('linear response at k_*: N_1/al=%.2e, T: %.1e'%((N*np.cos(TH)).mean()*2/1e-3,abs(T).max()))
T,N=field(2.0,[1e-3,0,0,0,0]); print('k=2: N_1/al=%.4f (Q_A(2)=1.0997)'%((N*np.cos(TH)).mean()*2/1e-3))
for al in(.02,.08,.15):
    q=np.array([1.858,0,0,0,0.]); 
    for it in range(6):
        g,T,N=G(q,al); Jm=np.zeros((5,5))
        for i in range(5): dq=q.copy(); dq[i]+=1e-5; Jm[:,i]=(G(dq,al)[0]-g)/1e-5
        q=q-np.linalg.solve(Jm,g)
        if abs(g).max()<1e-9: break
    g,T,N=G(q,al); print("al=%.2f k=%.6f h3=%.2e h5=%.2e s2=%.5f s4=%.2e | max|N|=%.1e max|T|=%.1e"%(al,*q,abs(N).max(),abs(T).max()),flush=True)
