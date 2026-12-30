# Curated by Paata Ivanisvili
# Exact check (fractions only) of the certificate for E|beta tau|^2 <= B n, isotropic even log-concave laws:   B = 1 + J.
# x = tau, y = beta.  Constraint functions (all have mean >= 0 or = 0 for the spectral measure pi of (tau,beta)):
#  P1(p1,p2,q,k0,k1) = G + 2qH(x-y) + q^2 y(x-y) - 2f^2 + 2(f-k0(xy-1)-k1(x-y))^2,  H=p1 x+p2 x^2/2, G=p1^2x^2/3+p1p2x^3/2+p2^2x^4/5, f=H+qy   (p1p2>=0)
#  P2(v0,v1,k0,k1)   = Phi(y)(x-y) - 2Psi^2 + 2(Psi-k0(xy-1)-k1(x-y))^2,  Psi=v0 y+v1 y^2/2, Phi=v0^2y+v0v1y^2+v1^2y^3/3
#  P3(p1,p2,q,k0)    = G + 2qH(x-y) + q^2 y(x-y) - 2(f-k0)^2 + 2x(p1+p2x/2+q-k0y)^2                                        (p1p2>=0)
#  xy-1, x-y: mean 0 ;  1-x: mean >= 0
# Identity to check:  B - x^2y^2 = a(xy-1)+b(x-y)+de(1-x)+<Q1,P1>+<Q2,P2>+<Q3,P3>+[..]Q4[..]+x[..]Q5[..]+y[..]Q6[..]+xy[..]Q7[..]
import json, sys
from fractions import Fraction as F
def P(**k): return {tuple(map(int,(s[1],s[3]))):F(v) for s,v in k.items() if v!=0}   # x1y0=...
def add(*t):
    R={}
    for c,p in t:
        for m,v in p.items(): R[m]=R.get(m,F(0))+F(c)*v
    return {m:v for m,v in R.items() if v!=0}
def mul(*t):
    R={(0,0):F(1)}
    for p in t:
        S={}
        for a,c in R.items():
            for b,d in p.items(): k=(a[0]+b[0],a[1]+b[1]); S[k]=S.get(k,F(0))+c*d
        R=S
    return {m:v for m,v in R.items() if v!=0}
one,x,y=P(x0y0=1),P(x1y0=1),P(x0y1=1); D=add((1,x),(-1,y)); Z=add((1,mul(x,y)),(-1,one)); sq=lambda p: mul(p,p)
def GH(p1,p2): return add((F(p1*p1)/3,mul(x,x)),(F(p1*p2)/2,mul(x,x,x)),(F(p2*p2)/5,mul(x,x,x,x))), add((p1,x),(F(p2)/2,mul(x,x)))
def P1(p1,p2,q,k0,k1): G,H=GH(p1,p2); f=add((1,H),(q,y)); return add((1,G),(2*q,mul(H,D)),(q*q,mul(y,D)),(-2,sq(f)),(2,sq(add((1,f),(-k0,Z),(-k1,D)))))
def P2(v0,v1,k0,k1): Ps=add((v0,y),(F(v1)/2,mul(y,y))); Ph=add((v0*v0,y),(v0*v1,mul(y,y)),(F(v1*v1)/3,mul(y,y,y))); return add((1,mul(Ph,D)),(-2,sq(Ps)),(2,sq(add((1,Ps),(-k0,Z),(-k1,D)))))
def P3(p1,p2,q,k0): G,H=GH(p1,p2); f=add((1,H),(q,y),(-k0,one)); return add((1,G),(2*q,mul(H,D)),(q*q,mul(y,D)),(-2,sq(f)),(2,mul(x,sq(add((p1+q,one),(F(p2)/2,x),(-k0,y))))))
def form(fun,n):   # matrix of the quadratic form theta -> fun(theta)
    e=lambda *I: [sum(1 for i in I if i==k) for k in range(n)]; M=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(n): M[i][j]=fun(*e(i)) if i==j else add((F(1,2),fun(*e(i,j))),(F(-1,2),fun(*e(i))),(F(-1,2),fun(*e(j))))
    return M
b6=[one,x,y,mul(x,x),mul(x,y),mul(y,y)]; b3=[one,x,y]
BL=[form(P1,5),form(P2,4),form(P3,4)]+[[[mul(w,s,t) for t in bb] for s in bb] for w,bb in ((one,b6),(x,b3),(y,b3),(mul(x,y),b3))]
def load(c): f=F; return dict(B=f(c['B']),a=f(c['a']),b=f(c['b']),de=f(c['de']),Q=[[[f(v) for v in r] for r in q] for q in c['Q']])
def residual(C):
    T=[(-C['B'],one),(1,mul(x,x,y,y)),(C['a'],Z),(C['b'],D),(C['de'],add((1,one),(-1,x)))]
    for M,q in zip(BL,C['Q']): T+=[(q[i][j],M[i][j]) for i in range(len(M)) for j in range(len(M))]
    return add(*T)
def posdef(A):   # exact LDL^T, all pivots > 0
    A=[r[:] for r in A]; n=len(A)
    for k in range(n):
        if A[k][k]<=0: return False
        for i in range(k+1,n):
            m=A[i][k]/A[k][k]
            for j in range(k,n): A[i][j]-=m*A[k][j]
    return True
if __name__=="__main__":
    C=load(json.load(open(sys.argv[1]))); Q=C['Q']; ok=[len(q) for q in Q]==[5,4,4,6,3,3,3]
    ok&=all(len(r)==len(q) for q in Q for r in q) and all(q[i][j]==q[j][i] for q in Q for i in range(len(q)) for j in range(len(q))); print('symmetric:',ok)
    p=[posdef(q) for q in Q]; print('positive definite:',p); s=Q[0][0][1]>=0 and Q[2][0][1]>=0 and C['de']>=0; print('signs:',s); r=residual(C); print('identity exact:',not r)
    good=ok and all(p) and s and not r; B=C['B']
    print(('PROVED: ' if good else 'FAILED: ')+'E|beta tau|^2 <= (%s) n = %s n;  c_e = 4B = %s;  72(B-1) = %s'%(B,float(B),float(4*B),float(72*(B-1))))
