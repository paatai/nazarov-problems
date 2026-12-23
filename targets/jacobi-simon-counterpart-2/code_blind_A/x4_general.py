# A = x^4, general q.  Weighted normal form of the density.
# weights: Y,Q:1  W,S:2  v,Z:3   (v = V + Q^2/8, V=(y1+2y2+y3)/4, Z=(q0+2q1+q2)/4)
import sys, itertools, pickle
from sympy import QQ, Rational, Matrix
from sympy.polys.rings import ring
R,Y,Q,W,S,v,Z=ring('Y,Q,W,S,v,Z',QQ)
wt=(1,1,2,2,3,3)
def weight(m): return sum(a*b for a,b in zip(m,wt))
def trunc(f,k):
    return R.from_dict({m:c for m,c in f.terms() if weight(m)<=k}) if f!=0 else f
def part(f,k): return R.from_dict({m:c for m,c in f.terms() if weight(m)==k})
def mul(f,g,k):
    return trunc(f*g,k)
def powt(f,n,k):
    r=R(1)
    for _ in range(n): r=mul(r,f,k)
    return r
def dens(K,eta=QQ(1,8)):
    V=v-eta*Q**2
    y1=2*W-Y; y2=Y; y3=4*V-2*W-Y; q0=2*S-Q; q1=Q; q2=4*Z-2*S-Q
    u1=trunc((1+y1)**2,K);u2=trunc((1+y2)**2,K);u3=trunc((1+y3)**2,K)
    M=lambda *fs: (lambda L:[r:=R(1),[r:=mul(r,f,K) for f in L],r][-1])(fs)
    h2=lambda *z: sum((mul(z[i],z[j],K) for i in range(len(z)) for j in range(i,len(z))),R(0))
    def h4(a,b): return sum((mul(powt(a,i,K),powt(b,4-i,K),K) for i in range(5)),R(0))
    J6=2*M(u1,u1,u1)+6*M(u1,u1,u2)+6*M(u1,u2,u2)+6*M(u1,u2,u3)+3*M(u1,u1,h2(q0,q0,q1,q1))+6*M(u1,u2,h2(q0,q1,q1,q2))+6*M(u1,h4(q0,q1))+powt(q0,6,K)
    J4=2*M(u1,u1)+4*M(u1,u2)+4*M(u1,h2(q0,q1))+powt(q0,4,K)
    J2=2*u1+powt(q0,2,K)
    lg=R(0)
    for k in range(1,K+1): lg+=QQ((-1)**(k+1),k)*powt(y1,k,K)
    return trunc(J6*QQ(1,6)-J4*QQ(1,2)-J2-4*lg+QQ(5,3),K)
def shift(m,K,eta=QQ(1,8)):
    """monomial (exponents of Y,Q,W,S) -> shifted polynomial"""
    V=v-eta*Q**2
    Y1=4*V-2*W-Y; W1=2*V-W; Q1=4*Z-2*S-Q; S1=2*Z-S
    r=R(1)
    for f,e in ((Y1,m[0]),(Q1,m[1]),(W1,m[2]),(S1,m[3])): r=mul(r,powt(f,e,K),K)
    return r
def monos(k):
    out=[]
    for c in range(k//2+1):
        for d in range(k//2+1-c):
            rest=k-2*c-2*d
            for a in range(rest+1): out.append((a,rest-a,c,d,0,0))
    return out
if __name__=='__main__':
    # check of the trace formulas with q by brute force on a periodic chain (numbers)
    import numpy as np
    rng=np.random.default_rng(0); N=9; p=1+rng.uniform(-.3,.3,N); q=rng.uniform(-1,1,N)
    J=np.zeros((N,N))
    for i in range(N): J[i,i]=q[i]; J[i,(i-1)%N]=J[(i-1)%N,i]=p[i]     # p[i] between i-1 and i
    h2=lambda *z: sum(z[i]*z[j] for i in range(len(z)) for j in range(i,len(z)))
    h4=lambda a,b: sum(a**i*b**(4-i) for i in range(5))
    u=p*p; t6=t4=t2=0
    for n in range(N):
        a,b,c=u[(n+1)%N],u[(n+2)%N],u[(n+3)%N]; x,y_,z=q[n],q[(n+1)%N],q[(n+2)%N]
        t6+=2*a**3+6*a*a*b+6*a*b*b+6*a*b*c+3*a*a*h2(x,x,y_,y_)+6*a*b*h2(x,y_,y_,z)+6*a*h4(x,y_)+x**6
        t4+=2*a*a+4*a*b+4*a*h2(x,y_)+x**4; t2+=2*a+x*x
    MP=np.linalg.matrix_power
    print('trace formulas:',np.trace(MP(J,6))-t6,np.trace(MP(J,4))-t4,np.trace(J@J)-t2)
    K=6; D=dens(K)
    for k in range(0,4): print('weight',k,':',part(D,k))
    # linear system: remove all weights <=5 by coboundaries of monomials in (Y,Q,W,S) of weight <=5
    ms=[m for k in range(1,6) for m in monos(k)]
    B=[trunc(R.from_dict({m:QQ(1)})-shift(m,K),K) for m in ms]
    rows=sorted({m for f in B+[D] for m,c in f.terms() if weight(m)<=5})
    from sympy import SparseMatrix
    A_=[[f.get(r,QQ(0)) for f in B] for r in rows]; b_=[D.get(r,QQ(0)) for r in rows]
    from sympy.polys.matrices import DomainMatrix
    aug=DomainMatrix([A_[i]+[b_[i]] for i in range(len(rows))],(len(rows),len(ms)+1),QQ)
    rr,piv=aug.rref()
    print('unknowns',len(ms),'equations',len(rows),'rank',len(piv),' solvable:',len(ms) not in piv)
    if len(ms) in piv:
        # show the obstruction
        print('obstruction: weights <6 cannot be removed')
    else:
        rr=rr.to_Matrix(); sol=[QQ(0)]*len(ms)
        for i,pc in enumerate(piv): sol[pc]=QQ(rr[i,len(ms)].p,rr[i,len(ms)].q)
        G=sum((c*R.from_dict({m:QQ(1)}) for c,m in zip(sol,ms)),R(0))
        rem=D-sum((c*f for c,f in zip(sol,B)),R(0)); print('G =',G); P6=part(rem,6); print('remaining low weights:',trunc(rem,5)); print('P6 =',P6)
        pickle.dump((dict(P6),dict(G)),open('/tmp/bj149/p6.pkl','wb'))
