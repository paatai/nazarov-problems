# Curated by Paata Ivanisvili
# finite model of Lemma 3.3 (paper "II"): u^=0 below -s, |u|<=eps on R_- \ E, E sparse at 0, |E|<=a. sup of ||P_-(u 1_{R_-})|| over ||u||<=1 (up to sqrt(3))
import numpy as np
N=512; h=N**-.5; j=np.arange(N)-N//2; x=j*h; X=N**.5/2; R=X/2
U=np.exp(-2j*np.pi*np.outer(j,j)/N)/N**.5; V=U.conj().T
def sup(E,s,eps):
    e=np.zeros(N,bool); e[E]=True; k=(x>=-s-1e-9); W=V[:,k]           # u = W c, c = u^ on [-s, X)
    rows=np.vstack([W[((x<0)&~e)|(x>R)],np.eye(N)[:,k][x>R]])/eps
    r=np.linalg.qr(np.vstack([rows,np.eye(k.sum())]),mode='r')
    B=U[x<0] @ (W*(x<0)[:,None])
    return np.log10(np.linalg.norm(np.linalg.solve(r.conj().T,B.conj().T),2))
rng=np.random.default_rng(0)
print("X=%.1f; columns: eps=1e-2,1e-4,1e-6"%X)
for n in (2,8,20):
    for s in (.5,2,4,8):
        iv=np.where((x>-.6*X-n*h)&(x<=-.6*X))[0]                       # one interval
        c=np.where((x<-.3*X))[0]; sc=rng.choice(c,n,replace=False)     # scattered points
        print("a=%.2f s=%.1f as=%.2f"%(n*h,s,n*h*s),"interval",[round(sup(iv,s,e),2) for e in (1e-2,1e-4,1e-6)],"scattered",[round(sup(sc,s,e),2) for e in (1e-2,1e-4,1e-6)],flush=True)
