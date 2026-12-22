"""Random test of the deterministic part of Step 1 in the proof of Lemma 2 (not part of the proof).

Inputs of the two copies A, B are drawn at random: child i has the same event (or no event) in both copies, or two
different ones.  For random U, pi, t the script checks
  Case 0: no D_i <= t                                  ==> X = 0;
  Case 1: exactly one D_i <= t and Q_i does not occur  ==> X <= 1(F_i^A) + 1(F_i^B).
"""
import random
INF=9.0
def psi(U,pi,ev,k):
    N=set()
    for t,c in sorted(e for e in ev if e[0]<INF):
        if t>U: break
        N.add(c)
        if len(N)==k-1: return (t,(set(range(k))-N).pop())
    return (U,next(c for c in pi if c not in N))
rng=random.Random(5)
def ev(k): return (INF,-1) if rng.random()<0.25 else (rng.random(),rng.randrange(k))
for d,k in ((4,3),(6,4),(5,3),(5,4),(3,3),(9,5)):
    c0=c1=tight=0
    for _ in range(200000):
        A=[];B=[]
        for i in range(d-1):
            a=ev(k); b=a
            if rng.random()<0.35:
                r=rng.random()
                b=ev(k) if r<0.7 else ((a[0],rng.randrange(k)) if a[0]<INF else ev(k))
            A.append(a);B.append(b)
        U=rng.random(); pi=rng.sample(range(k),k); t=rng.random()
        ZA=psi(U,pi,A,k); ZB=psi(U,pi,B,k)
        X=(ZA[0]<=t and ZA!=ZB)+(ZB[0]<=t and ZA!=ZB)
        D=[min(a[0],b[0]) if a!=b else INF for a,b in zip(A,B)]
        J=[i for i in range(d-1) if D[i]<=t]
        if not J: c0+=1; assert X==0
        elif len(J)==1:
            i=J[0]; s=D[i]
            if s<U<=t or any(s<A[j][0]<=t for j in range(d-1) if j!=i): continue
            c1+=1; F=0
            for C in (A,B):
                ti,ci=C[i]
                if ti<=t and U>ti:
                    N={C[j][1] for j in range(d-1) if j!=i and C[j][0]<=ti}
                    F+= len(N)==k-2 and ci not in N
            assert X<=F; tight+= X==F
    print(f"d={d} k={k}: case 0 {c0} samples, case 1 without Q {c1} samples, no violation; equality X=F in {tight}")
