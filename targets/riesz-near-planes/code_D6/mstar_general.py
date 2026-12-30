# Curated by Paata Ivanisvili
# Conjecture M* for general mixtures of Gaussians (diagonal covariances, arbitrary centres) in R^n, full matrix C.
# Hill climbing on I[B]/I_abs[B], B=1+kap(1-C), kap=kf*(s-1).
import sys, time, numpy as np, warnings; warnings.filterwarnings("ignore")
n=int(sys.argv[1]); s=float(sys.argv[2]); N=int(sys.argv[3]); seed=int(sys.argv[4]); kf=float(sys.argv[5]); T=float(sys.argv[6])
import maxdensity_test as M
M.rng=np.random.default_rng(seed); rng=M.rng; kap=kf*(s-1)
lt=np.linspace(-14,14,113); taus=np.exp(lt); wt=(lt[1]-lt[0])*taus**(1-(s+3)/2)
def Imat(m,c,S):
    q11=1+1/taus[:,None,None,None]; q12=-1/taus[:,None,None,None]; q22=-q12
    A=S[None,:,None,:]; B=S[None,None,:,:]; a11=1+A*q11; a12=A*q12; a21=B*q12; a22=1+B*q22; det=a11*a22-a12*a21
    cx=c[None,:,None,:]; cy=c[None,None,:,:]; mx=(a22*cx-a12*cy)/det; my=(-a21*cx+a11*cy)/det
    Sd=(a22*A+a12*B)/det                                  # Sxx-Sxy
    ex=-0.5*np.sum((q11*mx+q12*my)*cx+(q12*mx+q22*my)*cy,3)-0.5*np.sum(np.log(det),3)
    w=m[None,:,None]*m[None,None,:]*np.exp(ex)*wt[:,None,None]
    F=np.einsum('tij,tijk,tijl->tkl',w,mx,mx-my); d=np.einsum('tij,tijk->tk',w,Sd); F[:,np.arange(n),np.arange(n)]+=d
    return F                                              # per tau: matrix int x_k R_l
def Cmat(m,c,S):
    v=1+S; e=np.log(m)-0.5*np.sum(np.log(v),1)-0.5*np.sum(c**2/v,1); w=np.exp(e-e.max()); w/=w.sum()
    mu=c/v; C=np.einsum('i,ij,ik->jk',w,mu,mu); C[np.arange(n),np.arange(n)]+=np.sum(w[:,None]*S/v,0); return C,w @ mu
def score(m,c,S,starts):
    f,p=M.maximize(m,c,S,s,starts); t=np.exp(p[-1]); z=p[:-1]
    if not 1e-5<t<1e5: return 9,None
    c1=(c-z)/np.sqrt(t); S1=S/t; m1=m/np.exp(f+0.5*s*np.log(t)); C,mean=Cmat(m1,c1,S1)
    if np.abs(mean).max()>1e-3 or abs(np.trace(C)-s)>1e-3: return 9,None
    F=Imat(m1,c1,S1); B=(1+kap)*np.eye(n)-kap*C; h=np.einsum('kl,tkl->t',B,F); return h.sum()/np.abs(h).sum(),(m1,c1,S1,C,h.sum(),F.sum(0))
best=9; t0=time.time(); runs=0
while time.time()-t0<T:
    runs+=1; m=np.exp(rng.normal(size=N)); c=rng.normal(size=(N,n))*np.exp(rng.normal(size=n)*0.7); S=np.exp(rng.normal(size=(N,n))*2-1)
    f,d=score(m,c,S,5); stall=0
    while stall<60 and time.time()-t0<T:
        h=0.5*np.exp(rng.normal()); r=lambda sh:(rng.random(sh)<0.35)*rng.normal(size=sh)*h
        m2=m*np.exp(r(N)); c2=c+r((N,n))*np.sqrt(S.mean()); S2=S*np.exp(1.5*r((N,n))); g,e=score(m2,c2,S2,3)
        if g<f-1e-6:
            g,e=score(m2,c2,S2,12)
            if g<f-1e-6: m,c,S,f,d=m2,c2,S2,g,e; stall=0; continue
        stall+=1
    if f<best: best,data=f,d
print("n",n,"s",s,"N",N,"kappa %.2f"%kap,"runs",runs,"best ratio %.4f I[B] %.4f"%(best,data[4]),"eig C",np.linalg.eigvalsh(data[3]).round(3).tolist(),"eig sym I",np.linalg.eigvalsh((data[5]+data[5].T)/2).round(3).tolist())
