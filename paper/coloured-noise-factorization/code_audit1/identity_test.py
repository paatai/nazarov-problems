# Curated by Paata Ivanisvili
# Exact tests (rational arithmetic) of the identities (3.3) and (3.4), written from the text of the paper only.
import itertools, random
from fractions import Fraction as Fr
random.seed(5)

def clusters(ivs):
    """components of a family of intervals (a,b), as unions"""
    ivs=sorted(set(ivs)); out=[]
    for a,b in ivs:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return [tuple(x) for x in out]

def subsets(s):
    s=list(s)
    for r in range(len(s)+1):
        yield from itertools.combinations(s,r)

def families(lo,hi):
    """all families of disjoint intervals in [lo,hi], in increasing order"""
    def rec(start):
        yield ()
        for a in range(start,hi+1):
            for b in range(a,hi+1):
                for rest in rec(b+1): yield ((a,b),)+rest
    yield from rec(lo)

# ---------------- class (F): finite probability space, a 1-dependent field in time
# noise bits e_0..e_N; block k uses bits e_{k-1}, e_k -> finite range: blocks k and k+2 are independent
def test_F(N,I,Ip):
    bits=list(itertools.product((0,1),repeat=N+1))
    f ={k:{(a,b):Fr(random.randint(-3,5),7) for a in (0,1) for b in (0,1)} for k in range(1,N+1)}
    fp={k:{(a,b):Fr(random.randint(-3,5),7) for a in (0,1) for b in (0,1)} for k in range(1,N+1)}
    pr=[Fr(1,3),Fr(2,3)]
    def P(w):
        x=Fr(1)
        for e in w: x*=pr[e]
        return x
    wt=[(w,P(w)) for w in bits]
    def mean(A,Ap):
        s=Fr(0)
        for w,p in wt:
            x=p
            for k in A: x*=f[k][(w[k-1],w[k])]
            for k in Ap: x*=fp[k][(w[k-1],w[k])]
            s+=x
        return s
    cov=lambda k:(k,k+1)
    M={(A,Ap):mean(A,Ap) for A in subsets(I) for Ap in subsets(Ip)}
    lo,hi=1,N+1
    def Aform(S,G,first):
        s=Fr(0)
        for A in subsets(S):
            if all(cov(k)[0]>=G[0] and cov(k)[1]<=G[1] for k in A): s+= M[(A,())] if first else M[((),A)]
        return s
    def phi(S,J,first):
        s=Fr(0)
        for A in subsets(S):
            if A and clusters([cov(k) for k in A])==[J]: s+= M[(A,())] if first else M[((),A)]
        return s
    def C(J):
        s=Fr(0)
        for A in subsets(I):
            for Ap in subsets(Ip):
                if A and Ap and clusters([cov(k) for k in A+Ap])==[J]: s+=M[(A,Ap)]-M[(A,())]*M[((),Ap)]
        return s
    inf=10**6
    # (3.3)
    ok=True
    for G in [(-inf,inf),(1,N),(2,N+1),(2,N)]:
        rhs=Fr(0)
        for fam in families(max(G[0],lo),min(G[1],hi)):
            x=Fr(1)
            for J in fam: x*=phi(I,J,True)
            rhs+=x
        ok&= rhs==Aform(I,G,True)
    # (3.4)
    lhs=sum(M.values()); rhs=Fr(0)
    CJ={(a,b):C((a,b)) for a in range(lo,hi+1) for b in range(a,hi+1)}
    for fam in families(lo,hi):
        x=Fr(1)
        for J in fam: x*=CJ[J]
        if x==0: continue
        ends=[-inf]+[J[1]+1 for J in fam]; begs=[J[0]-1 for J in fam]+[inf]
        for g0,g1 in zip(ends,begs): x*=Aform(I,(g0,g1),True)*Aform(Ip,(g0,g1),False)
        rhs+=x
    return ok, lhs==rhs
print('class (F), I=I_L u I_R broken, etc.:')
for N,I,Ip in [(4,(1,2,3,4),(1,2,3,4)),(5,(1,2,3,4,5),(1,2)),(5,(1,2,3,4,5),(1,5)),(5,(1,2,5),(1,2,5)),(5,(1,2,3,4,5),(1,2,4,5))]:
    print('  N=%d I=%s I\'=%s'%(N,I,Ip),test_F(N,I,Ip))

