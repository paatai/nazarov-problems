# Curated by Paata Ivanisvili
"""Exact computations for the special angle sets (Sections 3, 7 and 8 of constructor_A.md).

Fields: K0 = Q(sqrt2,sqrt3) for angles that are multiples of 15 degrees (basis 1, sqrt2, sqrt3, sqrt6),
        F3 = Q(c), c = 2cos20, c^3 = 3c+1, for multiples of 20 degrees.
A polygon with angles al = (a_1,...,a_k): side s_j joins the corners j and j+1; its direction is th_j, th_1 = 0,
th_{j+1} = th_j + 180 - a_{j+1}.  area'(s) = area/(sqrt3/4) = (2/sqrt3) sum_{i<j} s_i s_j sin(th_j - th_i).
Everything is exact (fractions); the only external routine is integer factorisation."""
import itertools, math
from fractions import Fraction as Fr
import sympy
# ------------------------------------------------------------------ algebras given by structure constants
class Algebra:
    def __init__(s,n,mul): s.n=n; s.mul=mul
    def el(s,v): return El(s,[Fr(x) for x in v])
    def one(s): return s.el([1]+[0]*(s.n-1))
    def zero(s): return s.el([0]*s.n)
class El:
    __slots__=('A','v')
    def __init__(s,A,v): s.A=A; s.v=v
    def co(s,o): return o if isinstance(o,El) else El(s.A,[Fr(o)]+[Fr(0)]*(s.A.n-1))
    def __add__(s,o): o=s.co(o); return El(s.A,[a+b for a,b in zip(s.v,o.v)])
    __radd__=__add__
    def __neg__(s): return El(s.A,[-a for a in s.v])
    def __sub__(s,o): return s+(-s.co(o))
    def __rsub__(s,o): return s.co(o)-s
    def __mul__(s,o):
        o=s.co(o); r=[Fr(0)]*s.A.n
        for i,a in enumerate(s.v):
            if a:
                for j,b in enumerate(o.v):
                    if b:
                        for k,t in enumerate(s.A.mul[i][j]):
                            if t: r[k]+=a*b*t
        return El(s.A,r)
    __rmul__=__mul__
    def iszero(s): return not any(s.v)
    def matrix(s): return [(s*El(s.A,[Fr(int(i==j)) for i in range(s.A.n)])).v for j in range(s.A.n)]
    def norm(s): return det(s.matrix())
    def inv(s):
        n=s.A.n; M=s.matrix(); A=[[M[j][k] for j in range(n)]+[Fr(int(k==0))] for k in range(n)]
        for c in range(n):
            p=next(i for i in range(c,n) if A[i][c]!=0); A[c],A[p]=A[p],A[c]; q=A[c][c]; A[c]=[x/q for x in A[c]]
            for i in range(n):
                if i!=c and A[i][c]!=0: q=A[i][c]; A[i]=[x-q*y for x,y in zip(A[i],A[c])]
        return El(s.A,[A[i][n] for i in range(n)])
    def __truediv__(s,o): return s*s.co(o).inv()
    def __repr__(s): return '('+','.join(str(x) for x in s.v)+')'
