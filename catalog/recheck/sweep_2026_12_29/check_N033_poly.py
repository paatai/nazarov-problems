# Curated by Paata Ivanisvili
# own implementation of the polynomial tests of Section 6 (exact arithmetic)
from fractions import Fraction as F
from math import comb, lcm
import time, sys
def add(p,q,c=1):
    r=dict(p)
    for k,v in q.items():
        s=r.get(k,0)+c*v
        if s: r[k]=s
        else: r.pop(k,None)
    return r
def mul(p,q):
    r={}
    for (i,j),v in p.items():
        for (k,l),w in q.items():
            t=(i+k,j+l); r[t]=r.get(t,0)+v*w
    return {k:v for k,v in r.items() if v}
def sc(p,c): return {k:v*c for k,v in p.items()}
def con(c): return {(0,0):F(c)}
def pw(p,n):
    r=con(1)
    while n:
        if n&1: r=mul(r,p)
        p=mul(p,p); n>>=1
    return r
def M(*a):
    r=con(1)
    for x in a: r=mul(r,x)
    return r
X={(1,0):F(1)}; Y={(0,1):F(1)}
def minus(a,b): return add(a,b,-1)
u=sc(X,F(423,1000)); one=con(1)
A0=minus(one,u)
zm=add(add(con(F(78,100)),sc(u,F(42,100))),sc(mul(u,u),F(4,5)))
def basic(z):
    H1=mul(u,z); B0=add(A0,sc(H1,2)); d=add(one,sc(mul(H1,H1),3)); U=add(one,sc(mul(B0,H1),3)); V=minus(one,sc(mul(A0,H1),3))
    return H1,B0,d,U,V
def test(name,p,n=1,exp=None):
    i0=min(k[0] for k in p); j0=min(k[1] for k in p)
    den=1
    for v in p.values(): den=lcm(den,F(v).denominator)
    C={(i-i0,j-j0):int(v*den) for (i,j),v in p.items()}
    D=max(k[0] for k in C); E=max(k[1] for k in C)
    def change(C,n,k):
        Mx=max(i for i,j in C); T={}
        for (i,j),c in C.items():
            for h in range(i+1):
                v=c*n**(Mx-i)*comb(i,h)*k**(i-h)
                if v==0: continue
                for r in range(Mx-h+1):
                    T[(j,h+r)]=T.get((j,h+r),0)+v*comb(Mx-h,r)
        return {a:b for a,b in T.items() if b}
    ok=True; neg=0; zc=0
    for k in range(n):
        for l in range(n):
            T=change(change(C,n,k),n,l)
            neg+=sum(1 for v in T.values() if v<0)
            for i in (0,D):
                for j in (0,E):
                    if T.get((i,j),0)<=0: zc+=1
    print(f'{name:12s} factor X^{i0}Y^{j0} bidegree ({D},{E}) subdivisions {n}: negative {neg}, bad corners {zc}', 'OK' if neg==0 and zc==0 else 'FAIL', '' if exp is None else ('as printed' if exp==(i0,j0,D,E) else 'PRINTED '+str(exp)))
    sys.stdout.flush()
# --- first table: the band z=z_- + .04 Y
z=add(zm,sc(Y,F(1,25))); H1,B0,d,U,V=basic(z)
l=sc(M(d,d,U),2); r=sc(M(d,d,V),2); um2=minus(u,con(2)); z2=mul(z,z)
p=sc(mul(z2, add(add(add(add(add(sc(mul(A0,um2),3),sc(M(A0,A0,u,u,pw(z,3)),18),-1),sc(M(A0,A0,z),3)),sc(M(A0,pw(u,3),pw(z,4)),36),-1),sc(M(A0,u,z2),12),-1),z,-1)),-1)
q=sc(M(z2,add(A0,H1),add(add(um2,sc(mul(A0,z),2)),sc(mul(u,z2),2),-1)),3)
wb=con(0)
for t,c in ((mul(A0,um2),3),(M(A0,A0,u,u,pw(z,3)),18),(M(A0,A0,z),15),(M(A0,pw(u,3),pw(z,4)),36),(M(A0,u,z2),12),(M(u,u,pw(z,3)),-12),(z,-5)): wb=add(wb,t,c)
w=sc(mul(z2,wb),-1)
S=add(A0,H1); S2=mul(S,S)
t0=time.time()
test('V',V,1,(0,0,4,1))
test('d-(..)^2',minus(d,S2),1,(1,0,5,2))
test('k<1/2',minus(S2,mul(d,pw(minus(one,sc(u,F(1,2))),2))),1,(1,0,7,2))
test('4d^3-U^2',minus(sc(pw(d,3),4),mul(U,U)),1,(0,0,18,6))
test('p-17l/25',minus(p,sc(l,F(17,25))),1,(0,0,18,6))
test('q+l/2',add(q,sc(l,F(1,2))),1,(0,0,18,6))
test('-q-l/5',sc(add(q,sc(l,F(1,5))),-1),1,(0,0,18,6))
test('-w-..r',sc(add(w,sc(r,F(3,10)+F(5,32))),-1),1,(0,0,16,6))
test('(8)',minus(M(minus(sc(l,F(35,16)),p),sc(add(w,sc(r,F(5,32))),-1),l,V),M(q,q,r,U)),1,(0,0,56,19))
# --- second table
def logs(z):
    H1,B0,d,U,V=basic(z)
    c=add(minus(one,z),sc(M(u,z,z),F(3,2))); e=add(one,sc(mul(H1,H1),F(6,5)))
    g=minus(d,one); f=add(d,one); f2=mul(f,f); g2=mul(g,g); fg=minus(f2,g2)
    J0=minus(sc(M(g,fg),-3),pw(g,3)); D0=mul(f,fg); J1=minus(sc(M(g,f2),-3),pw(g,3)); D1=pw(f,3)
    S2=pw(add(A0,H1),2)
    Z=lambda J,D,v: add(mul(J,d),sc(mul(minus(M(v,v,d),S2),D),F(3,2)))
    return H1,B0,d,U,V,c,e,J0,D0,J1,D1,Z
