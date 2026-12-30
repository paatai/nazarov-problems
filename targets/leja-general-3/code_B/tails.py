# Curated by Paata Ivanisvili
# Are the tails {x_{n+1},...,x_N} of (tau-)Leja sequences equidistributed up to constants? hole = max over balls without tail nodes of (N-n) mu(B); crowd = max over balls of (#tail nodes in B) with (N-n) mu(B) <= 1. mu from the first Ntot nodes.
import numpy as np, sys
def koch(it):
    P=np.array([0,1,0.5-1j*np.sqrt(3)/2],complex); P=np.append(P,P[0])
    for _ in range(it):
        Q=[]
        for a,b in zip(P[:-1],P[1:]): d=(b-a)/3; Q+=[a,a+d,a+d+d*np.exp(1j*np.pi/3),a+2*d]
        Q.append(P[-1]); P=np.array(Q)
    return P
def fill(P,h):
    out=[]
    for a,b in zip(P[:-1],P[1:]): m=max(1,int(np.ceil(abs(b-a)/h))); out.append(a+(b-a)*np.arange(m)/m)
    return np.concatenate(out)
def leja(z,N,tau,rng):
    L=np.zeros(len(z)); idx=np.zeros(N,int); i=0
    for m in range(N):
        if m>0:
            if tau<1: c=np.where(L>=L.max()+np.log(tau))[0]; i=int(rng.choice(c))
            else: i=int(np.argmax(L))
        idx[m]=i; L=L+np.log(np.maximum(np.abs(z-z[i]),1e-300)); L[i]=-np.inf
    return idx
def analyse(z,idx,Ns,Ts):
    X=z[idx]; Ntot=len(X); res={}
    D=np.abs(X[:,None]-X[None,:]).astype(np.float32); order=np.argsort(D,axis=1); Ds=np.take_along_axis(D,order,1)
    for T in Ts:
        hole=0; crowd=0; hav=[]; cav=[]
        for N in Ns:
            tail=np.zeros(Ntot,bool); tail[N-T:N]=True
            tl=tail[order]                              # centres: all nodes, sorted by distance
            first=tl.argmax(1); hav.append((first*T/Ntot).mean()); hole=max(hole,(first*T/Ntot).max())   # mass of the largest empty ball about each centre
            k=max(1,int(Ntot/T)); cnt=tl[:,:k].sum(1); crowd=max(crowd,cnt.max()); cav.append((cnt**1.0).mean())
        res[T]=(hole,np.mean(hav),crowd,np.mean(cav))
    return res
if __name__=="__main__":
    rng=np.random.default_rng(3); Ntot=4096
    sets={'circle':np.exp(2j*np.pi*(np.arange(40000)+.3)/40000),'Koch':fill(koch(6),2e-4),'square':fill(np.array([-1-1j,1-1j,1+1j,-1+1j,-1-1j]),2e-4),'segment':np.cos(np.pi*np.arange(40001)/40000)+0j}
    for nm,z in sets.items():
        z=np.unique(z)
        for tau in (1.0,0.3):
            idx=leja(z,Ntot,tau,rng); Ns=[int(v) for v in np.linspace(1500,4000,26)]; r=analyse(z,idx,Ns,(16,64,256,1024))
            print('%s tau=%.1f (%d points): '%(nm,tau,len(z)),'; '.join('T=%d hole max %.1f mean %.2f, crowd max %d'%(T,a,b,c) for T,(a,b,c,d) in r.items()),flush=True)
