# Curated by Paata Ivanisvili
# End-to-end check of Theorem 3 / Prop. 11.1 / (1.4): Gauss-Newton for q in Fourier space, then the body, chords by geometry
import numpy as np
def solve(N,p,eps,K=48,MM=256,rho=0.35,verbose=True):
    beta=np.pi*p/N; tb=np.tan(beta); cb2=np.cos(beta)**2
    e=lambda t: N*cb2*(np.tan(beta+t/N)-tb); ep=lambda t: cb2/np.cos(beta+t/N)**2
    kap=tb/N
    th=2*np.pi*np.arange(MM)/MM; k=np.arange(0,K+1)
    C=lambda x: np.cos(np.outer(x,k)); S=lambda x: np.sin(np.outer(x,k[1:]))
    c=np.zeros(2*K+1)        # cos coefs k=0..K, sin coefs k=1..K
    basis=lambda x: np.hstack([C(x),S(x)]); dbasis=lambda x: np.hstack([-S(np.asarray(x))@np.zeros((K,0)) if False else -np.sin(np.outer(x,k))*k, np.cos(np.outer(x,k[1:]))*k[1:]])
    c[K+1]=eps; c[0]=-eps**2*kap/3; c[2]=eps**2*kap/3; c[K+2]+=eps**2/4      # eps sin - (2k/3) eps^2 sin^2 + eps^2/4 sin 2th
    W=np.concatenate([np.exp(-rho*k),np.exp(-rho*k[1:])]); hist=[]
    for it in range(14):
        q=basis(th)@c; y=th-q
        for _ in range(60):
            f=y+basis(y)@c-th; y=y-f/(1+dbasis(y)@c)
            if abs(f).max()<1e-15: break
        E=e(q)-e(th-y); D=E-np.roll(E,-MM//2); hist.append(abs(D).max())
        if abs(D).max()<3e-16: break
        A=ep(q)[:,None]*basis(th)-(ep(th-y)/(1+dbasis(y)@c))[:,None]*basis(y)
        A=A-np.roll(A,-MM//2,axis=0)
        dc=np.linalg.lstsq(A*W,-D,rcond=1e-13)[0]*W
        c=c+dc
    return beta,c,basis,hist,kap
def chords(N,beta,c,basis,nv=400):
    # boundary points x(u)=(1+iR)e^{iu}; intersect lines L_v with the curve by root finding on the curve only (no use of (2.3))
    R=lambda u: np.tan(beta+basis(N*np.asarray(u)/2)@c/N)
    X=lambda u: (1+1j*R(u))*np.exp(1j*u)
    def ell(v):
        pts=[]
        for sg in (1,-1):
            u=v if sg==1 else v-2*np.arctan(np.tan(beta)); u=np.array([u-0.02*sg*0.7])
            u0=u; u1=u+0.01; f=lambda t: (X(t)*np.exp(-1j*v)).real-1
            f0,f1=f(u0),f(u1)
            for _ in range(60):
                if abs(f1-f0).max()==0: break
                u2=u1-f1*(u1-u0)/(f1-f0); u0,f0,u1,f1=u1,f1,u2,f(u2)
                if abs(f1).max()<2e-16: break
            pts.append(X(u1)[0])
        return abs(pts[0]-pts[1])
    return R,X,ell
if __name__=='__main__':
    for (N,p,eps) in ((4,1,0.9),(4,1,0.6),(4,1,0.3),(6,1,0.9),(8,3,0.6),(4,1,0.15)):
        beta,c,basis,hist,kap=solve(N,p,eps)
        R,X,ell=chords(N,beta,c,basis)
        vs=np.linspace(0,2*np.pi,241)[:-1]; per=2*np.pi/N
        L=np.array([ell(v) for v in vs]); L2=np.array([ell(v+per) for v in vs])
        amp=np.sqrt(c[:49]**2+np.concatenate([[0],c[49:]])**2)
        # radial function versus (1.4)
        u=np.linspace(0,2*np.pi,4001); q=basis(N*u/2)@c; phi=u+beta+q/N; rho=1/np.cos(beta+q/N)
        pred=1/np.cos(beta)+eps/N/np.cos(beta)*np.tan(beta)*np.sin(N*(phi-beta)/2)
        z=X(u); dz=np.gradient(z,u); 
        r1=np.sort(abs(z)); diff=abs(R(u)-R(u-per)).max()
        print('N=%d p=%d eps=%.2f  residuals %s'%(N,p,eps,' '.join('%.0e'%h for h in hist)))
        print('    |ell(v+2pi/N)-ell(v)|<=%.1e, variation of ell %.1e; max|R-R(.-per)|=%.3f;  |rho-(1.4)|/eps^2=%.3f;  decay of |c_k| k=10,20,30,40: %s'%(abs(L-L2).max(),L.max()-L.min(),diff,abs(rho-pred).max()/eps**2,' '.join('%.0e'%amp[j] for j in (10,20,30,40))))
