# Curated by Paata Ivanisvili
# Own test of Lemma 8.3 and Proposition 8.2 of zygmund-union-transfer for q = 3, 4, 5, 7.
import itertools, sys
from collections import Counter
def field(p,n):
    Q=p**n
    def mulx(a,poly):                       # a = tuple of n coefficients, multiply by x modulo poly (monic, low coefficients)
        c=a[-1]; b=(0,)+a[:-1]
        return tuple((b[i]-c*poly[i])%p for i in range(n))
    def order_ok(poly):
        a=(1,)+(0,)*(n-1); x=a
        for k in range(1,Q):
            x=mulx(x,poly)
            if x==a: return k==Q-1
        return False
    import random; random.seed(1)
    while True:
        poly=tuple(random.randrange(p) for _ in range(n))
        if poly[0] and order_ok(poly): break
    exp=[]; x=(1,)+(0,)*(n-1)
    for k in range(Q-1): exp.append(x); x=mulx(x,poly)
    log={e:i for i,e in enumerate(exp)}
    return Q,exp,log
def run(p,m):
    q=p**m; n=6*m; Q,exp,log=field(p,n); L=Q-1; zero=(0,)*n
    add=lambda a,b: tuple((x+y)%p for x,y in zip(a,b)); neg=lambda a: tuple(-x%p for x in a)
    mul=lambda a,b: zero if a==zero or b==zero else exp[(log[a]+log[b])%L]
    pw=lambda a,e: zero if a==zero else exp[log[a]*e%L]
    K3=[zero]+[exp[i] for i in range(0,L,L//(q**3-1))]; one=exp[0]
    c0=next(c for c in K3[1:] if pw(c,q*q+q+1)!=one)
    red={neg(add(t,mul(c0,pw(t,L-1)))) for t in K3[1:]}
    b=next(b for b in K3 if b not in red)
    g=next(x for x in exp if add(add(mul(x,x),mul(b,x)),c0)==zero)
    assert g not in set(K3)
    U=[add(u,mul(pw(u,q),g)) for u in K3]; Us=set(U); assert len(Us)==q**3 and all(add(x,y) in Us for x in U[:30] for y in U)
    Fq=set([zero]+[exp[i] for i in range(0,L,L//(q-1))])
    N=L//(q*q-1); assert N==q**4+q*q+1
    if Q<20000:                             # (8.2) directly
        for i in range(L//(q-1)):
            c=exp[i]
            if c in Fq: continue
            assert sum(mul(c,u) in Us for u in U)<=q
    tr=lambda x: add(add(x,pw(x,q*q)),pw(x,q**4))
    AG=sorted({log[u]%N for u in U if u!=zero}); BG=sorted({i for i in range(N) if tr(exp[i])==zero})
    def R(X,mod=None):
        C=Counter(((x-y)%mod if mod else x-y) for x in X for y in X if x!=y); return max(C.values())
    MG=Counter((a-b)%N for a in AG for b in BG); KG=[k for k in range(N) if MG[k]>1]
    print('q=%d N=%d #A=%d #B=%d R(A)=%d R(B)=%d values of M_G=%s #K_G=%d R(K_G)=%d'%(q,N,len(AG),len(BG),R(AG,N),R(BG,N),sorted(set(MG[k] for k in range(N))),len(KG),R(KG,N)))
    h=(N+1)//2; I=[range(0,h),range(h,N)]; KGs=set(KG); tot=len(KG)*(q+1); best=None
    for i in (0,1):
        for j in (0,1):
            A=[a for a in AG if a in I[i]]; B=[b for b in BG if b in I[j]]
            cnt=sum((a-b)%N in KGs for a in A for b in B)
            if best is None or cnt>best[0]: best=(cnt,A,B)
    cnt,A,B=best; assert 4*cnt>=tot
    s=1
    while set(a+s for a in A)&set(B): s+=1
    A=[a+s for a in A]; M=Counter(a-b for a in A for b in B); K1=[k for k in M if k and M[k]>1]; nn=max(len(A),len(B))
    e=sum(M[k]**2 for k in M if 8*M[k]>=q+1)
    print('   integers: n=%d (>= %g) R(A)=%d R(B)=%d R(K_1)=%d  energy %d >= n^2/64=%.1f, max M=%d <= q+1'%(nn,q*q/4,R(A),R(B),R(K1),e,nn*nn/64,max(M.values())))
    assert nn>=q*q/4 and R(A)<=3 and R(B)<=1 and R(K1)<=3 and e>=nn*nn/64 and max(M.values())<=q+1
for p,m in [(3,1),(2,2),(5,1),(7,1)]: run(p,m)
