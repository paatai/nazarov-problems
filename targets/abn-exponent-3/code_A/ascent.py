# Curated by Paata Ivanisvili
# gradient ascent of log 1/delta at fixed |S| = |Sigma| = sqrt(T)
import sys, math, numpy as np, time
from hp import solve, ctx
ctx.prec=200
def clean(Q,tol):
    Q=sorted(Q); R=[list(Q[0])]
    for l,r in Q[1:]:
        if l-R[-1][1]<tol: R[-1][1]=max(r,R[-1][1])
        else: R.append([l,r])
    return [(l,r) for l,r in R if r-l>tol]
def norm(Q,m):
    t=sum(r-l for l,r in Q); c=(Q[0][0]+Q[-1][1])/2; return [((l-c)*m/t,(r-c)*m/t) for l,r in Q]
def move(Q,rt,st):
    m=np.mean(rt); R=[]
    for i,(l,r) in enumerate(Q):
        f=lambda w: max(-1.,min(1.5,w/m-1))
        R.append((l-st*f(rt[2*i]),r+st*f(rt[2*i+1])))
    return [(l,r) for l,r in R if r>l]
def run(S,G,T,steps=400,verb=False):
    s=math.sqrt(T); S=norm(S,s); G=norm(G,s); L,rS,rG=solve(S,G); st=0.03*s; hist=[L]
    for k in range(steps):
        S2=norm(clean(move(S,rS,st),1e-3),s); G2=norm(clean(move(G,rG,st),1e-3),s)
        if S2[-1][1]-S2[0][0]>8*s or G2[-1][1]-G2[0][0]>8*s: break
        L2,a,b=solve(S2,G2)
        if L2>L or (len(S2)+len(G2)<len(S)+len(G) and L2>L-0.05): S,G,L,rS,rG=S2,G2,L2,a,b; st=min(st*1.3,0.1*s); hist.append(L)
        else:
            st*=0.4
            if st<1e-6: break
        if verb and k%20==0: print(k,round(L,4),len(S),len(G),round(st,5),flush=True)
        if len(S)==1 and len(G)==1: break
    dev=lambda r: max(r)/min(r)-1
    return S,G,L,dev(rS),dev(rG),k,hist[0]
def rnd(rng,n,s):
    L=rng.dirichlet(np.ones(n))*s; g=rng.exponential(rng.choice([0.02,0.1,0.3]),n)*s; x=0;Q=[]
    for i in range(n): Q.append((x,x+L[i])); x+=L[i]+g[i]
    return Q
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); cnt=int(sys.argv[3]); rng=np.random.default_rng(seed); s=math.sqrt(T)
    L0=solve([(-s/2,s/2)],[(-s/2,s/2)])[0]; t0=time.time()
    for q in range(cnt):
        M,N=rng.integers(1,6,2); S,G,L,a,b,k,Li=run(rnd(rng,M,s),rnd(rng,N,s),T)
        print(f"T={T} start({M},{N}) L={Li:.3f} -> ({len(S)},{len(G)}) L={L:.4f} L0={L0:.4f} dev {a:.1e} {b:.1e} it {k} t {time.time()-t0:.0f}",[(round(l,3),round(r,3)) for l,r in S],[(round(l,3),round(r,3)) for l,r in G],flush=True)
