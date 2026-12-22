# Curated by Paata Ivanisvili
# Certificate for Proposition 2 of constructor_A2.md: the m-copy edge-vertex entropy is positive along an explicit curve of
# m-tuples of proper k-colourings that joins m equal copies to m independent copies.
#   usage: python3 entropy_curve.py            (needs mpmath; about ten seconds)
# States: x in [k]^m; weight w_s(x)=s^{D(x)}, D(x)=number of pairs i<j with x_i != x_j; edge law nu_s(x,x') = w_s(x)w_s(x')K(x,x')/Z(s),
# K(x,x')=prod_i 1{x_i != x'_i}; vertex law mu_s = marginal of nu_s; F(s) = (d/2)H(nu_s) - (d-1)H(mu_s).
# All counts are exact integers. F is evaluated with interval arithmetic for s=exp(-u), 0<=u<=U0, on subintervals found by
# bisection, and with explicit monotone bounds on (0,exp(-U0)]. Claim checked: F(s) >= (one-copy margin)/2 for all s in (0,1].
import itertools
from mpmath import iv, mpf
iv.prec=80
def types(k,m):
    X=list(itertools.product(range(k),repeat=m)); lab={}; n=[]; D=[]
    def key(x): return tuple(sorted(x.count(a) for a in set(x)))
    idx=[]
    for x in X:
        t=key(x)
        if t not in lab: lab[t]=len(n); n.append(0); D.append(sum(x[i]!=x[j] for i in range(m) for j in range(i)))
        n[lab[t]]+=1; idx.append(lab[t])
    T=len(n); N=[[0]*T for _ in range(T)]
    rep=[next(x for x,i in zip(X,idx) if i==t) for t in range(T)]
    for t in range(T):                                              # number of allowed x' of each type for a fixed x of type t
        c=[0]*T
        for x,i in zip(X,idx):
            if all(a!=b for a,b in zip(rep[t],x)): c[i]+=1
        for i in range(T): N[t][i]=n[t]*c[i]
    assert all(N[i][j]==N[j][i] for i in range(T) for j in range(T))
    return n,D,N
def eta(p):                                                         # -p log p for an interval p in [0,1]
    lo,hi=max(mpf(p.a),mpf(0)),mpf(p.b); e=iv.mpf(1)/iv.e
    f=lambda x: iv.mpf(0) if x==0 else -iv.mpf(x)*iv.log(iv.mpf(x))
    vals=[f(lo),f(hi)]; top=max(mpf(v.b) for v in vals)
    if lo<mpf(e.b) and hi>mpf(e.a): top=max(top,mpf(e.b))
    return iv.mpf([min(mpf(v.a) for v in vals),top])
def F(d,n,D,N,s):                                                   # s: interval in (0,1]
    T=len(n); logs=iv.log(s); Z=sum((iv.mpf(N[i][j])*s**(D[i]+D[j]) for i in range(T) for j in range(T)),iv.mpf(0))
    mu=[sum((iv.mpf(N[i][j])*s**(D[i]+D[j]) for j in range(T)),iv.mpf(0))/Z for i in range(T)]
    mu=[iv.mpf([max(mpf(0),m.a),min(mpf(1),m.b)]) for m in mu]
    Hmu=sum((eta(mu[i])+mu[i]*iv.log(iv.mpf(n[i])) for i in range(T)),iv.mpf(0))
    Elogw=sum((mu[i]*D[i] for i in range(T)),iv.mpf(0))*logs
    return iv.mpf(d)/2*(iv.log(Z)-2*Elogw)-(d-1)*Hmu
def tail(d,n,D,N,s0):                                               # lower bound of F on (0,s0]
    T=len(n); assert D[0]==0
    q=[iv.mpf(0)]+[sum((iv.mpf(N[i][j])*s0**(D[i]+D[j]) for j in range(T)),iv.mpf(0))/N[0][0] for i in range(1,T)]
    Q=sum(q[1:],iv.mpf(0)); assert Q.b<0.3
    # H(mu) <= log n_0 + Q + sum_{i>0} (eta(q_i)+q_i log n_i); eta is increasing on [0,1/e]; -2 E log w >= 0; Z >= N_00
    Hmax=iv.log(iv.mpf(n[0]))+Q+sum((eta(iv.mpf([0,q[i].b]))+q[i]*iv.log(iv.mpf(n[i])) for i in range(1,T)),iv.mpf(0))
    return iv.mpf(d)/2*iv.log(iv.mpf(N[0][0]))-(d-1)*Hmax
U0=14                                                               # s=exp(-u), 0<=u<=U0; the rest by the function tail
def positive(d,n,D,N,a,b,target,depth=0):
    """True if F(exp(-u)) >= target for all u in [a,b] is verified, by bisection"""
    s=iv.exp(-iv.mpf([a,b]))
    if F(d,n,D,N,s).a>=target: return 1       # target is a number >= half the one-copy margin
    if depth>=30: return 0
    m=(a+b)/2; r1=positive(d,n,D,N,a,m,target,depth+1)
    if not r1: return 0
    r2=positive(d,n,D,N,m,b,target,depth+1)
    return r1+r2 if r2 else 0
print("Curated by Paata Ivanisvili")
ok=True
for (d,k) in [(5,3),(8,4),(9,4),(11,5),(12,5),(13,5)]:
    single=iv.log(iv.mpf(k))+iv.mpf(d)/2*iv.log(1-iv.mpf(1)/k); target=iv.mpf(single.b)/2      # upper bound of half the margin
    for m in (2,3):
        n,D,N=types(k,m); pieces=positive(d,n,D,N,mpf(0),mpf(U0),target.b); t=tail(d,n,D,N,iv.exp(-iv.mpf(U0)))
        good=pieces>0 and t.a>=target.b; ok&=good
        print("d=%d k=%d m=%d: F(s) >= %.4f for all s in (0,1]: %s   (%d subintervals, tail bound %.4f, one copy %.4f)"%(d,k,m,float(target.b),good,pieces,float(t.a),float(single.a)),flush=True)
print("RESULT:", "verified" if ok else "NOT verified")
