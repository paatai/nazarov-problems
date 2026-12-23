# Curated by Paata Ivanisvili
"""Exact checks of identities in "Uniform quasipolynomial-time trace reconstruction" with random data (confirmations only).
(i) channel coefficients (5.9) and the generating identity (4.14).  (ii) products of features = sums over interleavings with merged gap
parameters (Section 3.5).  (iii) Lemma 3.6 by bipartite matching.  (iv) contour representation (3.19)-(3.22) for m=1,2.  (v) the full identity
(3.29) for m=2 with an actual moment functional fixing a wrong prefix: bent contour, interleavings, link and outer parameters together."""
import itertools, random, cmath, math
from math import comb
random.seed(5)
def c(I,i,p):        # probability that input positions i are retained and have the ranks I
    q=1-p; v=comb(i[0]-1,I[0]-1)
    for a in range(len(I)-1): v*=comb(i[a+1]-i[a]-1,I[a+1]-I[a]-1) if i[a+1]-i[a]-1>=0 and I[a+1]-I[a]-1>=0 else 0
    return v*p**I[-1]*q**(i[-1]-I[-1]) if i[-1]>=I[-1] else 0.
rc=lambda r=1.:complex(random.uniform(-r,r),random.uniform(-r,r))
worst=0.
for n,k in ((5,1),(6,2),(7,3),(7,4),(6,6)):
    p=random.uniform(.1,.95); q=1-p; T=list(itertools.combinations(range(1,n+1),k)); D={i:random.uniform(-2,2) for i in T}
    # coefficients c by brute force over deletion patterns
    for I in random.sample(T,min(4,len(T))):
        for i in random.sample(T,min(4,len(T))):
            s=0.
            for S in itertools.product((0,1),repeat=n):
                kept=[j+1 for j in range(n) if S[j]]
                if len(kept)>=I[-1] and all(kept[I[a]-1]==i[a] for a in range(k)): s+=p**sum(S)*q**(n-sum(S))
            worst=max(worst,abs(s-c(I,i,p)))
    for _ in range(3):
        u=[rc() for _ in range(k)]; Z=[q+p*x for x in u]
        TI={I:sum(c(I,i,p)*D[i] for i in T) for I in T}
        G=sum(TI[I]*u[0]**(I[0]-1)*math.prod([1])*__import__('functools').reduce(lambda a,b:a*b,[u[r]**(I[r]-I[r-1]-1) for r in range(1,k)],1) for I in T)
        F=sum(D[i]*Z[0]**i[0]*__import__('functools').reduce(lambda a,b:a*b,[Z[r]**(i[r]-i[r-1]) for r in range(1,k)],1) for i in T)
        P=1
        for z in Z: P*=z
        worst=max(worst,abs(P*G-p**k*F))
print('(i) coefficients and generating identity, largest error',worst)
# (iii): m copies of a k-tuple, weights prod z^{gaps}, endpoint weight exp(sum_r c_r (j_(r)-d)) with endpoints sorted; monomials reduced by X^2=X
from functools import reduce
def interleavings(m,k):   # all rank functions of m strictly increasing k-tuples onto {1..v}
    N=m*k; out=set()
    for t in itertools.product(range(N),repeat=N):
        if len(set(t))!=max(t)+1: continue
        if all(t[a*k+b]<t[a*k+b+1] for a in range(m) for b in range(k-1)): out.add(t)
    return out
