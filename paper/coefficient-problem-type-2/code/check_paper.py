# Curated by Paata Ivanisvili
# Numerical checks for the paper "The coefficient problem for Banach spaces whose dual has type 2" (not used in the proofs).
import numpy as np, itertools, math
rng=np.random.default_rng(1); ok=True
def test(name,cond):
    global ok; ok=ok and bool(cond); print(('ok   ' if cond else 'FAIL ')+name)
# Lemma 2.1: the final step for all 0<c<=1, 0<b<=1
w=math.inf
for c in np.linspace(.01,1,100):
    for b in np.linspace(1e-4,1,400):
        p=.28*c*c; w=min(w,max(c*b,c*p/math.sqrt(p+b*b)-p)/(c*c/6*math.sqrt(math.pi/2)))
test('Lemma 2.1: min of (lower bound)/(claimed bound) = %.4f >= 1'%w,w>=1)
test('constants: 72(pi/2)^4 = %.2f < 439'%(72*(math.pi/2)**4),72*(math.pi/2)**4<439)
# Section 6.2: Fejer sums
test('Section 6.2: N(2N+1)/(6(N+1)) >= N/4 for N <= 10^4',all(n*(2*n+1)/(6*(n+1))>=n/4-1e-12 for n in range(1,10001)))
# Bang's choice of signs with later errors (scheme of Proposition 4.1)
worst=math.inf
for _ in range(300):
    n=8; A=rng.normal(size=(n,n)); B=A @ A.T; B/=np.linalg.norm(B,2); a=np.sort(rng.random(n))[::-1]*.3**np.arange(n); eta=.5
    r=(1+eta)*a/np.diag(B); z=rng.normal(size=n)*a; half=n//2; tail=np.linalg.norm(r[half:]); D=eta*min(a[:half]*r[:half])/tail
    err={s:(lambda v:v*D/np.linalg.norm(v))(rng.normal(size=n-half)) for s in itertools.product((-1,1),repeat=half)}
    best=None
    for s in itertools.product((-1,1),repeat=n):
        sv=np.array(s); E=np.concatenate([np.zeros(half),err[s[:half]]])
        q=.5*((r*sv) @ B @ (r*sv)-np.sum(np.diag(B)*r*r))+np.sum(r*sv*(z+E))
        if best is None or q>best[0]: best=(q,np.abs(z+B @ (r*sv)+E))
    worst=min(worst,min(best[1]/a))
test('Section 4: signs with errors in the second block, min |z_i+x_i(F)|/a_i = %.3f >= 1'%worst,worst>=1-1e-9)
# Theorem 6
def cube(m): return np.array(list(itertools.product((-1,1),repeat=m)))
def V(F,S,t): return (np.prod((1+S*t)/2,axis=1)[:,None]*F).sum(0)
wa=wb=math.inf
for _ in range(400):
    m=int(rng.integers(2,7)); S=cube(m); idx={tuple(s):k for k,s in enumerate(S)}
    H=rng.normal(size=S.shape)*rng.choice([.02,.1,.4]); flip=np.array([[idx[tuple(s*np.where(np.arange(m)==j,-1,1))] for j in range(m)] for s in S])
    for i in range(m): H[:,i]=(H[:,i]+H[flip[:,i],i])/2
    F=S+H; I=np.array([[np.abs(F[:,i]-F[flip[:,j],i]).max()/2 for j in range(m)] for i in range(m)]); r=(I.sum(1)-1).max()
    placed=[]; x={}
    while len(placed)<m:
        L={l:1+sum(I[l,i]*x[i] for i in placed) for l in range(m) if l not in placed}; l=min(L,key=L.get); x[l]=L[l]; placed.append(l)
    t=np.zeros(m)
    for l in reversed(placed): h=V(F,S,t)[l]; t[l]=(1 if h>=0 else -1)*math.exp(-r)*x[l]
    wa=min(wa,np.abs(V(F,S,t)).min()*math.exp(r))
    G=max(sum(abs(F[k,i]-F[flip[k,j],i]) for i in range(m)) for k in range(len(S)) for j in range(m)); eps=2/G*.98; al=(G/2+1/eps)/2
    u=lambda y:np.where(np.abs(y)<=eps,y*y/(2*eps),np.abs(y)-eps/2).sum(-1); t=rng.uniform(-1,1,m); grid=np.linspace(-1,1,2001)
    for it in range(60):
        old=t.copy()
        for j in range(m):
            t0,t1=t.copy(),t.copy(); t0[j]=0; t1[j]=1; v0=V(F,S,t0); d=V(F,S,t1)-v0; t[j]=grid[np.argmax(u(v0+grid[:,None]*d)-al/2*grid**2)]
        if np.abs(t-old).max()==0: break
    wb=min(wb,np.abs(V(F,S,t)).min()*G/2)
test('Theorem 6(a): min |v_i| e^r = %.4f >= 1'%wa,wa>=1-1e-9)
test('Theorem 6(b): min |v_i| Gamma/2 = %.4f >= 0.97 (eps = 0.98*2/Gamma, grid)'%wb,wb>=.97)
print('all checks passed' if ok else 'FAILED')
