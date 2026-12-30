# Curated by Paata Ivanisvili
# Tests of Theorems 1.3, 1.4, 1.5 for few frequencies (paper turan-constant-four-sets)
import sys; sys.path.insert(0,'/tmp/py')
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(11)
def sup_ratio(fr,tE,xs,K=16,poly=False):      # max |p(x)|, x in xs, subject to |p|<=1 on the grid tE (polygon with K sides)
    f=(lambda t:np.array([(2*t-1)**j for j in fr]).T.astype(complex)) if poly else (lambda t:np.exp(1j*np.outer(t-.5,fr)))
    A=f(tE); B=f(xs); ph=np.exp(-2j*np.pi*np.arange(K)/K); best=0
    M=np.vstack([np.hstack([(u*A).real,-(u*A).imag]) for u in ph])
    for b in B:
        r=linprog(-np.hstack([b.real,-b.imag]),A_ub=M,b_ub=np.ones(len(M)),bounds=[(None,None)]*(2*len(fr)),method='highs')
        if r.status==0: best=max(best,-r.fun)
        elif r.status==3: return np.inf
    return best
print('Theorem 1.4: |I|=1, |E|=3/4 or 0.9, two intervals; largest log(ratio)/(n-1) and the bound')
for n in (2,3,4,5):
    for e in (.75,.9):
        best=(-1,); uns=0
        for it in range(60):
            a,g=sorted(rng.uniform(0,1-e,2)); g=g-a          # empty part a at the left end, gap g, rest at the right end
            if it%3==0: a=0.; g=1-e
            c=rng.uniform(0,e-.02)+.01; t=np.concatenate([np.linspace(a,a+c,24),np.linspace(a+c+g,a+e+g,24)])
            S=10**rng.uniform(-1,1.7); fr=np.sort(rng.uniform(0,S,n)) if it%2 else np.arange(n)*S/n
            xs=np.unique(np.concatenate([[0.,1.],np.linspace(a+c,a+c+g,5)[1:-1]]))
            R=sup_ratio(fr,t,xs)
            if R==0: uns+=1; continue      # the solver gave up (nearly dependent exponentials)
            best=max(best,(np.log(R)/(n-1),round(a,3),round(c,3),round(g,3),round(S,2)))
        print(n,e,'found',tuple(float(x) for x in best),'unsolved',uns,'bound',round((np.log(n**2)+(n-1)*np.log(3.65/e))/(n-1),3))

# Theorem 1.3, geometric mean form: D = log max|p| - mean of log|p| over the worst set of measure d (a sublevel set)
print('Theorem 1.3: largest D/m for widely spread frequencies, S/m = 300, and log(2/d), beta(d)')
def beta(d,n=20000):
    v=(np.arange(n)+.5)/n*d; return np.mean(-np.log(np.sin(np.pi*v/2)))
t=(np.arange(60001)+.5)/60001
def D(fr,c,d):
    a=np.abs(np.exp(1j*np.outer(t,fr)) @ c); a=np.sort(a); k=int(d*len(a)); return np.log(a[-1])-np.mean(np.log(a[:k]+1e-300)), np.log(a[-1]/a[k-1])
for m in (1,2,3,4):
    for d in (.05,.3,.8):
        best=(-1,-1)
        for st in range(6):
            S=300*m; fr=np.concatenate([[0],np.sort(rng.uniform(0,S,m-1)),[S]]) if st%2 else np.arange(m+1)*300.; c=rng.normal(size=m+1)+1j*rng.normal(size=m+1); sg=.5; v=D(fr,c,d)
            for it in range(120):
                c2=c*np.exp(sg*(rng.normal(size=m+1)+1j*rng.normal(size=m+1))); f2=fr.copy()
                if m>1 and st%2: f2[1:-1]=np.sort(np.clip(fr[1:-1]+sg*30*rng.normal(size=m-1),1,S-1))
                w=D(f2,c2,d)
                if w[0]>v[0]: v,c,fr=w,c2,f2
                else: sg=max(.96*sg,1e-3)
            best=max(best,v)
        print(f'm={m} d={d}: D/m={best[0]/m:.4f} (sup form {best[1]/m:.4f}); beta={beta(d):.4f} log(2/d)={np.log(2/d):.4f} log cot={np.log(1/np.tan(np.pi*d/4)):.4f}')
# Theorem 1.5: Gram matrices
print('Theorem 1.5: largest quotient K_Lambda(0;E) / (sqrt(2) K_pol,W(0;E)) over random sets and lists')
xg,wg=np.polynomial.legendre.leggauss(40)
def quad(iv): 
    T=np.concatenate([(b-a)/2*xg+(a+b)/2 for a,b in iv]); W=np.concatenate([(b-a)/2*wg for a,b in iv]); return T,W
worst=0; skipped=0
for it in range(4000):
    n=rng.integers(1,6); k=rng.integers(1,4); q=np.sort(rng.uniform(0,1,2*k)); iv=[(q[2*i],q[2*i+1]) for i in range(k)]
    if min(b-a for a,b in iv)<.02: continue
    fr=np.sort(rng.uniform(0,10**rng.uniform(0,1.8),n)); T,W=quad(iv); F=np.exp(1j*np.outer(T,fr)); G=F.conj().T @ (W[:,None]*F)
    if np.linalg.cond(G)>1e10: skipped+=1; continue
    Gi=np.linalg.inv(G); K=lambda y: np.sqrt(np.einsum('ij,jk,ik->i',np.exp(1j*np.outer(y,fr)),Gi,np.exp(-1j*np.outer(y,fr))).real)
    gaps=[(iv[i][1],iv[i+1][0]) for i in range(k-1)]; Y=np.concatenate([np.linspace(a,b,60) for a,b in gaps]) if gaps else np.zeros(0)
    KY=K(Y) if len(Y) else np.zeros(0)
    Wt=np.array([max(1.,KY[Y>=x].max() if (Y>=x).any() else 1.) for x in T])      # smallest nonincreasing majorant >= 1
    P=np.array([np.polynomial.legendre.Legendre.basis(j)(2*T-1) for j in range(n)]).T; Q=P.T @ ((W/Wt**2)[:,None]*P); v0=np.array([(-1.)**j for j in range(n)])
    worst=max(worst,K(np.array([0.]))[0]/(np.sqrt(2)*np.sqrt(v0 @ np.linalg.solve(Q,v0))))
print('largest quotient',worst,'skipped (ill conditioned)',skipped)
