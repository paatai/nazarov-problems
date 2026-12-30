# Curated by Paata Ivanisvili
# heuristic numerics: policy iteration for the smallest function B(P,V)=(P^4+V^2)^{q/2} G(t), t=P/(P^4+V^2)^{1/4}, G(0)=1, B(1,h) <= E B(f,h+F[f]) (m=2,n=1, scale separated cascades)
import numpy as np, sys, time
from scipy.special import hyp2f1
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
seed=int(sys.argv[1]); N=int(sys.argv[2]); q=float(sys.argv[3]); modes=int(sys.argv[4]); iters=int(sys.argv[5]); Jn=int(sys.argv[6]) if len(sys.argv)>6 else 20
rng=np.random.default_rng(seed)
K=N//2-1; ks=np.arange(-K,K+1); L=ks[:,None]-ks[None,:]; ok=np.abs(L)<=K; Li=np.where(ok,L,0)+K
r2=ks[None,:]**2+L**2; A=np.where(ok&(r2>0),ks[:,None]/np.sqrt(np.maximum(r2,1)),0.0)
x=np.arange(N)/N
def hat(f): 
    fh=np.fft.fft(f)/N; return np.concatenate([fh[-K:],fh[:K+1]])
def ihat(c): 
    z=np.zeros(N,complex); z[:K+1]=c[K:]; z[-K:]=c[:K]; return np.fft.ifft(z)*N
def field(f):
    fh=hat(f); Fh=1j*(A*fh[None,:]*fh[Li]).sum(1); return np.real(ihat(Fh)),fh
def fgrad(fh,lam):
    lh=np.conj(hat(lam)); c=1j*((lh[:,None]*A)*fh[Li]).sum(0); return 2*np.real(ihat(np.conj(c)))
a,b=-q/2,0.25-q/2
tn=np.sin(np.linspace(0,np.pi/2,Jn+1)) # nodes, denser near t=1
G=hyp2f1(a,0.5-b,0.5,1-tn**4); G=G/G[0]
def mk(G): 
    s=CubicSpline(tn,G); return s,s.derivative()
def B(f,V,S):
    r=f**4+V**2; t=np.clip(f/r**0.25,0,1); g=S[0](t); gp=S[1](t); R=r**(q/2)
    dt_f=r**-0.25-f*0.25*r**-1.25*4*f**3; dt_V=-0.25*f*r**-1.25*2*V
    return R*g,R*gp*dt_f+(q/2)*r**(q/2-1)*4*f**3*g,R*gp*dt_V+(q/2)*r**(q/2-1)*2*V*g
Phi=np.concatenate([[np.cos(2*np.pi*j*x) for j in range(1,modes+1)],[np.sin(2*np.pi*j*x) for j in range(1,modes+1)]])
def prof(v): 
    th=v @ Phi; e=np.exp(th-th.max()); return e/e.mean()
def J(v,h,S,b0):
    f=prof(v)+1e-9; F,fh=field(f); BB,Bf,BV=B(f,h+F,S)
    nrm=((np.sqrt(f)-1)**2).mean()+1e-3; val=BB.mean()-b0
    gf=(Bf+fgrad(fh,BV))/N; gf=gf/nrm-val/nrm**2*(1-1/np.sqrt(f))/N
    return val/nrm,Phi @ (f*gf-(gf @ f)*f/N)
if __name__=='__main__':
    hs=np.sqrt(np.maximum(1/np.maximum(tn,1e-9)**4-1,0)); 
    pol=[None]*(Jn+1); t0=time.time()
    eye=np.eye(Jn+1); basis=CubicSpline(tn,eye)
    for it in range(iters):
        S=mk(G); mins=[]
        for j in range(1,Jn+1):
            h=hs[j]; b0=(1+h*h)**(q/2)*G[j]; best=(0,None)
            cands=[p for p in [pol[j],pol[j-1] if j>1 else None,pol[j+1] if j<Jn else None] if p is not None]
            for _ in range(2 if it else 5): cands.append(rng.normal(size=2*modes)*rng.choice([0.3,1,2])/np.tile(np.arange(1,modes+1),2))
            for v in cands:
                r=minimize(J,v,args=(h,S,b0),jac=True,method='L-BFGS-B',options=dict(maxiter=120))
                f=prof(r.x); tail=np.abs(hat(f)[:K//2]).max()
                if r.fun<best[0] and tail<2e-3: best=(r.fun,r.x)
            pol[j]=best[1]; mins.append(best[0])
        # evaluate the policy: G_j = sum
        M=np.zeros((Jn+1,Jn+1)); rhs=np.zeros(Jn+1); M[0,0]=1; rhs[0]=1
        for j in range(1,Jn+1):
            M[j,j]=1
            if pol[j] is None: rhs[j]=G[j]; continue
            f=prof(pol[j]); F,_=field(f); V=hs[j]+F; r=f**4+V**2; t=np.clip(f/r**0.25,0,1)
            M[j]-=((r/(1+hs[j]**2))[:,None]**(q/2)*basis(t)).mean(0)
        Gn=np.linalg.solve(M,rhs); 
        ok2=np.all(Gn<=G+1e-3) and np.all(Gn>-1e-3)
        print('it',it,'time',round(time.time()-t0),'min ratios',np.round(mins,4),'\n G',np.round(Gn,4),ok2,flush=True)
        G=np.minimum(Gn,G) if not ok2 else Gn
        np.savez('/tmp/pol_%d.npz'%seed,G=G,pol=np.array([p if p is not None else np.zeros(2*modes) for p in pol]),hs=hs)
