# Curated by Paata Ivanisvili
# Hostile audit no. 1 of N058: identities (3.1), (3.2) of constructor_A2.md in the enveloping algebra,
# by normal ordering X<Y<Z with [X,Y]=X+Y, [Y,Z]=Y+Z, [Z,X]=Z+X and a central E. Exact rational arithmetic.
from fractions import Fraction as Fr
from functools import lru_cache

@lru_cache(None)
def norm(word):
    # word: tuple over 'XYZ'; returns tuple of (word, coeff) in normal order
    for i in range(len(word)-1):
        a,b=word[i],word[i+1]
        if a>b:
            pre,post=word[:i],word[i+2:]
            res={}
            def add(w,c):
                for ww,cc in norm(w):
                    res[ww]=res.get(ww,0)+c*cc
            add(pre+(b,a)+post,1)
            # a b = b a + [a,b]
            br={('Y','X'):(('X',-1),('Y',-1)),('Z','Y'):(('Y',-1),('Z',-1)),('Z','X'):(('Z',1),('X',1))}[(a,b)]
            for l,c in br: add(pre+(l,)+post,c)
            return tuple((w,c) for w,c in res.items() if c!=0)
    return ((word,1),)

class A:
    def __init__(s,d): s.d={k:v for k,v in d.items() if v!=0}   # key: (word, power of E)
    def __add__(s,o):
        if not isinstance(o,A): o=A({((),0):Fr(o)})
        r=dict(s.d)
        for k,v in o.d.items(): r[k]=r.get(k,0)+v
        return A(r)
    __radd__=__add__
    def __neg__(s): return A({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,A) else -Fr(o))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,A): return A({k:v*Fr(o) for k,v in s.d.items()})
        r={}
        for (w,e),v in s.d.items():
            for (w2,e2),v2 in o.d.items():
                for ww,c in norm(w+w2):
                    k=(ww,e+e2); r[k]=r.get(k,0)+v*v2*c
        return A(r)
    def __rmul__(s,o): return s*o
    def zero(s): return len(s.d)==0
def gen(l): return A({((l,),0):Fr(1)})
X,Y,Z=gen('X'),gen('Y'),gen('Z'); E=A({((),1):Fr(1)}); one=A({((),0):Fr(1)})
h,q,e=Fr(1,2),Fr(1,4),Fr(1,8)
comm=lambda a,b:a*b-b*a
assert (comm(X,Y)-X-Y).zero() and (comm(Y,Z)-Y-Z).zero() and (comm(Z,X)-Z-X).zero()
# Jacobi
assert (comm(X,comm(Y,Z))+comm(Y,comm(Z,X))+comm(Z,comm(X,Y))).zero()
E2=E*E
D=lambda L:E2-L*L
lhs=(E2-q)*X
rhs=D(X)*(h*Z+h*Y+e*Z*Z-e*Y*Y)+D(Y)*(1-h*Z+h*X-q*E2+e*Z*Z+e*X*X)+D(Z)*(-1-h*Y+h*X+q*E2-e*Y*Y-e*X*X)
print("(3.1):",(lhs-rhs).zero())
lhs=(E2-q)*E2
rhs=D(X)*(Z+h*Z*Z-h*Y*Z-q*Z*E2+e*Z*Z*Z+e*Y*Y*Z)+D(Y)*(-Z+h*Z*Z-h*X*Z+q*Z*E2-e*Z*Z*Z-e*X*X*Z)+D(Z)*(-q+E2+h*Y*Z+h*X*Z+e*Y*Y*Z-e*X*X*Z)
print("(3.2):",(lhs-rhs).zero())
# short identity: [u,v]=u-v, mu central: (u^2+mu)((v-2)^2+mu)-(v^2+mu)((u-2)^2+mu)=(4mu+1)(u-v); take mu=-E^2
for (u,v,name) in ((-X,Y,"x,y"),(-Y,Z,"y,z"),(-Z,X,"z,x")):
    assert (comm(u,v)-(u-v)).zero()
    mu=-E2
    L=(u*u+mu)*((v-2)*(v-2)+mu)-(v*v+mu)*((u-2)*(u-2)+mu)
    print("short identity",name,(L-(4*mu+1)*(u-v)).zero())
# wrong coefficient is detected
rhs=D(X)*(h*Z+h*Y+e*Z*Z-e*Y*Y)+D(Y)*(1-h*Z+h*X-q*E2+e*Z*Z+e*X*X)+D(Z)*(-1-h*Y+h*X+q*E2-e*Y*Y+e*X*X)
print("wrong sign detected:",not ((E2-q)*X-rhs).zero())
# representation by vector fields in (P,Q,R): the relations (2.1)
import sympy as sp
P,Q,R=sp.symbols('P Q R')
Lx=lambda f:P*sp.diff(f,P)-Q*sp.diff(f,Q)+(P-Q)*sp.diff(f,R)
Ly=lambda f:R*sp.diff(f,R)-P*sp.diff(f,P)+(R-P)*sp.diff(f,Q)
Lz=lambda f:Q*sp.diff(f,Q)-R*sp.diff(f,R)+(Q-R)*sp.diff(f,P)
area2=2*P*Q+2*Q*R+2*R*P-P**2-Q**2-R**2   # 16 Area^2
for f in (P**2*Q+3*R**2*P-Q*R, P*Q*R+R**3):
    assert sp.expand(Lx(Ly(f))-Ly(Lx(f))-Lx(f)-Ly(f))==0
    assert sp.expand(Ly(Lz(f))-Lz(Ly(f))-Ly(f)-Lz(f))==0
    assert sp.expand(Lz(Lx(f))-Lx(Lz(f))-Lz(f)-Lx(f))==0
print("L_v(Area^2)=0:",all(sp.expand(L(area2))==0 for L in (Lx,Ly,Lz)))