u4=pw(u,4)
z=sc(Y,F(1,2)); H1,B0,d,U,V,c,e,J0,D0,J1,D1,Z=logs(z)
w1=minus(U,one); v=add(U,one); L=add(sc(M(w1,v,v),2),sc(pw(w1,3),F(2,3))); v3=pw(v,3); e4=pw(e,4); c4=pw(c,4)
test('P',add(mul(add(M(L,D0,d),mul(Z(J0,D0,A0),v3)),e4),sc(M(u4,minus(e4,c4),v3,D0,d),F(17,100)*9)),1,(4,1,20,21))
def Lser(V):
    w=minus(one,V); v=add(one,V); L=con(0)
    for j in (1,3,5,7,9): L=add(L,M(pw(w,j),pw(v,9-j)),F(-2,j))
    vw=minus(mul(v,v),mul(w,w)); return w,v,L,minus(mul(L,vw),sc(pw(w,11),F(2,11))),mul(pw(v,9),vw)
z=add(con(F(1,2)),mul(minus(zm,con(F(1,2))),Y)); H1,B0,d,U,V,c,e,J0,D0,J1,D1,Z=logs(z)
w2,v2,L,L0,E0=Lser(V); e4=pw(e,4); c4=pw(c,4)
test('R-',minus(mul(add(M(L0,D0,d),mul(Z(J0,D0,B0),E0)),e4),sc(M(u4,c4,E0,D0,d),F(5,8)*9)),1,(4,0,84,26))
z=add(zm,con(F(1,25))); H1,B0,d,U,V,c,e,J0,D0,J1,D1,Z=logs(z); w2,v2,L,L0,E0=Lser(V)
test('R+',sc(add(M(L,D1,d),mul(Z(J1,D1,B0),pw(v2,9))),-1),1,(4,0,62,0))
x=sc(X,F(49,100)); y=sc(Y,2); y1=add(one,y); y14=pw(y1,4); DD=add(sc(x,4),pw(minus(y1,x),2)); n=sc(mul(x,y),4); x1=add(one,x)
test('S',minus(mul(minus(mul(x,y14),sc(M(x,x,x1),F(4,3))),mul(sc(DD,2),add(DD,n))),sc(M(n,add(sc(DD,2),n),x1,y14),F(77,100))),2,(1,0,6,8))
a=add(con(F(7,10)),sc(X,F(3,10)))
for H0,lo,p0 in ((F(3,4),F(1),F(5,4)),(F(1),F(116,100),F(1415,1000)),(F(143,100),F(12,10),F(1745,1000))):
    d0=1+H0**2; assert p0**2>=d0
    r=add(sc(minus(pw(add(a,con(H0)),2),con(d0)),1/(2*d0)),con(F(5,8)*(F(1733,1000)-lo)**4))
    s=con(0); f=1
    for j in range(8):
        if j: f*=j
        s=add(s,pw(r,j),F((-1)**j,f))
    G=minus(M(sc(add(one,sc(add(a,con(2*H0)),H0)),F(19,25)),pw(add(one,mul(a,a)),2),s),sc(a,2*d0*p0))
    test('G H0=%s'%H0,G,1,(0,0,19,0))
print('time',round(time.time()-t0,1))
