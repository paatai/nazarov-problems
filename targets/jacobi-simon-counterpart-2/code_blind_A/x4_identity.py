# A = x^4, all J.  Exact identity  D_n = G(n) - G(n+1) + P6(n) + (terms of weight >= 7)
# y_n = p_n - 1 + q_{n-1}^2/8.  At index n:  Y=y_{n+1}, W=(y_n+y_{n+1})/2, V=(y_n+2y_{n+1}+y_{n+2})/4,
#                                           Q=q_n,     S=(q_{n-1}+q_n)/2, Z=(q_{n-1}+2q_n+q_{n+1})/4.   weights: Y,Q 1; W,S 2; V,Z 3
from sympy import QQ, Rational
from sympy.polys.rings import ring
from sympy.polys.matrices import DomainMatrix
R,Y,Q,W,S,V,Z=ring('Y,Q,W,S,V,Z',QQ)
wt=(1,1,2,2,3,3)
weight=lambda m: sum(a*b for a,b in zip(m,wt))
trunc=lambda f,k: R.from_dict({m:c for m,c in f.items() if weight(m)<=k})
part=lambda f,k: R.from_dict({m:c for m,c in f.items() if weight(m)==k})
mul=lambda f,g,k: trunc(f*g,k)
def powt(f,n,k):
    r=R(1)
    for _ in range(n): r=mul(r,f,k)
    return r
def M(K,*fs):
    r=R(1)
    for f in fs: r=mul(r,f,K)
    return r
def density(K):
    q0,q1,q2=2*S-Q,Q,4*Z-2*S-Q
    e=QQ(1,8)
    p1=1+2*W-Y-e*q0**2; p2=1+Y-e*q1**2; p3=1+4*V-2*W-Y-e*q2**2
    u1,u2,u3=(trunc(p**2,K) for p in (p1,p2,p3))
    h2=lambda *z: sum((mul(z[i],z[j],K) for i in range(len(z)) for j in range(i,len(z))),R(0))
    h4=lambda a,b: sum((mul(powt(a,i,K),powt(b,4-i,K),K) for i in range(5)),R(0))
    J6=2*M(K,u1,u1,u1)+6*M(K,u1,u1,u2)+6*M(K,u1,u2,u2)+6*M(K,u1,u2,u3)+3*M(K,u1,u1,h2(q0,q0,q1,q1))+6*M(K,u1,u2,h2(q0,q1,q1,q2))+6*M(K,u1,h4(q0,q1))+powt(q0,6,K)
    J4=2*M(K,u1,u1)+4*M(K,u1,u2)+4*M(K,u1,h2(q0,q1))+powt(q0,4,K)
    J2=2*u1+powt(q0,2,K)
    lg=sum((QQ((-1)**(k+1),k)*powt(p1-1,k,K) for k in range(1,K+1)),R(0))      # log p1
    return trunc(QQ(1,6)*J6-QQ(1,2)*J4-J2-4*lg+QQ(5,3),K)
def shift(f,K):
    r=R(0)
    for m,c in f.items():
        assert m[4]==m[5]==0
        r+=c*M(K,powt(4*V-2*W-Y,m[0],K),powt(4*Z-2*S-Q,m[1],K),powt(2*V-W,m[2],K),powt(2*Z-S,m[3],K))
    return trunc(r,K)
def monos(k):
    return [(a,k-2*c-2*d-a,c,d,0,0) for c in range(k//2+1) for d in range(k//2+1-c) for a in range(k-2*c-2*d+1)]
mono=lambda m: R.from_dict({m:QQ(1)})
def solve():
    K=6; D=density(K); ms=[m for k in range(1,6) for m in monos(k)]
    B=[trunc(mono(m)-shift(mono(m),K),K) for m in ms]
    rows=sorted({m for f in B+[D] for m in f if weight(m)<=5})
    aug=DomainMatrix([[f.get(r,QQ(0)) for f in B]+[D.get(r,QQ(0))] for r in rows],(len(rows),len(ms)+1),QQ); rr,piv=aug.rref()
    assert len(ms) not in piv, 'not solvable'
    rr=rr.to_Matrix(); G=R(0)
    for i,pc in enumerate(piv): G+=QQ(rr[i,len(ms)].p,rr[i,len(ms)].q)*mono(ms[pc])
    ns=DomainMatrix([[f.get(r,QQ(0)) for f in B] for r in rows],(len(rows),len(ms)),QQ).nullspace().to_Matrix()
    null=[sum((QQ(ns[i,j].p,ns[i,j].q)*mono(ms[j]) for j in range(len(ms)) if ns[i,j]!=0),R(0)) for i in range(ns.rows)]
    rem=lambda G: trunc(D-G+shift(G,K),K)
    # kill V*(cubic in Y,Q) and Z*(cubic in Y,Q)
    targets=[(3-b,b,0,0,1,0) for b in range(4)]+[(3-b,b,0,0,0,1) for b in range(4)]
    P=part(rem(G),6); NN=[part(trunc(f-shift(f,K),K),6) for f in null]
    A=DomainMatrix([[f.get(t,QQ(0)) for f in NN]+[P.get(t,QQ(0))] for t in targets],(8,len(null)+1),QQ); rA,pA=A.rref(); rA=rA.to_Matrix()
    for i,pc in enumerate(pA): 
        assert pc<len(null); G+=QQ(rA[i,len(null)].p,rA[i,len(null)].q)*null[pc]
    P=part(rem(G),6)
    # remove terms without V,Z that are odd in (Y,Q,W,S)
    odd=R.from_dict({m:c for m,c in P.items() if m[4]==m[5]==0 and sum(m)%2==1})
    G+=odd*QQ(1,2)
    return D,G,rem(G)
if __name__=='__main__':
    D,G,r=solve()
    print('weights <6 after subtracting G(n)-G(n+1):',trunc(r,5))
    print('G =',G); P6=part(r,6); print('P6 =',P6)
    sos=32*(V+QQ(0)*Q*S)**2
    import itertools
    rest=P6-QQ(1,16)*(4*Y**2+Q**2)**3
    print('P6 - (4Y^2+Q^2)^3/16 =',rest)