# ---------------- class (G): arbitrary bond weights
def test_G(I,Ip):
    lo,hi=min(I),max(I)
    f={}
    for i in I:
        for j in I:
            if i<=j: f[('w',i,j)]=Fr(random.randint(-3,6),5)
    for i in Ip:
        for j in Ip:
            if i<=j: f[('p',i,j)]=Fr(random.randint(-3,6),5)
    for i in I:
        for j in Ip: f[('x',i,j)]=Fr(random.randint(-3,6),5)
    cov=lambda b:(min(b[1],b[2]),max(b[1],b[2]))
    bonds=list(f)
    def A(kind,G):
        x=Fr(1)
        for b in bonds:
            if b[0]==kind and cov(b)[0]>=G[0] and cov(b)[1]<=G[1]: x*=1+f[b]
        return x
    phi={};CJ={}
    for r in range(1,len(bonds)+1):
        for S in itertools.combinations(bonds,r):
            cl=clusters([cov(b) for b in S])
            if len(cl)>1: continue
            x=Fr(1)
            for b in S: x*=f[b]
            kinds={b[0] for b in S}
            if kinds=={'w'}: phi[cl[0]]=phi.get(cl[0],Fr(0))+x
            if 'x' in kinds: CJ[cl[0]]=CJ.get(cl[0],Fr(0))+x
    inf=10**6
    r1=Fr(0)
    for fam in families(lo,hi):
        x=Fr(1)
        for J in fam: x*=phi.get(J,Fr(0))
        r1+=x
    lhs=Fr(1)
    for b in bonds: lhs*=1+f[b]
    r2=Fr(0)
    for fam in families(lo,hi):
        x=Fr(1)
        for J in fam: x*=CJ.get(J,Fr(0))
        if x==0: continue
        ends=[-inf]+[J[1]+1 for J in fam]; begs=[J[0]-1 for J in fam]+[inf]
        for g0,g1 in zip(ends,begs): x*=A('w',(g0,g1))*A('p',(g0,g1))
        r2+=x
    return r1==A('w',(-inf,inf)), r2==lhs
print('class (G):')
for I,Ip in [((1,2),(1,2)),((1,2,3),(1,)),((1,2,3),(1,3)),((1,2,3),(2,3))]:
    print('  I=%s I\'=%s'%(I,Ip),test_G(I,Ip))

# ---------------- class (M): product noise u_l on blocks -1..N+2, factors (k,i), i=0,1, cover {k-i-1..k+i+1}
def test_M(I,Ip,imax=1):
    al=[(k,i) for k in I for i in range(imax+1)]; alp=[(k,i) for k in Ip for i in range(imax+1)]
    cov=lambda a:(a[0]-a[1]-1,a[0]+a[1]+1)
    lo=min(cov(a)[0] for a in al); hi=max(cov(a)[1] for a in al)
    ls=list(range(lo,hi+1))
    # factor = c0 + sum_l c_l u_l + c_x * product of two of the u's, u_l = +-1 fair
    def rnd(a):
        c=cov(a); L=list(range(c[0],c[1]+1)); d={l:Fr(random.randint(-2,2),9) for l in L}
        p=random.sample(L,2); return Fr(random.randint(-3,4),9),d,(p[0],p[1],Fr(random.randint(-3,3),9))
    F={a:rnd(a) for a in al}; Fp={a:rnd(a) for a in alp}
    ws=list(itertools.product((-1,1),repeat=len(ls))); pos={l:i for i,l in enumerate(ls)}
    def val(g,w): return g[0]+sum(c*w[pos[l]] for l,c in g[1].items())+g[2][2]*w[pos[g[2][0]]]*w[pos[g[2][1]]]
    V={a:[val(F[a],w) for w in ws] for a in al}; Vp={a:[val(Fp[a],w) for w in ws] for a in alp}
    n=len(ws)
    def prod(cols):
        out=[Fr(1)]*n
        for c in cols: out=[x*y for x,y in zip(out,c)]
        return out
    PA={A:prod([V[a] for a in A]) for A in subsets(al)}; PB={B:prod([Vp[a] for a in B]) for B in subsets(alp)}
    mA={A:sum(v)/n for A,v in PA.items()}; mB={B:sum(v)/n for B,v in PB.items()}
    def A_(m,G): return sum((x for S,x in m.items() if all(cov(a)[0]>=G[0] and cov(a)[1]<=G[1] for a in S)),Fr(0))
    CJ={}; lhs=Fr(0)
    for A,v in PA.items():
        for B,vb in PB.items():
            e=sum(x*y for x,y in zip(v,vb))/n; lhs+=e
            if A and B:
                cl=clusters([cov(a) for a in A+B])
                if len(cl)==1: CJ[cl[0]]=CJ.get(cl[0],Fr(0))+e-mA[A]*mB[B]
    phi={}
    for A,x in mA.items():
        if A:
            cl=clusters([cov(a) for a in A])
            if len(cl)==1: phi[cl[0]]=phi.get(cl[0],Fr(0))+x
    inf=10**6; r1=Fr(0); r2=Fr(0)
    for fam in families(lo,hi):
        x=Fr(1)
        for J in fam: x*=phi.get(J,Fr(0))
        r1+=x
        y=Fr(1)
        for J in fam: y*=CJ.get(J,Fr(0))
        if y==0: continue
        ends=[-inf]+[J[1]+1 for J in fam]; begs=[J[0]-1 for J in fam]+[inf]
        for g0,g1 in zip(ends,begs): y*=A_(mA,(g0,g1))*A_(mB,(g0,g1))
        r2+=y
    return r1==A_(mA,(-inf,inf)), r2==lhs
print('class (M):')
for I,Ip,im in [((1,2),(1,),1),((1,4),(1,4),0),((1,2,5),(1,5),0),((1,2,3,4,5,6),(1,6),0)]:
    print('  I=%s I\'=%s imax=%d'%(I,Ip,im),test_M(I,Ip,im))
