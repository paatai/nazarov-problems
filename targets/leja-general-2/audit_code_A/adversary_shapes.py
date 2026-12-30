# Curated by Paata Ivanisvili
# Adversarial tau-Leja sequences: among the admissible points take the one closest to a target y (pushes |w_m(y)| down).
# Reported: D_n = max_{m<=n} max_{k<m} log(||w_m||/|w_m'(x_k)|), divided by log n.
import numpy as np
rng=np.random.default_rng(3)
def poly(V,closed,N):
    V=np.array(V,complex); S=list(zip(V,np.roll(V,-1))) if closed else list(zip(V[:-1],V[1:])); P=[]
    for p,q in S:
        g=np.concatenate([np.linspace(0,1,N//2),np.logspace(-9,-.4,N//4),1-np.logspace(-9,-.4,N//4)]); P.append(p+(q-p)*g)
    P=np.unique(np.concatenate(P)); d=np.abs(P[:,None][::37]-P[None,::37]).max(); return P/d
shapes={"square":poly([0,1,1+1j,1j],True,1200),"triangle 10deg":poly([0,1,np.exp(1j*np.pi/18)],True,1400),"bent 30deg":poly([1,0,np.exp(1j*np.pi/6)],False,2000),
        "zigzag arc":poly([0,1,.2+.5j,1+1j,0+1.4j],False,1200),"L-shape":poly([0,2,2+1j,1+1j,1+2j,2j],True,900)}
def run(K,n,tau,mode):
    y=K[rng.integers(len(K))]; x=[K[rng.integers(len(K))]]; V=np.log(np.abs(K-x[0])+1e-300); D=[]; LD=np.zeros(0); 
    ld=np.array([0.0])       # log|w_m'(x_k)|
    for m in range(1,n):
        c=np.where(V>=V.max()+np.log(tau))[0]
        k=c[np.argmin(np.abs(K[c]-y))] if mode=="near" else (rng.choice(c) if mode=="rand" else V.argmax())
        z=K[k]; r=np.log(np.abs(np.array(x)-z)); ld=np.concatenate([ld+r,[r.sum()]]); x.append(z); V=V+np.log(np.abs(K-z)+1e-300); D.append(V.max()-ld.min())
    return np.maximum.accumulate(D)
for name,K in shapes.items():
    out=[]
    for tau,mode in [(1.0,"max"),(0.3,"rand"),(0.3,"near"),(0.05,"near")]:
        d=np.max([run(K,400,tau,mode) for _ in range(4)],axis=0); out.append("tau=%.2f %-4s D_100/log=%.2f D_400/log=%.2f"%(tau,mode,d[98]/np.log(100),d[398]/np.log(400)))
    print("%-15s"%name," | ".join(out),flush=True)
