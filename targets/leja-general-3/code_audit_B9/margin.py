# Curated by Paata Ivanisvili
# Deterministic margins of the landscape (large N limit): l = B - sum_{c in V} log|1-z/c| on K_0 for all states along the greedy order.
# Reports min over states of  (min of l outside the wells of the current layer) - y   and of (l at wells of later layers) - y, for C2 = 0 (add C2 to the first one).
import numpy as np, sys
def margins(X,al,M,p,D,Rs=1.3):
    lX=np.log(X); r=X**(np.arange(M)-M*1.0); b=np.cos(al/2); t=2*np.arccos(b*np.cos(np.pi*(np.arange(p)+.5)/p)); L1=np.exp(1j*t); S=[rl*L1 for rl in r]; q0=p*lX
    th=np.linspace(al,2*np.pi-al,4001); Z=np.concatenate([rl*np.exp(1j*th) for rl in r]+[-np.linspace(0,Rs,4001)+0j]); mu=np.log(np.maximum(np.abs(Z),r[0])/r[0])/lX; Psi=q0/2*(mu**2+mu)-D*mu
    LP=np.array([[np.log(np.abs(1-Z/c)+1e-300) for c in s] for s in S]); LC=np.array([[[ [np.log(abs(1-c2/c)) if c2!=c else 0. for c2 in s2] for s2 in S] for c in s] for s in S])   # LC[l][i][l2][j]=log|1-c2/c|
    Pi=np.zeros(len(Z)); out=[];wells=[]; beta=np.array([[-D*l+sum(LC[i,:,l,j].sum() for i in range(l)) for j in range(p)] for l in range(M)]); PiC=np.zeros((M,p))
    for l in range(M):
        left=list(range(p)); uS=np.zeros(p)
        while left:
            y=-D*l-max(uS[j] for j in left); k=np.argmin(Psi-Pi); out.append(((Psi-Pi).min()-y,abs(Z[k]),np.angle(Z[k]),l,p-len(left)))
            for l2 in range(l+1,M): wells.append((beta[l2]-PiC[l2]).min()-y)
            j=max(left,key=lambda j: uS[j]); left.remove(j); Pi+=LP[l,j]; PiC+=LC[l,j]; uS+=LC[l,j,l]
    m=min(out); return m,(min(wells) if wells else np.inf),y
if __name__=="__main__":
    for X,al,M,p,D in [(4,1.0,2,8,1.0),(4,.7,2,8,1.0),(8,1.0,3,8,1.0),(8,1.0,3,8,1.5),(6,1.0,3,8,1.0),(2,.5,6,16,1.0),(1.5,1/3,6,36,1.0),(1+36/400,.1,6,400,2.0)]:
        m,w,y=margins(X,al,M,p,D); print("X=%.3g al=%.2f M=%d p=%d D=%.1f: min (Psi-Pi-y) with C2=0: %.2f at |z|=%.3f arg=%.2f, state (%d,|S|=%d);  later wells above y by >= %.2f; final y=%.2f"%(X,al,M,p,D,*m,w,y),flush=True)
