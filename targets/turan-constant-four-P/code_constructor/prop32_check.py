# Curated by Paata Ivanisvili
# Check of Proposition 3.2 (transition alpha -> beta for k blocks of a progression), extremal type sums with prescribed zeros
import sys,random,math,cmath
from flint import acb,arb,acb_mat,acb_poly,ctx
ctx.prec=1600
random.seed(int(sys.argv[1])); worst=-99
def E(u): return (acb(0,1)*arb(u)).exp()
for it in range(int(sys.argv[2])):
    k=random.choice([2,3,4]); ns=[random.choice([1,3,6,10]) for _ in range(k)]; A=[];a=0
    for nn in ns: A+=list(range(a,a+nn)); a+=nn+random.choice([1,2,5,30])
    n=len(A); R=max(A)
    if n<=k+1: continue
    cs=[random.uniform(0,6.28) for _ in range(random.choice([1,2,3]))]; wd=random.choice([.05,.3,1.5])
    tz=[random.choice(cs)+wd*(random.random()-.5)+1e-6*i for i in range(n-1)]
    M=acb_mat(n,n,[E(m*t) if False else (acb(0,1)*arb(t)*m).exp() for t in tz for m in A]+[(acb(0,1)*arb(9.1234)*m).exp() for m in A])
    c=M.solve(acb_mat(n,1,[acb(0)]*(n-1)+[acb(1)]))
    co=dict(zip(A,[c[i,0] for i in range(n)]))
    F=[];i=0
    for nn in ns:
        blk=A[i:i+nn]; i+=nn; F.append(acb_poly([acb(0)]*blk[0]+[co[m] for m in blk]))
    def det(Mx):
        if len(Mx)==1: return Mx[0][0]
        s=acb_poly([0])
        for cc in range(len(Mx)):
            t=Mx[0][cc]*det([r[:cc]+r[cc+1:] for r in Mx[1:]]); s=s+t if cc%2==0 else s-t
        return s
    rows=[F]
    for j in range(k-1): rows.append([f.derivative() for f in rows[-1]])
    W=det(rows); cfs=[W[i] for i in range(W.degree()+1)]; 
    lo=sum(ns[0:0]); starts=[]; i=0
    for nn in ns: starts.append(A[i]); i+=nn
    N0=sum(starts)-k*(k-1)//2; d=n-k
    core=acb_poly([W[N0+i] for i in range(d+1)]); taus=[complex(z) for z in core.roots()] if d>0 else []
    P=lambda u: sum((f(E(u)) for f in F),acb(0))
    for rep in range(40):
        u=random.choice(tz)+random.choice([.01,.1,1])*random.gauss(0,1) if random.random()<.7 else random.uniform(0,6.28); b=random.uniform(0,6.28)
        al=cmath.exp(1j*u); be=cmath.exp(1j*b)
        Sig=N0+sum(1/abs(al-t) for t in taus); eps=1/(8*Sig) if Sig>0 else .1
        us=[u+eps*(2*(l+random.random()*.5)/k-1)*.99 for l in range(k)]; ws=[cmath.exp(1j*x) for x in us]
        Q=0
        for l in range(k):
            pr=1
            for j in range(k):
                if j!=l: pr*=abs(be-ws[j])/(2*abs(math.sin((us[l]-us[j])/2)))
            Q+=pr
        lhs=float(abs(P(b)).log().mid()); mx=max(float(abs(P(x)).log().mid()) for x in us)
        rhs=mx+math.log(2.3*Q)+sum(math.log(max(1,abs(be-t)/abs(al-t))) for t in taus)
        worst=max(worst,lhs-rhs)
        if lhs-rhs>1e-6: print("VIOLATION",ns,A,lhs-rhs)
print("max of log(lhs/rhs):",worst)