def det(M):
    M=[r[:] for r in M]; n=len(M); d=Fr(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]!=0),None)
        if p is None: return Fr(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            if M[i][c]!=0: q=M[i][c]/M[c][c]; M[i]=[x-q*y for x,y in zip(M[i],M[c])]
    return d
def _k0():
    b=[(0,0),(1,0),(0,1),(1,1)]; mul=[[None]*4 for _ in range(4)]
    for i,(a1,a2) in enumerate(b):
        for j,(c1,c2) in enumerate(b):
            v=[0]*4; v[b.index(((a1+c1)%2,(a2+c2)%2))]=(2 if a1 and c1 else 1)*(3 if a2 and c2 else 1); mul[i][j]=v
    return Algebra(4,mul)
K0=_k0(); r3=K0.el([0,0,1,0]); C15=K0.el([0,Fr(1,4),0,Fr(1,4)]); S15=K0.el([0,Fr(-1,4),0,Fr(1,4)])
pw=[[1,0,0],[0,1,0],[0,0,1],[1,3,0],[0,1,3]]; F3=Algebra(3,[[pw[i+j] for j in range(3)] for i in range(3)]); c20=F3.el([0,1,0])
def cs15(m):                                  # cos, sin of 15m degrees
    c,s=K0.one(),K0.zero()
    for _ in range(m%24): c,s=c*C15-s*S15,s*C15+c*S15
    return c,s
def cs20(m):                                  # cos(20m), sin(20m)/sin60
    c0,c1=F3.el([2,0,0]),c20; u0,u1=F3.zero(),F3.one(); u3=c20*c20-1
    for _ in range(m%18): c0,c1=c1,c20*c1-c0; u0,u1=u1,c20*u1-u0
    return c0*Fr(1,2),u0/u3
assert cs15(4)[0].v==[Fr(1,2),0,0,0] and cs15(4)[1].v==[0,0,Fr(1,2),0] and cs15(6)[0].iszero() and cs20(3)[1].v==[1,0,0] and cs20(9)[0].v==[-1,0,0]
def factor(q):
    q=Fr(q)
    if q==0: return 'ZERO'
    f=dict(sympy.factorint(abs(q.numerator))); f.update({p:-e for p,e in sympy.factorint(q.denominator).items()}); return f
class Shape:
    def __init__(s,al,unit):
        s.k=len(al); half=180//unit; assert sum(al)==(s.k-2)*half; s.th=[0]
        for j in range(1,s.k): s.th.append((s.th[-1]+half-al[j])%(2*half))
        s.F=K0 if unit==15 else F3; cs=cs15 if unit==15 else cs20
        s.cos=[cs(t)[0] for t in s.th]; s.sin=[cs(t)[1] for t in s.th]            # sin/sin60 for unit 20
        s.w=(lambda d: cs15(d%24)[1]*2/r3) if unit==15 else (lambda d: cs20(d%18)[1])  # (2/sqrt3) sin
        s.basis=[]                                                                # closed polygons: free sides 3..k
        for f in range(2,s.k):
            v=[s.F.zero() for _ in range(s.k)]; v[f]=s.F.one(); v[1]=-(s.sin[f]/s.sin[1]); v[0]=-(v[1]*s.cos[1]+s.cos[f]); s.basis.append(v)
        for v in s.basis:                                                         # integral at all primes >= 5
            assert all(set(sympy.factorint(x.denominator))<={2,3} for y in v for x in y.v) and set(factor(s.sin[1].norm()))<={2,3}
            assert sum((a*b for a,b in zip(v,s.cos)),s.F.zero()).iszero() and sum((a*b for a,b in zip(v,s.sin)),s.F.zero()).iszero()
    def B(s,v,w):
        r=s.F.zero()
        for i in range(s.k):
            for j in range(i+1,s.k): r=r+(v[i]*w[j]+w[i]*v[j])*s.w(s.th[j]-s.th[i])*Fr(1,2)
        return r
    def A(s,v): return s.B(v,v)
def dot(c,v,F): return sum((a*b for a,b in zip(v,c)),F.zero())
def zero_of(l,plane): return [l[1]*x-l[0]*y for x,y in zip(*plane)]              # zero of the form (l0,l1) on the plane
# ------------------------------------------------------------------ Section 3: four weights
print('Section 3. Weights w with w.m >= 0 at all half and full vertex types, w.m > 0 at corner types, sum w = 0')
def reps(al,t):
    out=[]
    def rec(j,rem,m):
        if j==len(al)-1:
            if rem%al[j]==0: out.append(tuple(m+[rem//al[j]]))
            return
        for c in range(rem//al[j]+1): rec(j+1,rem-c*al[j],m+[c])
    rec(0,t,[]); return out
for al,N,w in [((3,8,11,14),18,(3,-4,-1,2)),((5,11,16,28),30,(1,0,1,-2)),((5,12,17,26),30,(1,0,1,-2)),((5,18,23,44),45,(1,0,1,-2)),
               ((10,12,13,25),30,None),((6,7,8,15),18,None)]:
    C,HF=reps(al,N//3),reps(al,N)+reps(al,2*N); deg=[Fr(180*x,N) for x in al]
    if w: assert sum(w)==0 and all(sum(a*b for a,b in zip(w,m))>0 for m in C) and all(sum(a*b for a,b in zip(w,m))>=0 for m in HF)
    print('  angles',[str(x) for x in deg],'weight',w,'' if w else 'half and full types: %s'%HF)
# ------------------------------------------------------------------ Section 7.2: multiples of 20
print('Section 7.2. Real character (-1)^(theta/20): area at the zero of l, norm from F3')
for name,al,ps in [('20,80,120,140',(1,4,6,7),[(0,1,2,3),(0,1,3,2),(0,2,1,3)]),('60,40,160,100',(3,2,8,5),[(0,1,2,3)])]:
    for p in ps:
        o=tuple(al[i] for i in p); S=Shape(o,20); chi=[(-1)**t for t in S.th]; l=[dot(chi,b,S.F) for b in S.basis]
        nm=S.A(zero_of(l,S.basis)).norm(); f=factor(nm); assert f!='ZERO' and set(f)<={2,3}
        print('  angles',[20*x for x in o],'signs of the sides',chi,'norm',nm,f)
# ------------------------------------------------------------------ Section 7.3: multiples of 15, chi = zeta8^(theta/15)
def zmul(i,j): v=[0]*4; e=i+j; v[e%4]=1 if e<4 else -1; return v
Q8=Algebra(4,[[zmul(i,j) for j in range(4)] for i in range(4)])
def zpow(m): m%=8; v=[0]*4; v[m%4]=1 if m<4 else -1; return Q8.el(v)
def tz(): return [Q8.zero() for _ in range(4)]                                    # elements of K0 (x) Q(zeta8)
def tadd(a,b): return [x+y for x,y in zip(a,b)]
def tmul(a,b):
    r=tz()
    for i in range(4):
        for j in range(4):
            for k,c in enumerate(K0.mul[i][j]):
                if c: r[k]=r[k]+a[i]*b[j]*c
    return r
def tk(x,y=None): y=Q8.one() if y is None else y; return [y*x.v[c] for c in range(4)]
print('Section 7.3. P l(s) + R conj(l)(s) = 0 at a null vector s: four quadratic forms in (P,R) over Q(zeta8); norms of their resultants')
for al in [(1,6,8,9),(1,6,9,8),(1,8,6,9),(2,3,8,11),(2,3,11,8),(2,8,3,11)]:
    S=Shape(al,15); b0,b1=S.basis
    def l(b,sg):
        r=tz()
        for x,t in zip(b,S.th): r=tadd(r,tk(x,zpow(sg*t)))
        return r
    def vec(sg):
        l0,l1=l(b0,sg),l(b1,sg); return [tadd(tmul(l1,tk(x)),[-z for z in tmul(l0,tk(y))]) for x,y in zip(b0,b1)]
    def B(v,w):
        r=tz()
        for i in range(4):
            for j in range(i+1,4): r=tadd(r,tmul(tadd(tmul(v[i],w[j]),tmul(w[i],v[j])),tk(S.w(S.th[j]-S.th[i])*Fr(1,2))))
        return r
    v1,v2=vec(1),vec(-1); a,b,c=B(v1,v1),[x*2 for x in B(v1,v2)],B(v2,v2); N=[]
    assert all(set(sympy.factorint(x.denominator))<={2,3} for q in (a,b,c) for y in q for x in y.v)
    for i,j in itertools.combinations(range(4),2):
        r=(a[i]*c[j]-c[i]*a[j])*(a[i]*c[j]-c[i]*a[j])-(a[i]*b[j]-b[i]*a[j])*(b[i]*c[j]-c[i]*b[j]); N.append(factor(r.norm()))
    good=[f for f in N if f!='ZERO' and all(p in (2,3) for p in f)]; assert good
    print('  angles',[15*x for x in al],'norms',N)
# ------------------------------------------------------------------ Section 8.4: pentagon 30,90,120,135,165
print('Section 8.4 (a). Orders a b d e c and a b e d c, third side = kappa * second side, outer sides consist of ab and ca')
def kernel(f,basis):
    piv=next(i for i in range(3) if not f[i].iszero()); out=[]
    assert set(factor(f[piv].norm()))<={2,3}                    # the pivot is a unit at all primes >= 5; f has integral coefficients there
    assert all(set(sympy.factorint(x.denominator))<={2,3} for y in f for x in y.v)
    for o in range(3):
        if o!=piv: c=f[o]/f[piv]; out.append([x-c*y for x,y in zip(basis[o],basis[piv])])
    return out
for nm,al in [('a b d e c',(2,6,9,11,8)),('a b e d c',(2,6,11,9,8))]:
    S=Shape(al,15)
    for kap in (1,2):
        P=kernel([b[2]-b[1]*kap for b in S.basis],S.basis); b0,b1=P
        v1=[b1[0]*x-b0[0]*y for x,y in zip(b0,b1)]; v2=[b1[4]*x-b0[4]*y for x,y in zip(b0,b1)]
        q=[S.A(v1),S.B(v1,v2)*2,S.A(v2)]; comp=[[z.v[c] for z in q] for c in range(4)]; R=[]
        for (a,b,c),(d,e,f) in itertools.combinations(comp,2): R.append((a*f-c*d)**2-(a*e-b*d)*(b*f-c*e))
        g=0
        for r in R: g=math.gcd(g,r.numerator)
        dens=set(p for r in R for p in sympy.factorint(r.denominator)); assert dens<={2,3} and all(p in (2,3) for p in sympy.factorint(g))
        print('  order',nm,'kappa',kap,'forms in (x_ab,x_ca):',[[str(t) for t in c] for c in comp],'gcd of the numerators of the resultants',g)
print('Section 8.4 (b). Orders a b e c d and a b d c e: s_ab = 0 modulo p, relations between the other four sides')
sidew=[(0,)*4]+[tuple(int(i==j) for i in range(4)) for j in range(4)]+[tuple(int(i==j)+int(i==k) for i in range(4)) for j in range(4) for k in range(j,4)]
D=sorted({tuple(x-y for x,y in zip(a,b)) for a in sidew for b in sidew}-{(0,)*4}); D=[d for d in D if d>tuple(-x for x in d)]
for nm,al in [('a b e c d',(2,6,11,8,9)),('a b d c e',(2,6,9,8,11))]:
    S=Shape(al,15); P=kernel([b[0] for b in S.basis],S.basis); bad=[]
    for d in D:
        l=[sum((v[1+j]*d[j] for j in range(4)),K0.zero()) for v in P]; G=S.A(zero_of(l,P)); assert not G.iszero()
        g=0
        for x in G.v: g=math.gcd(g,x.numerator)
        assert all(p in (2,3) for x in G.v for p in sympy.factorint(x.denominator))
        if any(p>3 for p in sympy.factorint(g)): bad.append((d,g))
    print('  order',nm,':',len(D),'difference vectors; vectors for which a prime > 3 divides the value:',bad); assert not bad
# ------------------------------------------------------------------ Section 8.3: inequality for the pentagon 60,90,120,150,120
ex=set()
for g in range(1,200):
    for h in range(-g,g+1):
        if math.gcd(g,abs(h))!=1 or (g+h)%2==0 or 3*h*h>=g*g: continue
        for t1 in range(-3,4):
            for t2 in range(-3,4):
                D3=-(g*t2+h*t1); D5=-(g*t1-h*t2)
                if (t1,t2)!=(0,0) and abs(D3)<=2:
                    for D4 in range(-2,3):
                        if g*D4-h*D3!=0 and abs(g*D4-h*D3)>=3*abs(D5): ex.add((g,h))
print('Section 8.3. Exceptions to |g D4 - h D3| < 3|D5| for g < 200 (illustration of the proof):',sorted(ex))
