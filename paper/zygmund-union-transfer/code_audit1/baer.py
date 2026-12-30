# Curated by Paata Ivanisvili
# Paper audit 1 (zygmund-union-transfer): own check of Lemma 8.3 and Proposition 8.2 for q = 3, 4, 5, 7.
import itertools
from collections import Counter
def field(p,n):
    # returns exp table as tuples, log dict; searches a primitive polynomial by trial
    import random
    random.seed(1)
    order=p**n-1
    def factors(m):
        f=set();d=2
        while d*d<=m:
            while m%d==0: f.add(d); m//=d
            d+=1
        if m>1: f.add(m)
        return f
    while True:
        c=[random.randrange(p) for _ in range(n)]   # x^n = -(c0+c1x+...)
        if c[0]==0: continue
        v=[0]*n; v[0]=1; exp=[]; log={}; ok=True
        for i in range(order):
            t=tuple(v)
            if t in log: ok=False; break
            log[t]=i; exp.append(t)
            top=v[-1]; v=[0]+v[:-1]
            if top: v=[(a-top*b)%p for a,b in zip(v,c)]
        if ok: return exp,log,order
def run(q,p,e):
    n=6*e; exp,log,order=field(p,n); zero=(0,)*n
    add=lambda a,b: tuple((x+y)%p for x,y in zip(a,b))
    neg=lambda a: tuple((-x)%p for x in a)
    mul=lambda a,b: zero if a==zero or b==zero else exp[(log[a]+log[b])%order]
    pw=lambda a,k: zero if a==zero else exp[log[a]*k%order]
    N=q**4+q*q+1
    K3=[zero]+[exp[i*(q**3+1)] for i in range(q**3-1)]
    one=exp[0]
    c0=next(x for x in K3[1:] if pw(x,q*q+q+1)!=one)
    U=None
    for b in K3:
        roots=[x for x in K3 if add(add(mul(x,x),mul(b,x)),c0)==zero]
        if not roots:
            g=next(x for x in exp if add(add(mul(x,x),mul(b,x)),c0)==zero); break
    U=[add(u,mul(pw(u,q),g)) for u in K3]
    Us=set(U); assert len(Us)==q**3
    Fq=[exp[i*(order//(q-1))] for i in range(q-1)]
    # (8.2): dim(U n cU) <= 1, i.e. every c outside F_q is u/v for at most q-1 pairs
    cnt=Counter()
    for u in U[1:]:
        for v in U[1:]: cnt[(log[u]-log[v])%order]+=1
    fq={log[x] for x in Fq}
    assert max(m for c,m in cnt.items() if c not in fq)==q-1
    A=sorted({log[u]%N for u in U[1:]}); assert len(A)==q*q+q+1
    tr=lambda x: add(add(x,pw(x,q*q)),pw(x,q**4))
    B=sorted({i%N for i in range(order) if tr(exp[i])==zero}); assert len(B)==q*q+1
    def R(X,mod=None):
        c=Counter()
        for a in X:
            for b in X:
                if a!=b: c[(a-b)%mod if mod else a-b]+=1
        return max(c.values())
    M=Counter((a-b)%N for a in A for b in B)
    assert set(M.values())=={1,q+1} and len(M)==N
    KG=[g for g,m in M.items() if m==q+1]; assert len(KG)==q*q+q+1
    print('q',q,'N',N,'R(A_G)',R(A,N),'R(B_G)',R(B,N),'#K_G',len(KG),'R(K_G)',R(KG,N))
    # Step 5
    h=(N+1)//2; I=[range(0,h),range(h,N)]; kg=set(KG)
    best=max(((sum((a-b)%N in kg for a in A if a in X for b in B if b in Y)),i,j) for i,X in enumerate(I) for j,Y in enumerate(I))
    X,Y=I[best[1]],I[best[2]]
    a=[x for x in A if x in X]; bb=[x for x in B if x in Y]
    shift=next(s for s in range(0,10*N) if not {x+s for x in a}&set(bb)); a=[x+shift for x in a]
    m=Counter(x-y for x in a for y in bb); nn=max(len(a),len(bb))
    K1=[k for k,v in m.items() if k and v>1]
    S=sum(v*v for v in m.values() if 8*v>=q+1 and v<=q+1)
    print('   integers: n',nn,'>= q^2/4:',4*nn>=q*q,'R(A)',R(a),'R(B)',R(bb),'R(K_1)',R(K1) if len(K1)>1 else 0,'max M',max(m.values()),'sum/n^2 %.3f >= 1/64: %s'%(S/nn**2,64*S>=nn**2),'M(0)',m.get(0,0))
for q,p,e in ((3,3,1),(4,2,2),(5,5,1),(7,7,1)): run(q,p,e)
