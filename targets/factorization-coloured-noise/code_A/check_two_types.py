# Curated by Paata Ivanisvili
"""Exact check of identity (3.1) of constructor_A.md in the form with components J = run + next block (class F).
Free regions: A_G = phi_b <prod_{a<=k<b} E_k> if b<N, <prod_{a<=k<=N} E_k> if b=N; empty region: 1."""
import itertools, numpy as np
rng=np.random.default_rng(3); q=3; one=np.ones((q,q))
def mean(fs):
    v=np.ones(q)/q
    for f in fs: v=(v@f)/q
    return v.sum()
def check(N,B,B2):
    E=[np.exp(0.8*rng.normal(size=(q,q))) if k in B else one for k in range(N)]
    F=[np.exp(0.8*rng.normal(size=(q,q))) if k in B2 else one for k in range(N)]
    p=[e.mean() for e in E]; r=[e.mean() for e in F]
    eta=[E[k]/p[k]-1 for k in range(N)]; zet=[F[k]/r[k]-1 for k in range(N)]
    ex=lambda S,T: mean([(eta[k] if k in S else one)*(zet[k] if k in T else one) for k in range(N)])
    def D(a,b):                      # run a..b
        if b<a: return 0.0
        s=0
        for c in itertools.product((1,2,3),repeat=b-a+1):
            S={a+i for i,x in enumerate(c) if x&1}; T={a+i for i,x in enumerate(c) if x&2}
            s+=ex(S,T)-ex(S,())*ex((),T)
        return s
    def DJ(a,b):                     # component J=a..b
        w=np.prod([p[k]*r[k] for k in range(a,b+1)])
        return w*(D(a,b-1)+(D(a,b) if b==N-1 else 0.0))
    def A(e,ph,a,b):
        if b<a: return 1.0
        last=b==N-1
        m=mean([e[k] if a<=k<=b and (last or k<b) else one for k in range(N)])
        return m*(1.0 if last else ph[b])
    T={(a,b):DJ(a,b) for a in range(N) for b in range(a,N)}
    def rec(st):
        s=A(E,p,st,N-1)*A(F,r,st,N-1)
        for a in range(st,N):
            pre=A(E,p,st,a-1)*A(F,r,st,a-1)
            for b in range(a,N): s+=pre*T[a,b]*rec(b+1)
        return s
    return mean([E[k]*F[k] for k in range(N)]),rec(0)
w=0
for N in range(1,8):
    pats=[(set(range(N)),set(range(N)))]
    if N>=5: pats+=[(set(range(N)),{0,1,N-1}),(set(range(N)),{0,N-2,N-1}),({0,1,2},set(range(N)))]
    for B,B2 in pats:
        l,rr=check(N,B,B2); w=max(w,abs(l/rr-1))
print('identity (3.1), two kernel types, 1-dependent environment, N<=7, all presence patterns: largest relative error %.1e'%w)
