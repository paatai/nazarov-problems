# Curated by Paata Ivanisvili
# VARIANCE.md 2.3-2.4, own exact test of cert_J.json (fractions only): both sides of the identity as polynomials in x, y; semidefiniteness by exact elimination.   usage: python3 own_variance.py cert_J.json
import sys, json
from fractions import Fraction as Q
from itertools import product
d=json.load(open(sys.argv[1])); M=[[[Q(str(z)) for z in r] for r in m] for m in d['Q']]; a,b,de,B=(Q(d[k]) for k in ('a','b','de','B'))
class P(dict):                                            # polynomial {(i,j): c} = sum c x^i y^j
    def __add__(s,o): r=P(s); [r.__setitem__(k,r.get(k,0)+v) for k,v in pol(o).items()]; return r
    __radd__=__add__
    def __neg__(s): return P({k:-v for k,v in s.items()})
    def __sub__(s,o): return s+(-pol(o))
    def __rsub__(s,o): return pol(o)-s
    def __mul__(s,o):
        r=P()
        for (i,j),v in s.items():
            for (k,l),w in pol(o).items(): r[i+k,j+l]=r.get((i+k,j+l),0)+v*w
        return r
    __rmul__=__mul__
def pol(o): return o if isinstance(o,P) else P({(0,0):Q(o)})
x,y=P({(1,0):Q(1)}),P({(0,1):Q(1)})
def P1(p1,p2,q,k0,k1):
    H=p1*x+Q(1,2)*p2*x*x; G=Q(1,3)*p1*p1*x*x+Q(1,2)*p1*p2*x*x*x+Q(1,5)*p2*p2*x*x*x*x; F=H+q*y; Z=F-k0*(x*y-1)-k1*(x-y); return G+2*q*H*(x-y)+q*q*y*(x-y)-2*F*F+2*Z*Z
def P2(v0,v1,k0,k1):
    Ps=v0*y+Q(1,2)*v1*y*y; Ph=v0*v0*y+v0*v1*y*y+Q(1,3)*v1*v1*y*y*y; Z=Ps-k0*(x*y-1)-k1*(x-y); return Ph*(x-y)-2*Ps*Ps+2*Z*Z
def P3(p1,p2,q,k0):
    H=p1*x+Q(1,2)*p2*x*x; G=Q(1,3)*p1*p1*x*x+Q(1,2)*p1*p2*x*x*x+Q(1,5)*p2*p2*x*x*x*x; F=H+q*y-k0; W=p1+q-k0*y+Q(1,2)*p2*x; return G+2*q*H*(x-y)+q*q*y*(x-y)-2*F*F+2*x*W*W
def tr(Qm,f,N):                                          # tr(Q P) for the quadratic form f, by polarization
    e=lambda *I: [Q(int(i in I)) for i in range(N)]; D=[f(*e(i)) for i in range(N)]; r=P()
    for i in range(N):
        for j in range(N): r=r+Qm[i][j]*(D[i] if i==j else Q(1,2)*(f(*e(i,j))-D[i]-D[j]))
    return r
def form(Qm,m): return sum((Qm[i][j]*m[i]*m[j] for i in range(len(m)) for j in range(len(m))),P())
def psd(A):
    A=[list(r) for r in A]; k=len(A)
    if A!=[list(z) for z in zip(*A)]: return False
    for i in range(k):
        p=A[i][i]
        if p<0 or (p==0 and any(A[i][j] for j in range(i+1,k))): return False
        for u in range(i+1,k):
            if p and A[u][i]:
                w=A[u][i]/p; A[u]=[s-w*t for s,t in zip(A[u],A[i])]
    return True
one=pol(1); m6=[one,x,y,x*x,x*y,y*y]; m3=[one,x,y]
def test(M,a,b,de,B):
    R=a*(x*y-1)+b*(x-y)+de*(1-x)+tr(M[0],P1,5)+tr(M[1],P2,4)+tr(M[2],P3,4)+form(M[3],m6)+x*form(M[4],m3)+y*form(M[5],m3)+x*y*form(M[6],m3); D=B-x*x*y*y-R
    return all(v==0 for v in D.values()),de>=0 and all(map(psd,M)) and M[0][0][1]>=0 and M[2][0][1]>=0,len(R)
r=test(M,a,b,de,B); print('B =',B,'identity',r[0],'| signs and semidefiniteness',r[1],'| monomials',r[2]); print('so Var|Y|^2 <=',4*B,'n = %.2f n, |cum4|^2 <= 72*%s n = %.2f n'%(4*B,B-1,72*(B-1)))
print('negative tests (must be False):',test(M,a,b,de,B-Q(1,100))[0],test(M,a+Q(1,10**9),b,de,B)[0],test([[[-z for z in r] for r in M[0]]]+M[1:],a,b,de,B)[:2])
