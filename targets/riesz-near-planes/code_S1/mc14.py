# Curated by Paata Ivanisvili
# independent check of the s=14 example: Monte Carlo over x ~ e^{-|x|^2/2} f, exact smoothing P_tau f(x) and x.grad P_tau f(x) by coordinatewise dynamic programming; tau-integral by Gauss quadrature
import numpy as np, sys
from count2 import allstates, Phi, ph, Vnodes
s=14; edges=[0,0.24,0.67,2.3,np.inf]; F=np.load('F_s14.npy'); r=4
lev=[allstates(k,r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]
nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(r))] for a in range(r)] for n in lev[k]]) for k in range(s)]
rng=np.random.default_rng(5); n=int(sys.argv[1])
# sample |x| with half-normal coordinates, accept with prob F(counts)
X=[];W=0;tot=0
E=np.array(edges)
while sum(len(a) for a in X)<n:
    x=np.abs(rng.standard_normal((200000,s))); c=np.stack([((x>=E[a])&(x<E[a+1])).sum(1) for a in range(r)],1)
    key={k:i for k,i in ids[s].items()}; idx=np.array([key[tuple(q)] for q in c.tolist()]); keep=rng.random(len(x))<F[idx]; X.append(x[keep]); W+=keep.sum(); tot+=len(x)
X=np.concatenate(X)[:n]; e=W/tot; print('E_K f / orthant weight (MC) %.5f'%e, 'E|x|^2=%.4f'%(X**2).sum(1).mean())
V,WV=Vnodes(8); own=0;oth=0
def smooth(X,v):
    # returns P_tau f(x) on K and x.grad
    m=len(X); A=np.ones((m,1)); B=np.zeros((m,1))
    for k in range(s):
        x=X[:,k:k+1]; P=np.stack([(1.0 if np.isinf(E[a+1]) else Phi((E[a+1]-x[:,0])/v))-Phi((E[a]-x[:,0])/v) for a in range(r)],1)
        D=np.stack([x[:,0]*(ph((E[a]-x[:,0])/v)-(0 if np.isinf(E[a+1]) else ph((E[a+1]-x[:,0])/v)))/v for a in range(r)],1)
        A2=np.zeros((m,len(lev[k+1])));B2=np.zeros_like(A2)
        for a in range(r):
            np.add.at(A2,(slice(None),nx[k][:,a]),A*P[:,a:a+1]); np.add.at(B2,(slice(None),nx[k][:,a]),B*P[:,a:a+1]+A*D[:,a:a+1])
        A,B=A2,B2
    return A @ F,B @ F
R2=(X**2).sum(1); vals=[]
big=np.abs(rng.standard_normal((400000,s)))
def rho(v):
    c=np.stack([((big*v>=E[a])&(big*v<E[a+1])).sum(1) for a in range(r)],1); return F[np.array([ids[s][tuple(q)] for q in c.tolist()])].mean()
per=np.zeros(len(X)); 
for v,w in zip(V,WV):
    p,g=smooth(X,v); per+=-2*w*g
    if 0.8<v<4.5: oth+=2*w*(R2/v**2*np.exp(-R2/(2*v*v))).mean()*rho(v)/e
print('own=%.4f +- %.4f   other=%.4f   sum=%.4f'%(per.mean(),per.std()/np.sqrt(len(X)),oth,per.mean()+oth))
