# Curated by Paata Ivanisvili
# Theorem 1 in dimension 1: Poisson mean of S_tau <= E(sigma) <= S_0 + log(1+4 sigma |R'|^2); identity (1.3); second-moment formula (1.1)
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(5)
# R = sum of Gaussians a_k exp(-(x-m_k)^2/(4 v_k)+ i p_k x), evolution explicit: Rfun(z,zeta)=e^{z Lap}R at complex zeta
def mk(K):
    return rng.normal(size=K)+1j*rng.normal(size=K), rng.normal(size=K)*2, np.exp(rng.normal(size=K)*.5), rng.normal(size=K)*1.5
def Rz(P,z,w):
    a,m,v,p=P; s=0
    for ak,mk_,vk,pk in zip(a,m,v,p):
        # e^{z d^2} of exp(-(x-m)^2/(4v)+ipx) = sqrt(v/(v+z)) exp(-(x-m)^2/(4(v+z)) + ...): complete the square
        A=1/(4*vk); B=mk_/(2*vk)+1j*pk; C=-mk_**2/(4*vk)          # exp(-A x^2+B x+C)
        D=1+4*A*z; s=s+ak*np.exp((-A*w**2+B*w+B**2*z)/D+C)/np.sqrt(D)
    return s
x=np.linspace(-60,60,24001); dx=x[1]-x[0]
def run(P,sig):
    R=Rz(P,0,x); nr=np.sqrt((abs(R)**2).sum()*dx); a,m,v,p=P; P=(a/nr,m,v,p); R=R/nr
    dR=np.gradient(R,dx,edge_order=2); g=(abs(dR)**2).sum()*dx
    def S(t):
        L=max(60,60*abs(t)); y=np.linspace(-L,L,40001); r=abs(Rz(P,1j*t,y))**2; r=r[r>1e-300] if False else r; dy=y[1]-y[0]; q=np.where(r>1e-290,r,1); return -(np.where(r>1e-290,r*np.log(q),0)).sum()*dy
    th=(np.arange(400)+.5)/400*np.pi-np.pi/2; pois=np.mean([S(sig*np.tan(t)) for t in th])     # tau = sigma tan(theta), uniform theta
    S0=S(0.0)
    y=np.linspace(-40,40,1601); e=np.linspace(-14*np.sqrt(sig)-6*sig,14*np.sqrt(sig)+6*sig,1601); Y,H=np.meshgrid(y,e,indexing="ij"); rho=abs(Rz(P,sig,Y+1j*H))**2*np.exp(-H**2/(2*sig))/np.sqrt(2*np.pi*sig); da=(y[1]-y[0])*(e[1]-e[0])
    mass=rho.sum()*da; m2=(H**2*rho).sum()*da; Ent=-(np.where(rho>1e-290,rho*np.log(np.where(rho>1e-290,rho,1)),0)).sum()*da-.5*np.log(2*np.pi*np.e*sig)
    return pois,Ent,S0+np.log(1+4*sig*g),S0+4*sig*g,mass-1,m2-(sig+4*sig**2*g)
print("columns: Poisson mean of S_tau, E(sigma), S_0+log(1+4 sigma g), S_0+4 sigma g | mass-1, second moment error")
for K in (1,2,3,4,6):
    for sig in (.05,.4,3.0):
        P=mk(K); 
        if K==1: P=(np.array([1.0+0j]),np.array([0.]),np.array([.7]),np.array([0.]))
        r=run(P,sig); print(K,sig," ".join(f"{t:.6f}" for t in r[:4]),"|",f"{r[4]:.1e} {r[5]:.1e}", "ok" if r[0]<=r[1]+1e-4 and r[1]<=r[2]+1e-4 else "VIOLATION",flush=True)
# (1.3) for Phi = Phi_eps: Laplacian of F/4 versus the right side
P=mk(3); ep=.3; Phi=lambda U:(U+ep)*np.log(U+ep)-ep*np.log(ep); g2=lambda U:2*ep**2/(U+ep)**3
def F(z):
    s=z.real; y=np.linspace(-40,40,2401); e=np.linspace(-16*np.sqrt(s)-8,16*np.sqrt(s)+8,2401); Y,H=np.meshgrid(y,e,indexing="ij"); return (Phi(abs(Rz(P,z,Y+1j*H))**2)*np.exp(-H**2/(2*s))/np.sqrt(2*np.pi*s)).sum()*(y[1]-y[0])*(e[1]-e[0])
z=.6+.35j; h=2e-2; lap=(sum(-F(z+2*h*d)+16*F(z+h*d) for d in (1,-1,1j,-1j))-60*F(z))/(12*h*h)/4
s=z.real; y=np.linspace(-40,40,2401); e=np.linspace(-16*np.sqrt(s)-8,16*np.sqrt(s)+8,2401); Y,H=np.meshgrid(y,e,indexing="ij"); W=Y+1j*H; k=1e-4; d1=(Rz(P,z,W+k)-Rz(P,z,W-k))/(2*k)
rhs=(abs(d1**2)**2*g2(abs(Rz(P,z,W))**2)*np.exp(-H**2/(2*s))/np.sqrt(2*np.pi*s)).sum()*(y[1]-y[0])*(e[1]-e[0])
print("(1.3): d_z d_zbar F =",lap," right side =",rhs)