def test(n,m,k,d):
    zs=[[cmath.exp(complex(-random.uniform(.1,1.5),random.uniform(-3,3))) for _ in range(k-1)] for _ in range(m)]
    b=random.uniform(.05,.4); cc=[complex(b,random.uniform(-2,2)) for _ in range(m-1)]+[complex(-m*b-random.uniform(0,1),random.uniform(-2,2))]
    # left side: polynomial in monomials (frozenset of positions)
    L={}
    for tup in itertools.product(itertools.combinations(range(1,n+1),k),repeat=m):
        order=sorted(range(m),key=lambda a:tup[a][-1]); wgt=1
        for a in range(m):
            for h in range(k-1): wgt*=zs[a][h]**(tup[a][h+1]-tup[a][h])
        wgt*=cmath.exp(sum(cc[r]*(tup[order[r]][-1]-d) for r in range(m)))
        S=frozenset(x for t in tup for x in t); L[S]=L.get(S,0)+wgt
    R={}; cnt=0
    for t in interleavings(m,k):
        cnt+=1; v=max(t)+1; order=sorted(range(m),key=lambda a:t[a*k+k-1]); gap=[1+0j]*(v-1); edges=[]
        for a in range(m):
            for h in range(k-1): edges.append((t[a*k+h],t[a*k+h+1],zs[a][h]))
        s=0
        for r in range(m-1):
            s+=cc[r]; x,y=t[order[r]*k+k-1],t[order[r+1]*k+k-1]
            if y>x: edges.append((x,y,cmath.exp(-s)))
        tot=sum(cc)
        for x,y,z in edges:
            for g in range(x,y): gap[g]*=z
        assert all(abs(g)<1 for g in gap)
        # each merged gap: at most one edge of every old tuple and at most one link
        for pos in itertools.combinations(range(1,n+1),v):
            w=cmath.exp(tot*(pos[-1]-d))
            for g in range(v-1): w*=gap[g]**(pos[g+1]-pos[g])
            S=frozenset(pos); R[S]=R.get(S,0)+w
    keys=set(L)|set(R); return max(abs(L.get(S,0)-R.get(S,0))/(1+abs(L.get(S,0))) for S in keys),cnt
for n,m,k,d in ((6,2,1,3),(6,2,2,3),(6,3,1,2),(5,2,3,2),(6,4,1,3),(5,3,2,2)): print('(ii) n,m,k=',n,m,k,'largest relative error, number of interleavings:',test(n,m,k,d),'bound (mk)^(mk)=',(m*k)**(m*k))
# (iv) distinct crossing edges, random connected multigraphs, by bipartite matching
def match(v,E):
    who={}
    def aug(g,seen):
        for e,(x,y) in enumerate(E):
            if min(x,y)<=g<max(x,y) and e not in seen:
                seen.add(e)
                if e not in who or aug(who[e],seen): who[e]=g; return True
        return False
    return all(aug(g,set()) for g in range(v-1))
bad=0
for _ in range(3000):
    v=random.randint(1,9); E=[(random.randrange(i),i) for i in range(1,v)]; perm=list(range(v)); random.shuffle(perm); E=[(perm[x],perm[y]) for x,y in E]+[(random.randrange(v),random.randrange(v)) for _ in range(random.randint(0,3))]
    bad+=not match(v,E)
print('(iii) 3000 random connected multigraphs without assignment:',bad)

import numpy as np
rng=np.random.default_rng(3); rho=1/2.002
gx,gw=np.polynomial.legendre.leggauss(400)
def seg(f,a,b): x=(b-a)/2*gx+(a+b)/2; return (f(x)*gw).sum()*(b-a)/2
# (a) contour identity, integration split at Omega=0 (Gauss-Legendre)
w=0
for _ in range(40):
    sig=rng.uniform(.8,2.5); b=rng.uniform(.02,.3); t=rng.uniform(-1,1,2); l=rng.integers(-3,5,2); B=24/sig
    f1=lambda u:sig/math.sqrt(2*math.pi)*np.exp(sig**2*(-b-rho*abs(u+t[0])+1j*u)**2/2+(-b-rho*abs(u+t[0])+1j*u+1j*t[0])*l[0])*(1+1j*rho*np.sign(u+t[0]))
    v=seg(f1,-B,-t[0])+seg(f1,-t[0],B); w=max(w,abs(v-math.exp(-l[0]**2/2/sig**2)*cmath.exp(1j*t[0]*l[0])))
    def inner(u1):
        s=u1+t[0]+t[1]; f=lambda u2:np.exp(sig**2*((-2*b-rho*abs(u2+s)+1j*u2)**2)/2+(-2*b-rho*abs(u2+s)+1j*u2+1j*t[1])*l[1])*(1+1j*rho*np.sign(u2+s))
        return seg(f,-B,min(max(-s,-B),B))+seg(f,min(max(-s,-B),B),B)
    xs=B*gx; I=sum(wg*B*np.exp(sig**2*(b+1j*x)**2/2+(b+1j*x+1j*t[0])*l[0])*inner(x) for x,wg in zip(xs,gw))*(sig/math.sqrt(2*math.pi))**2
    w=max(w,abs(I-np.prod([math.exp(-l[r]**2/2/sig**2)*cmath.exp(1j*t[r]*l[r]) for r in range(2)])))
