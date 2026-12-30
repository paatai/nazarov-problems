# Curated by Paata Ivanisvili
# Hostile audit A of N233: toy model on Z_L (normalized counting measure), L > 2n.
import numpy as np
rng=np.random.default_rng(12345)
def maximizer(g,w,eps,rho=None,iters=20000,tol=1e-13):
    L=len(g); 
    if rho is None: rho=np.median(w)
    psi=np.zeros(L); u=np.zeros(L)
    for it in range(iters):
        phi=np.clip((g+rho*(psi-u))/(w+rho),-1,1)
        F=np.fft.fft(phi+u)/L
        a=np.abs(F); F=np.where(a>eps,F*eps/np.maximum(a,1e-300),F)
        psi_new=np.real(np.fft.ifft(F*L))
        r=phi-psi_new; d=psi_new-psi
        u=u+r; psi=psi_new
        if np.max(np.abs(r))<tol and np.max(np.abs(d))<tol: break
    # psi satisfies the Fourier constraint exactly, phi the box; return an exactly feasible point
    s=max(1.0,np.max(np.abs(psi)))
    return psi/s, it
def J(phi,g,w): return np.mean(phi*g)-0.5*np.mean(phi**2*w)
def Psi(g,w,eps):
    phi,it=maximizer(g,w,eps); return J(phi,g,w),phi
def s_w(h,w):
    # sup_{|D|<=2} (D h - D^2 w/2)
    D=np.clip(h/w,-2,2); return D*h-0.5*D**2*w
if __name__=="__main__":
    worst1=-1e9; worst2=-1e9
    for trial in range(200):
        L=int(rng.integers(15,60)); eps=float(rng.choice([1.0,0.5,0.2,0.1,0.05]))
        g=rng.standard_normal(L)*rng.exponential(2)+rng.normal(); 
        w=1+rng.exponential(1.5,L)*rng.integers(0,2,L)
        h=rng.standard_normal(L)*rng.exponential(1.0)
        w2=w+rng.exponential(1.0,L)*rng.integers(0,2,L)
        P,phi=Psi(g,w,eps); P2,phi2=Psi(g+h,w2,eps)
        rhs=P+np.mean(phi*h)+np.mean(s_w(h,w))
        worst1=max(worst1,P2-rhs)
        # stability with arbitrary w3>=1
        g3=g+rng.standard_normal(L)*rng.exponential(0.5); w3=1+rng.exponential(1.5,L)
        P3,phi3=Psi(g3,w3,eps); D=phi3-phi
        lhs=np.mean(D**2*w); r=np.mean(np.abs(D)*(np.abs(g3-g)+np.abs(w3-w)))
        worst2=max(worst2,lhs-r)
    print("max of LHS-RHS in (5.1):",worst1," in (5.2):",worst2)
