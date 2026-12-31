# Curated by Paata Ivanisvili
# Hostile audit of N129-C: extremal problem max |p(x)| subject to |p|<=1 on E (E = 2 or 3 intervals in I=[0,1]),
# all gaps of the frequencies <= 2.19 (or <= pi for symmetric lists). Linear programming with a 32-gon for |.|<=1
# (outer approximation: the printed values are upper bounds up to the grid error; factor <= 1/cos(pi/32)=1.0048).
import numpy as np, sys, time
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
K=32; ph=np.exp(1j*2*np.pi*np.arange(K)/K)
def cheb(a,b,N): return (a+b)/2+(b-a)/2*np.cos(np.pi*np.arange(N)/(N-1))
def extremal(lam,E,xs,N=60):
    t=np.concatenate([cheb(a,b,N) for a,b in E]); A=np.exp(1j*np.outer(t,lam)); n=len(lam)
    Q,R=np.linalg.qr(A); B=np.exp(1j*np.outer(xs,lam))@np.linalg.inv(R); s=np.sqrt(len(t)); Q=Q*s; B=B*s
    best=0
    rows=[]
    for f in ph:
        M=np.conj(f)*Q; rows.append(np.hstack([M.real,-M.imag]))
    G=np.vstack(rows); h=np.ones(len(G))
    for b in B:
        c=-np.concatenate([b.real,-b.imag])
        r=linprog(c,A_ub=G,b_ub=h,bounds=[(None,None)]*(2*n),method='highs')
        if r.status==0: best=max(best,-r.fun)
    return best
def randE(k,delta):
    while True:
        ln=rng.dirichlet(np.ones(k))*delta; gp=rng.dirichlet(np.ones(k+1))*(1-delta); E=[];p=0
        for i in range(k):
            p+=gp[i]; E.append((p,p+ln[i])); p+=ln[i]
        if min(ln)>0.01: return E
t0=time.time(); worst={}
T=float(sys.argv[2]) if len(sys.argv)>2 else 120
while time.time()-t0<T:
    n=int(rng.integers(3,7)); mode=rng.integers(0,3); hmax=2.19
    gaps=hmax*(rng.random(n-1) if mode==0 else (rng.random(n-1)<.5)*(1-1e-3)+1e-3 if mode==1 else np.ones(n-1))
    lam=np.concatenate([[0],np.cumsum(gaps)]); lam-=lam.mean()
    k=int(rng.integers(1,4)); delta=float(rng.choice([.15,.3,.5,.7])); E=randE(k,delta)
    if rng.random()<.3:   # E at the right end, far from x=0
        sh=1-E[-1][1]; E=[(a+sh,b+sh) for a,b in E]
    xs=np.unique(np.concatenate([[0,1],np.linspace(0,1,9)]+[np.linspace(E[i][1],E[i+1][0],5) for i in range(len(E)-1)]))
    v=extremal(lam,E,xs); r=v/(np.sqrt(49/60)*(4/delta)**(n-1)); key=(n,delta)
    if r>worst.get(key,(0,))[0]: worst[key]=(r,mode,k,[(round(a,3),round(b,3)) for a,b in E])
print("largest value of  max|p| / [ (49/60)^(1/2) (4|I|/|E|)^(n-1) sup_E|p| ]; Theorem G claims <= n")
for key in sorted(worst): print(key,"%.4f"%worst[key][0],worst[key][1:])
