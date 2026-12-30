# Curated by Paata Ivanisvili
# Tests for the paper audit of nodal-four-arms (evidence only).
import numpy as np, itertools, math
from scipy.special import jv, lpmv, gammaln, eval_legendre
rng=np.random.default_rng(1)
# (1) Lemma 4.1: exact expectation over all sign vectors for random multigraphs and random laws Q; colouring identity.
def clusters(nv,edges,s):
    p=list(range(nv))
    def f(a):
        while p[a]!=a: a=p[a]
        return a
    for (a,b),t in zip(edges,s):
        if t==-1: p[f(a)]=f(b)
    return [f(a) for a in range(nv)]
worst=0; bad=0
for trial in range(400):
    nv=rng.integers(2,7); l=int(rng.integers(1,9)); k=int(rng.integers(0,nv+1)); edges=[tuple(rng.integers(0,nv,2)) for _ in range(l)]; term=list(rng.choice(nv,k,replace=False))
    S=list(itertools.product((-1,1),repeat=l)); X=[]
    for s in S:
        c=clusters(nv,edges,s); T={c[t] for t in term}; b=[len({c[a],c[bb]}&T) for a,bb in edges]; X.append(sum(x*y for x,y in zip(s,b)))
        tl=list(T); m=0
        for col in itertools.product((0,1),repeat=len(tl)):
            red={x for x,y in zip(tl,col) if y}; m+=sum(x for x,(a,bb) in zip(s,edges) if {c[a],c[bb]}&red)/2**len(tl)
        allD=sum(x for x,(a,bb) in zip(s,edges) if {c[a],c[bb]}&T); bad+=abs(4*m-allD-X[-1])>1e-9
    X=np.array(X,float)
    for beta in (0,.2,.6,1.5,5):
        q=np.exp(beta*X); q/=q.sum(); D=np.sum(q*np.log(np.maximum(q,1e-300)*len(S)))     # tilt that makes the sum large
        worst=max(worst,abs(q @ X)/(5*math.sqrt(2*l*((k+1)*math.log(2)+D))))
print(f"(1) Lemma 4.1: largest quotient left/right {worst:.3f} (<=1), colouring identity violated {bad} times")
# (2) Lemma 9.2: c_k(r) s(r) for s(r)>=2max(|k|,1), |k|<=n/8, and (b) for r<=n/6. Normalized recursion: q_n^k = sqrt((n-k)!/(n+k)!) P_n^k.
def qnk(n,x):
    y=np.sqrt(1-x*x); out=np.zeros((n+1,len(x))); d=np.ones_like(x)
    for k in range(0,n+1):
        if k>0: d=d*y*math.sqrt((2*k-1)/(2*k))
        a,b=np.zeros_like(x),d.copy()                      # q_{k-1}^k=0, q_k^k
        for m in range(k+1,n+1): a,b=b,((2*m-1)*x*b-math.sqrt((m-1)**2-k*k)*a)/math.sqrt(m*m-k*k)
        out[k]=b
    return out
m1=0; m2=-np.inf
for n in (8,16,40,120,300):
    r=np.linspace(.05,math.pi*n-.05,1500); s=n*np.sin(r/n); tot=qnk(n,np.cos(r/n))**2
    assert abs(tot[0]+2*tot[1:].sum(0)-1).max()<1e-9
    for k in range(0,n//8+1):
        I=s>=2*max(k,1); m1=max(m1,(tot[k][I]*s[I]).max())
    J=r<=n/6; T=2*np.cumsum(tot[::-1],0)[::-1]
    for K in range(2,n):
        tail=T[K+1][J]; ok=tail>1e-250; m2=max(m2,(np.log(tail[ok])-(4*r[J][ok]-2*K)).max() if ok.any() else m2)
print(f"(2) Lemma 9.2: max c_k(r)s(r) = {m1:.3f}; (b) max of log(tail)-(4r-2K) = {m2:.2f} (<=0)")
# (3) Lemma 2.3 for F: smallest eigenvalue of the 6x6 matrix (a) and the 8x8 matrix (c), by the spectral measure (circle).
z=np.linspace(0,2*np.pi,4001)[:-1]; o1,o2=np.cos(z),np.sin(z); t=np.linspace(0,1,401); w=np.ones(401); w[1:-1:2]=4; w[2:-1:2]=2; w/=1200
def gram(fs): M=np.array(fs); return (M @ M.conj().T/len(z)).real
la=[];lc=[]
for h in (0,.01,.1,.3,.6,1.):
    e=np.exp(1j*h*np.outer(t,o1)); I=lambda f:(w[:,None]*f[:,None]*e).sum(0)
    l4=I(np.ones(401))*(1j*o1)*(1j*o1); l5=I(np.ones(401))*(1j*o1)*(1j*o2); l6=-.5*I(t*(1-t))*(1j*o1)**3
    la.append(np.linalg.eigvalsh(gram([np.ones_like(z)+0j,1j*o1,1j*o2,l4,l5,l6]))[0])
    kk=.5*(1-t)**2-.5*(1-t)**3; r1=I(1-t)*(1j*o1)**3; r2=I(1-t)*(1j*o1)**2*(1j*o2); ell=I(kk)*(1j*o1)**4
    lc.append(np.linalg.eigvalsh(gram([np.ones_like(z)+0j,1j*o1,1j*o2,-.5*(o1**2-o2**2)+0j,-o1*o2+0j,r1,r2,ell]))[0])
print("(3) smallest eigenvalues for h=0,.01,.1,.3,.6,1: (a)",[f"{x:.2e}" for x in la],"(c)",[f"{x:.2e}" for x in lc])
print("    integral of k(t):",round(float((w*(.5*(1-t)**2-.5*(1-t)**3)).sum()),6),"= 1/24 =",round(1/24,6))
