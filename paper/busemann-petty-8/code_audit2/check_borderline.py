# Independent check of Proposition 4.9: exact rational arithmetic for fixed n, own expansion (evidence for the symbolic program).
from fractions import Fraction as F
import sys
O=4
def padd(p,q):
    r=dict(p)
    for k,v in q.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def pmul(p,q):
    r={}
    for a,v in p.items():
        for b,w in q.items(): r[a+b]=r.get(a+b,0)+v*w
    return {k:v for k,v in r.items() if v}
def ps(c,p): return {k:c*v for k,v in p.items()} if c else {}
class S:                                               # truncated series in t with polynomial coefficients in x
    def __init__(s,c): s.c=(c+[{}]*(O+1))[:O+1]
    def __add__(s,o): return S([padd(a,b) for a,b in zip(s.c,o.c)])
    def __mul__(s,o):
        if not isinstance(o,S): return S([ps(o,a) for a in s.c])
        r=[{} for _ in range(O+1)]
        for i in range(O+1):
            for j in range(O+1-i): r[i+j]=padd(r[i+j],pmul(s.c[i],o.c[j]))
        return S(r)
    def map(s,f): return S([f(a) for a in s.c])
one=S([{0:F(1)}])
def exp(s):
    r,p=one,one
    for k in range(1,O+1): p=p*s*F(1,k); r=r+p
    return r
def log1(s):                                           # log of 1+...
    u=s+one*F(-1); r=S([{}]); p=one
    for k in range(1,O+1): p=p*u; r=r+p*F((-1)**(k+1),k)
    return r
def dfac(k,s):
    r=F(1)
    for j in range(k): r*=F(2*j+1,s+2*j)
    return r
def deficit(f,n):
    d=lambda p:{a-1:v*a for a,v in p.items() if a}
    f1=f.map(d); f2=f1.map(d); X=S([{1:F(1)}]); W=S([{0:F(1),2:F(-1)}])
    A=one+X*f1; Bb=A+W*(f2*F(-1)+f1*f1); P=exp(f*F(-n))*Bb
    for _ in range(n-2): P=P*A
    mean=lambda s:S([{0:sum(v*dfac(a//2,n) for a,v in p.items() if a%2==0)} for p in s.c])
    L=log1(mean(exp(f*F(n))))+log1(mean(P)); return [-p.get(0,F(0)) for p in L.c]
def I(f,n):
    def R(p):
        r={}
        for a,v in p.items():
            q={0:F(1)}
            for _ in range(a//2): q=pmul(q,{0:F(1),2:F(-1)})
            r=padd(r,ps(v*dfac(a//2,n-1),q))
        return r
    return log1(exp(f*F(n-1)).map(R))
def pn(n): return 27*n**10+1676*n**9+31974*n**8+316536*n**7+1807815*n**6+6059684*n**5+11431896*n**4+10201144*n**3+881728*n**2-4087680*n-2150400
for n in (3,4,5,6,7,8,12,20,41,60):
    b=F(-8*(n*n-4*n-7),(n+1)*(n+12)); f=S([{},{4:F(1)},{6:b}]); D=deficit(f,n); E=deficit(I(f,n),n); c=F(9,(n+1)**2)
    dif=[u-c*v for u,v in zip(E,D)]
    g=F(5184*(n-1)*(n-2)*pn(n),(n+1)**3*(n+2)**4*(n+3)*(n+4)**2*(n+5)*(n+6)**2*(n+8)*(n+10)*(n+12)**2*(n+14)); a=F(24*(n-1)*(n+1),(n+2)**2*(n+4)*(n+6))
    print(n,'a ok',D[2]==a,'orders 0-3 vanish',D[:2]==[0,0] and dif[:4]==[0]*4,'gamma ok',dif[4]==g,'gamma>0',g>0,flush=True)
