# Curated by Paata Ivanisvili
# Test of Lemma 3, Steps 3-5, with a NON-Gaussian G and tilted spheres g_b = k a_t k_b (d=3).
# phi(z)=sum c_j sinh(mu p_j.z), p_j real unit vectors close to each other (angles ~ mu^{-1/2}), complex c_j; phi is odd, entire.
import numpy as np
from scipy.optimize import minimize
def logabs(phi): return np.log(np.abs(phi)+1e-300)
def at(t):
    M=np.eye(3,dtype=complex); M[0,0]=M[2,2]=np.cosh(t); M[2,0]=-1j*np.sinh(t); M[0,2]=1j*np.sinh(t); return M
def rotv(w):
    th=np.linalg.norm(w); 
    if th<1e-300: return np.eye(3)
    k=w/th; Kx=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+np.sin(th)*Kx+(1-np.cos(th))*Kx @ Kx
class Phi:
    def __init__(s,mu,P,c,scale): s.mu,s.P,s.c,s.sc=mu,P,c,scale          # values are divided by exp(scale)
    def val(s,Z): e=s.mu*(Z @ s.P.T); return (0.5*(np.exp(e-s.sc)-np.exp(-e-s.sc))) @ s.c
    def der(s,Z,U): e=s.mu*(Z @ s.P.T); return (0.5*(np.exp(e-s.sc)+np.exp(-e-s.sc))*s.mu*(U @ s.P.T)) @ s.c
def logM(phi,t,starts):
    best=None
    for w0 in starts:
        f=lambda w: -logabs(phi.val((rotv(w) @ at(t) @ np.array([1,0,0],complex))[None])[0])
        r=minimize(f,w0,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=4000,maxfev=8000))
        if best is None or r.fun<best.fun: best=r
    return -best.fun,best.x
rng=np.random.default_rng(11)
print("  t      N     b    V(g_b)/(N^{3/2}phi(z0)^2)        -2 int G^2 e^{2ib s} ds        lower-order mean term")
for t,mu in ((0.25,2.0e4),(0.25,2.0e5),(1.0,2.0e4)):
    h=mu**-.5; m=4; P=np.array([[1,0,0]]*m)+h*np.c_[np.zeros(m),rng.uniform(-2.2,2.2,(m,2))]; P/=np.linalg.norm(P,axis=1)[:,None]
    c=np.exp(1j*rng.uniform(0,2*np.pi,m))*rng.uniform(.6,1.,m); phi=Phi(mu,P,c,mu*np.cosh(t))
    st=[h*rng.normal(size=3)*s for s in (.5,1,2,3) for _ in range(10)]
    L0,w0=logM(phi,t,st); dt=1e-3/np.sqrt(mu); L1,_=logM(phi,t+dt,[w0]); N=(L1-L0)/dt; lam=N**-.5
    k=rotv(w0); z0=k @ at(t) @ np.array([1,0,0],complex); p0=phi.val(z0[None])[0]
    sg=np.linspace(-14,14,5601); s=lam*sg; ds=sg[1]-sg[0]
    G=phi.val(np.c_[np.sqrt(1-s*s),s,0*s] @ (k @ at(t)).T)/p0                        # G(sigma)=Phi(sigma,0)
    for b in (0.0,0.6,1.0):
        e=lam*b; kb=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]]); g=k @ at(t) @ kb
        X=np.c_[np.sqrt(1-s*s),s,0*s]; F=phi.der(X @ g.T,np.tile(g[:,2],(len(s),1)))/p0; w=lam*ds/np.sqrt(1-s*s)
        I2=2*np.sum(w*F*F); I1=2*np.sum(w*F); V=I2-I1**2/(2*np.pi)
        pred=-2*np.sum(G*G*np.exp(2j*b*sg))*ds
        print("%.2f %8.0f %.1f   %8.4f%+8.4fi          %8.4f%+8.4fi          %.1e"%(t,N,b,(V/N**1.5).real,(V/N**1.5).imag,pred.real,pred.imag,abs(I1**2/(2*np.pi))/N**1.5))
    print("      non-Gaussian? max |G(s)-exp(-coth t s^2/2)| = %.2f ; bound |G|<=exp(-tanh t s^2/2) violated by %.1e"%(np.max(abs(G-np.exp(-sg**2/2/np.tanh(t)))),np.max(abs(G)-np.exp(-np.tanh(t)*sg**2/2))))
