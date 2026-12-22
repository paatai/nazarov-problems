# Curated by Paata Ivanisvili
# Limit model: zeta_0=t, zeta_{k,c/s} (k>=2) standard normal, weight t^2, constraint max_w [2Q_e+QQ(Q_o)] <= eps, Q_k = sqrt2 lam_k zeta_k/t.
# Prints E_mu of the phase average of H_2(X;V) (must be 0) and of H_4(X;V)/K^2 (theory: -> (3/4)(2p^2-4p+1), p = n_e/K).
import numpy as np, sys
from scipy.special import jv, jvp, jn_zeros
j=jn_zeros(0,1)[0]; J1=jv(1,j)
eps=float(sys.argv[1]); nch=int(sys.argv[2]); nsw=int(sys.argv[3]); burn=int(sys.argv[4])
rng=np.random.default_rng(5)
ks=[k for k in range(2,60) if jv(k,j)/J1>(2e-2*eps if k%2==0 else 2e-2*np.sqrt(eps))]
kmax=max(ks); ks=list(range(2,kmax+1))
lam=np.array([jv(k,j)/J1 for k in ks]); dk=np.array([jvp(k,j)/jv(k,j) for k in ks])
nw=8*kmax; om=np.pi*np.arange(nw)/nw
C=np.array([np.cos(k*om) for k in ks]); S=np.array([np.sin(k*om) for k in ks])
even=np.array([k%2==0 for k in ks]); nk=len(ks)
t=np.full(nch,3.0+np.sqrt(sum(1 for k,l in zip(ks,lam) if l>(eps if k%2==0 else np.sqrt(eps)))*2)); z=np.zeros((nk,2,nch))
E=np.zeros((nw,nch)); Qo=np.zeros((nw,nch)); DQ=np.zeros((nw,nch)); QP=np.zeros((nw,nch))   # with t factored out: Q = (.)/t
def cons(E,Qo,DQ,QP,t): return (2*E/t+(Qo*Qo+2*j*Qo*DQ+QP*QP)/(j*t*t)).max(axis=0)
stepz=np.array([min(1.5,eps*4/(np.sqrt(2)*l)) if e else min(1.5,np.sqrt(eps)*4/(np.sqrt(2)*l*k)) for k,l,e in zip(ks,lam,even)])[:,None]*np.ones((nk,2)); stept=1.0
acc=np.zeros((nk,2)); at=0; out=[]
al=2*np.pi*np.arange(16)/16+0.1
CA=np.array([np.cos(k*al) for k in ks]); SA=np.array([np.sin(k*al) for k in ks])
sg=np.array([(-1)**(k//2) if k%2==0 else (-1)**((k-1)//2) for k in ks])*np.sqrt(2)
Ve=1+2*sum(1 for k in ks if k%2==0); Vo=2+2*sum(1 for k in ks if k%2==1)
for sw in range(nsw):
    for i,k in enumerate(ks):
        for c in (0,1):
            d=stepz[i,c]*rng.normal(size=nch); new=z[i,c]+d
            f=(C[i] if c==0 else S[i])[:,None]*(np.sqrt(2)*lam[i]*d)[None,:]
            if even[i]: E2,Q2,D2,P2=E+f,Qo,DQ,QP
            else:
                g=(-k*S[i] if c==0 else k*C[i])[:,None]*(np.sqrt(2)*lam[i]*d)[None,:]
                E2,Q2,D2,P2=E,Qo+f,DQ+dk[i]*f,QP+g
            ok=(np.log(rng.random(nch))<-(new**2-z[i,c]**2)/2)&(cons(E2,Q2,D2,P2,t)<=eps)
            z[i,c]=np.where(ok,new,z[i,c]); acc[i,c]+=ok.mean()
            if even[i]: E=np.where(ok,E2,E)
            else: Qo=np.where(ok,Q2,Qo); DQ=np.where(ok,D2,DQ); QP=np.where(ok,P2,QP)
    for _ in range(3):
        new=t+stept*rng.normal(size=nch); pos=new>0; nn=np.where(pos,new,1.0)
        ok=pos&(np.log(rng.random(nch))<-(nn**2-t**2)/2+2*np.log(nn/t))&(cons(E,Qo,DQ,QP,nn)<=eps)
        t=np.where(ok,nn,t); at+=ok.mean()/3
    if sw<burn and sw%20==19:
        stepz*=np.clip(acc/20/0.4,0.5,2.0); stepz=np.minimum(stepz,3); stept*=np.clip(at/20/0.4,0.5,2); acc[:]=0; at=0
    if sw>=burn and (sw-burn)%4==0:
        A=t[None,:]+sum(sg[i]*(CA[i][:,None]*z[i,0]+SA[i][:,None]*z[i,1]) for i in range(nk) if even[i])
        B=sum(sg[i]*(CA[i][:,None]*z[i,0]+SA[i][:,None]*z[i,1]) for i in range(nk) if not even[i])
        H2=0.5*(A*A+B*B-Ve-Vo)
        H4=3/8*(A**4+B**4)+6/8*A*A*B*B-6*(3/8*(Ve*A*A+Vo*B*B)+1/8*(Ve*B*B+Vo*A*A))+3*(3/8*(Ve**2+Vo**2)+2/8*Ve*Vo)
        out.append([H2.mean(),H4.mean(),(t*t).mean(),(t**4).mean()]+[(z[i]**2).mean() for i in range(nk)])
out=np.array(out); m=out.mean(0); nb=10; b=np.array([x.mean(0) for x in np.array_split(out,nb)]); se=b.std(0,ddof=1)/np.sqrt(nb)
Kid=m[2]
ne=2*sum(1 for k,l in zip(ks,lam) if k%2==0 and l>eps); no=2*sum(1 for k,l in zip(ks,lam) if k%2==1 and l>np.sqrt(eps)); K=ne+no; p=ne/K
print("eps=%.0e kmax=%d n_e=%d n_o=%d K=%d p=%.3f | E t^2=%.2f(%.2f) E t^4/(E t^2)^2=%.3f | E H2=%.3f(%.3f) | E H4/K^2=%.3f(%.3f), E H4/(E t^2)^2=%.3f ; theory %.3f; limit -0.583"%(eps,kmax,ne,no,K,p,m[2],se[2],m[3]/m[2]**2,m[0],se[0],m[1]/K**2,se[1]/K**2,m[1]/m[2]**2,0.75*(2*p*p-4*p+1)))
print("   E z_k^2:"," ".join("%d:%.2f"%(k,m[4+i]) for i,k in enumerate(ks)))
