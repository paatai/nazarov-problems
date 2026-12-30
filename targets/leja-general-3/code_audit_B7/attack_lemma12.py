# Curated by Paata Ivanisvili
# Attack on Lemmas 1-3 at the critical separation: clusters with minimal distance exactly rho*eps; are pi, c, G^S >= 0 and G(m,m) >= log 20 ?
import numpy as np
rng=np.random.default_rng(11)
def cluster(n,rho,kind):
    if kind=="hex": 
        P=[a+b*np.exp(1j*np.pi/3) for a in range(-8,9) for b in range(-8,9)]; P=np.array(sorted(P,key=lambda z:abs(z-.01-.02j)))[:n]
    elif kind=="line": P=np.arange(n)+0j
    elif kind=="two scales": P=np.concatenate([np.arange(n//2)+0j,1e4+1j*np.arange(n-n//2)])
    else:
        P=[0j]
        while len(P)<n:
            z=P[rng.integers(len(P))]+(1+rng.exponential(.3))*np.exp(2j*np.pi*rng.random())
            if min(abs(z-q) for q in P)>=1: P.append(z)
        P=np.array(P)
    d=np.abs(P[:,None]-P[None,:]); np.fill_diagonal(d,9e99); return P/d.min()*rho                 # unit = eps
def ext(P,z,scale):                                                                                # lengths in units eps, all divided by "scale" (diam <= 1)
    d=np.abs(P[:,None]-P[None,:]); np.fill_diagonal(d,1.0); k=np.log(scale)-np.log(d); n=len(P); A=np.ones((n+1,n+1)); A[:n,:n]=k; A[n,n]=0
    B=np.vstack([np.log(scale)-np.log(np.abs(P[:,None]-z[None,:])),np.ones(len(z))]); s=np.linalg.solve(A,B); return s[:n],-s[n],k
if __name__=="__main__":
  for rho in [22,10,6,4,3,2.5]:
      r=[9.,9.,9.,9.]
      for kind in ["hex","line","two scales","random","random","random"]:
          for n in [2,3,7,19,40]:
              P=cluster(n,rho,kind); scale=2*np.abs(P[:,None]-P[None,:]).max()+4
              th=np.linspace(0,2*np.pi,73)[:-1]; z=np.concatenate([p+2.0*np.exp(1j*th) for p in P]); z=z[np.min(np.abs(z[:,None]-P[None,:]),axis=1)>=2-1e-9]
              if len(z)==0: continue
              pi,c,k=ext(P,z,scale); r[0]=min(r[0],pi.min()); r[1]=min(r[1],c.min())
              m=n-1; S=P[:-1]; pi2,c2,k2=ext(S,np.append(z,P[m]),scale); G=np.log(scale)-np.log(np.abs(z-P[m]))+c2[:-1]-pi2[:,:-1].T @ (np.log(scale)-np.log(np.abs(S-P[m])))
              r[2]=min(r[2],G.min()); r[3]=min(r[3],np.log(scale)+c2[-1]-pi2[:,-1] @ (np.log(scale)-np.log(np.abs(S-P[m]))))
      print("separation %4.1f eps: min pi=%.4f  min c=%.4f  min G^S=%.4f  min G(m,m)=%.4f (log 20=%.4f, log(rho-2)=%.4f)"%(rho,r[0],r[1],r[2],r[3],np.log(20),np.log(max(rho-2,1e-9))),flush=True)
