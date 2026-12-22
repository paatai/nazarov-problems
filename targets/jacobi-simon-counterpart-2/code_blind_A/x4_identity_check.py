# Second exact check of (8.1): substitute (Y,W,V,Q,S,Z) = (tY0,t^2W0,t^3V0,tQ0,t^2S0,t^3Z0) with random rational numbers and compare
# power series in t with rational coefficients up to t^6.  The walk polynomials J_2, J_4, J_6 are produced by enumerating closed walks.
from fractions import Fraction as F
import random, itertools
N=6
def add(*fs): return [sum((f[i] for f in fs),F(0)) for i in range(N+1)]
def mul(f,g):
    r=[F(0)]*(N+1)
    for i,a in enumerate(f):
        if a:
            for j in range(N+1-i): r[i+j]+=a*g[j]
    return r
def sc(c,f): return [F(c)*a for a in f]
def pw(f,n):
    r=[F(1)]+[F(0)]*N
    for _ in range(n): r=mul(r,f)
    return r
def mon(c,k): r=[F(0)]*(N+1); r[k]=F(c); return r
# closed walks of length L on Z, grouped by leftmost visited site 0: multiset of steps -> weight; sites 0,1,2,..; bond b joins b-1 and b
def walks(L):
    cnt={}
    for w in itertools.product((-1,0,1),repeat=L):
        if sum(w): continue
        x=0; pos=[0]
        for a in w: x+=a; pos.append(x)
        m=min(pos); key=[]
        for a,b in zip(pos,pos[1:]):
            a-=m; b-=m
            key.append(('q',a) if a==b else ('p',max(a,b)))
        key=tuple(sorted(key)); cnt[key]=cnt.get(key,0)+1
    return cnt
WK={L:walks(L) for L in (2,4,6)}
print('number of closed walks:',{L:sum(v.values()) for L,v in WK.items()})
def J(L,p,q):
    r=[F(0)]*(N+1)
    for key,c in WK[L].items():
        t=[F(1)]+[F(0)]*N
        for (k,i) in key: t=mul(t,q[i] if k=='q' else p[i])
        r=add(r,sc(c,t))
    return r
def G(Y,W,Q,S):
    T=[(4,1,0,0,0),(-12,0,0,1,0),(F(-1,2),0,2,0,0),(F(4,3),3,0,0,0),(F(1,2),1,2,0,0),(-4,1,0,1,0),(1,0,1,0,1),(3,4,0,0,0),(F(3,2),2,2,0,0),(F(-1,8),0,4,0,0),(F(3,2),0,2,1,0),(-1,1,1,0,1),(12,0,0,2,0),(-1,0,0,0,2),
       (F(-8,5),5,0,0,0),(F(-3,2),3,2,0,0),(F(-11,16),1,4,0,0),(-16,3,0,1,0),(-4,1,2,1,0),(-4,2,1,0,1),(F(11,8),0,3,0,1),(-16,1,0,2,0),(-3,1,0,0,2),(-2,0,1,1,1),(12,4,0,1,0),(6,2,2,1,0),(1,0,4,1,0),(4,3,1,0,1),(5,1,3,0,1),(32,0,0,3,0),(14,0,0,1,2)]
    r=[F(0)]*(N+1)
    for c,a,b,d,e in T: r=add(r,sc(c,mul(mul(pw(Y,a),pw(Q,b)),mul(pw(W,d),pw(S,e)))))
    return r
random.seed(11); bad=0
for trial in range(40):
    c=[F(random.randint(-9,9),random.randint(1,7)) for _ in range(6)]
    Y,W,V,Q,S,Z=mon(c[0],1),mon(c[1],2),mon(c[2],3),mon(c[3],1),mon(c[4],2),mon(c[5],3)
    q=[add(sc(2,S),sc(-1,Q)),Q,add(sc(4,Z),sc(-2,S),sc(-1,Q))]           # q_{n-1},q_n,q_{n+1} at sites 0,1,2
    y=[add(sc(2,W),sc(-1,Y)),Y,add(sc(4,V),sc(-2,W),sc(-1,Y))]           # y_n,y_{n+1},y_{n+2}
    p=[None]+[add(mon(1,0),y[i],sc(F(-1,8),mul(q[i],q[i]))) for i in range(3)]   # bonds 1,2,3; walks of length <=6 reach at most site 3
    q3=q+[None]
    x=add(p[1],mon(-1,0)); lg=[F(0)]*(N+1)
    for k in range(1,N+1): lg=add(lg,sc(F((-1)**(k+1),k),pw(x,k)))
    D=add(sc(F(1,6),J(6,p,q3)),sc(F(-1,2),J(4,p,q3)),sc(-1,J(2,p,q3)),sc(-4,lg),mon(F(5,3),0))
    G0=G(Y,W,Q,S); G1=G(add(sc(4,V),sc(-2,W),sc(-1,Y)),add(sc(2,V),sc(-1,W)),add(sc(4,Z),sc(-2,S),sc(-1,Q)),add(sc(2,Z),sc(-1,S)))
    P=add(sc(F(1,16),pw(add(sc(4,mul(Y,Y)),mul(Q,Q)),3)),sc(32,pw(add(V,sc(F(1,4),mul(Q,S))),2)),sc(8,pw(add(Z,sc(-1,mul(Y,S))),2)),sc(80,pw(mul(Y,W),2)),sc(16,mul(mul(Y,Q),mul(W,S))),sc(12,pw(mul(Q,W),2)),sc(12,pw(mul(Y,S),2)),sc(5,pw(mul(Q,S),2)))
    r=add(D,sc(-1,G0),G1,sc(-1,P)); bad+=any(r)
print('trials with a non-zero coefficient up to t^6:',bad,'of 40')