print('(iv) contour identity, m=1 and m=2, 40 random cases: largest error',w)
rng=np.random.default_rng(11); gx,gw=np.polynomial.legendre.leggauss(220)
def run(n,d,k,sig,b,t1,t2,a,th):
    x=rng.integers(0,2,n); ys=[y for y in itertools.product((0,1),repeat=n) if list(y[:d-1])==list(x[:d-1]) and y[d-1]==1-x[d-1]]
    wts=rng.dirichlet(np.ones(len(ys))); Y=np.array(ys); D={}
    for S in range(1,1<<n):
        A=[i for i in range(n) if S>>i&1]; D[S]=float((wts*np.all(Y[:,A]==1,axis=1)).sum())-float(all(x[A]==1))
    W=lambda l:math.exp(-l*l/2/sig**2); z=complex(math.exp(-a)*math.cos(th),math.exp(-a)*math.sin(th))
    tup=list(itertools.combinations(range(1,n+1),k)); mask=lambda T:sum(1<<(i-1) for i in T)
    # direct: Delta of the product, factor 1 with z, t1; factor 2 conjugated: conj(z), -t2
    lhs=0
    for T1 in tup:
        for T2 in tup:
            w=W(T1[-1]-d)*W(T2[-1]-d)*np.exp(1j*t1*(T1[-1]-d)-1j*t2*(T2[-1]-d))*(z**(T1[-1]-T1[0]) if k==2 else 1)*(np.conj(z)**(T2[-1]-T2[0]) if k==2 else 1)
            lhs+=w*D[mask(set(T1)|set(T2))]
    # right side: interleavings = rank patterns of (T1,T2)
    pats={}
    for T1 in tup:
        for T2 in tup:
            pos=sorted(set(T1)|set(T2)); pats.setdefault(tuple(pos.index(i) for i in T1+T2),None)
    B=22/sig; rhs=0
    for pat in pats:
        r1,r2=pat[:k],pat[k:]; v=max(pat)+1
        # sorted endpoints: copy order and signed frequencies
        if r1[-1]<=r2[-1]: e1,e2,fa,fb=r1[-1],r2[-1],t1,-t2
        else: e1,e2,fa,fb=r2[-1],r1[-1],-t2,t1
        edges=([(r1[0],r1[1],z)] if k==2 else [])+([(r2[0],r2[1],np.conj(z))] if k==2 else [])
        poss=[p for p in itertools.combinations(range(1,n+1),v) if p[-1]>=d]
        def S(u1,u2):
            Om=u1+u2+fa+fb; sp=b+rho*np.abs(Om); link=np.exp(-(b+1j*(u1+fa))); out=0
            for p in poss:
                m=D[mask(p)]
                if m==0: continue
                wt=np.exp((-sp+1j*Om)*(p[-1]-d)); ln=p[e2]-p[e1]; wt=wt*link**ln
                for (q1,q2,zz) in edges: wt=wt*zz**(p[q2]-p[q1])
                out=out+m*wt
            return out
        def dens(u1,u2):
            Om=u1+u2+fa+fb; v1=b+1j*u1; v2=-2*b-rho*np.abs(Om)+1j*u2
            return (sig/math.sqrt(2*math.pi))**2*np.exp(sig**2*(v1**2+v2**2)/2)*(1+1j*rho*np.sign(Om))
        tot=0
        for u1,w1 in zip(B*gx,gw):
            c=-(u1+fa+fb); c=min(max(c,-B),B)
            for lo,hi in ((-B,c),(c,B)):
                if hi-lo<1e-14: continue
                u2=(hi-lo)/2*gx+(hi+lo)/2; tot+=w1*B*(hi-lo)/2*(gw*S(u1,u2)*dens(u1,u2)).sum()
        rhs+=tot
    return lhs,rhs
for (n,d,k) in ((5,2,1),(4,1,2),(5,2,2),(5,3,2)):
    sig=rng.uniform(1.,2.); b=rng.uniform(.05,.3); t1=rng.uniform(-1,1); t2=t1-rng.uniform(-b,b); a=rng.uniform(.2,1.); th=rng.uniform(-2,2)
    L,R=run(n,d,k,sig,b,t1,t2,a,th); print(f'(v) n={n} d={d} k={k}: direct {L:.10f}, contour/interleavings {R:.10f}, difference {abs(L-R):.1e}')
