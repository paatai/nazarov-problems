# Curated by Paata Ivanisvili
# SU(4) on R^15, exact checks for constructor_A16.md (rational arithmetic, no floating point).
# (1) Theta_tau(x) := l0[ u -> f_0^(u)(x) - f_{tau S(u)}^(u)(x) ] = sqrt2 * Psi_tau(x);  (2) the density k(x) of <x,gq> at 0;  (3) f = P/(60 sqrt2 D).
import itertools, random
from fractions import Fraction as Fr
from math import factorial
perms=list(itertools.permutations(range(4)))
def sgn(p): return -1 if sum(1 for i in range(4) for j in range(i) if p[j]>p[i])%2 else 1
ORD=6                      # power series in (s,y) up to total degree ORD
def mul(A,B,O=ORD):
    C={}
    for (i,j),x in A.items():
        for (k,l),y in B.items():
            if i+k+j+l<=O: C[(i+k,j+l)]=C.get((i+k,j+l),0)+x*y
    return C
def add(A,B,c=1):
    C=dict(A)
    for k,v in B.items(): C[k]=C.get(k,0)+c*v
    return C
def power(A,n,O=ORD):
    R={(0,0):Fr(1)}
    for _ in range(n): R=mul(R,A,O)
    return R
def inv(A,O=ORD):
    a0=A[(0,0)]; B={k:-v/a0 for k,v in A.items() if k!=(0,0)}; R={(0,0):Fr(1)}; T={(0,0):Fr(1)}
    for _ in range(O): T=mul(T,B,O); R=add(R,T)
    return {k:v/a0 for k,v in R.items()}
def binom_pow(e,O=ORD):
    # (1+2s^2+y^2)^e , e rational
    Z={(2,0):Fr(2),(0,2):Fr(1)}; R={(0,0):Fr(1)}; T={(0,0):Fr(1)}; c=Fr(1)
    for m in range(1,O//2+1): T=mul(T,Z,O); c=c*(e-m+1)/m; R=add(R,T,c)
    return R
def xvec(a,b,c):
    v=[a+b+c,b+c,c,Fr(0)]; m=sum(v)/4; return [t-m for t in v]
def vand(x):
    r=Fr(1)
    for i in range(4):
        for j in range(i+1,4): r*=x[i]-x[j]
    return r
def fseries(x,tau):
    # f_{tau s}^{(u)}(x), u=(1+s,-s+y,-s-y,-1+s): power series in s,y ;  f=(12/(7! pi(x) pi(u))) sum det(w) |<x,wu>-t| (<x,wu>-t)^6
    N={}
    for p in perms:
        # w permutes the entries of u: <x,wu>=sum x_i u_{p(i)} ; u_j = u0_j+s*us_j+y*uy_j
        u0=(1,0,0,-1); us=(1,-1,-1,1); uy=(0,1,-1,0)
        z0=sum(x[i]*u0[p[i]] for i in range(4)); z=dict([((0,0),z0),((1,0),sum(x[i]*us[p[i]] for i in range(4))-tau),((0,1),sum(x[i]*uy[p[i]] for i in range(4)))])
        assert z0!=0; N=add(N,power(z,7,ORD+1),sgn(p)*(1 if z0>0 else -1))
    # divide by y
    for (i,j),v in N.items():
        if j==0: assert v==0
    N={(i,j-1):v for (i,j),v in N.items() if j>0}
    # pi(u)/y = 4[(1+2s)^2-y^2][(1-2s)^2-y^2]
    A=add(mul({(0,0):Fr(1),(1,0):Fr(2)},{(0,0):Fr(1),(1,0):Fr(2)}),{(0,2):Fr(-1)}); B=add(mul({(0,0):Fr(1),(1,0):Fr(-2)},{(0,0):Fr(1),(1,0):Fr(-2)}),{(0,2):Fr(-1)})
    R=mul(N,inv(mul(A,B))); c=Fr(12,factorial(7))/vand(x)/4; return {k:v*c for k,v in R.items()}
def coeffs(Wt):
    # Wt(s,y)= sum w'_ij s^i y^j (1+2s^2+y^2)^((1-i-j)/2) ; returns w' up to order 4
    w={}; R=dict(Wt)
    for d in range(5):
        for i in range(d+1):
            j=d-i; v=R.get((i,j),Fr(0)); w[(i,j)]=v
            if v: R=add(R,mul({(i,j):v},binom_pow(Fr(1-i-j,2))),-1)
    return w
def l0sqrt2(w): # sqrt2 * l0 ,  w_ij = w'_ij 2^((i+j-1)/2)
    return Fr(1425,2)*w[(0,0)]-51*2*w[(2,0)]-57*2*w[(0,2)]+3*4*w[(4,0)]-3*4*w[(2,2)]+15*4*w[(0,4)]
def D(a,b,c): return (a+b)*(b+c)*(a+b+c)
def P(a,b,c): return (15*a*a+25*a*b+20*a*c+20*b*b+25*b*c+15*c*c)*(a+b)*(b+c)-2*b**4
def Psi(a,b,c,t): return (24*t*(a-c)*(2*a*b+a*c+2*b*b+2*b*c)+12*t**2*(a*a+c*c+3*a*c+6*b*(a+b+c))+12*t**3*(a-c)+3*t**4)/D(a,b,c)
def kdens(x):
    # coefficient of t^2 in E|<x,gu>-t| for u=(1,0,0,-1) (|u|=sqrt2): (12/(7! pi(x) pi(u))) sum det(w) sgn (z-t)^7, limit y->0
    N0=N1=Fr(0)
    for p in perms:
        u0=(1,0,0,-1); uy=(0,1,-1,0); z0=sum(x[i]*u0[p[i]] for i in range(4)); zy=sum(x[i]*uy[p[i]] for i in range(4)); e=sgn(p)*(1 if z0>0 else -1)
        N0+=e*21*z0**5; N1+=e*21*5*z0**4*zy
    assert N0==0
    return Fr(12,factorial(7))*N1/(vand(x)*4)
if __name__=="__main__":
    # pi(x)*l0(...) is a homogeneous polynomial of degree 7 in (a,b,c,tau) and of degree <=4 in tau: with c=1 it is determined by its values on an 8 x 8 x 5 grid.
    ok1=ok3=ok0=okk=okl=True; n=0; Cst=None
    for a in range(1,9):
        for b in range(1,9):
            x=xvec(Fr(a),Fr(b),Fr(1)); W0=fseries(x,Fr(0)); ok3&=(W0[(0,0)]==P(a,b,1)/(60*D(Fr(a),b,1)))     # sqrt2 f = P/(60 D)
            lin=l0sqrt2(coeffs(W0))/(3*a+4*b+3); Cst=lin if Cst is None else Cst; okl&=(lin==Cst)                  # l0(f_0^(u)(x)) is linear on the chamber
            okk&=(kdens(x)==Fr(2*b*b+3*(a*b+b+a),2)/D(a,b,1))                                                      # k=(2b^2+3(ab+bc+ca))/(2D) for u=(1,0,0,-1)
            for tau in range(-2,3):
                W=add(W0,fseries(x,Fr(tau)),-1); w=coeffs(W); ok1&=(l0sqrt2(w)==2*Psi(Fr(a),Fr(b),Fr(1),Fr(tau))); ok0&=(w[(0,0)]==0); n+=1
    print("grid points:",n); print("l0(f_0-f_{tau s}) = sqrt2 Psi_tau on the grid (hence identically):",ok1); print("sqrt2 l0(f_0^(u)(x)) = C (3a+4b+3c) on the grid with C =",Cst,":",okl); print("f = P/(60 sqrt2 D) on the grid:",ok3); print("coefficient of t^2 = (2b^2+3(ab+bc+ca))/(2D) for u=(1,0,0,-1) on the grid:",okk); print("order zero coefficient vanishes:",ok0)
    random.seed(1); ok=True
    for _ in range(6):
        a,b,c=[Fr(random.randint(1,40),random.randint(1,9)) for _ in range(3)]; tau=Fr(random.randint(-30,30),random.randint(1,7)); x=xvec(a,b,c)
        ok&=(l0sqrt2(coeffs(add(fseries(x,Fr(0)),fseries(x,tau),-1)))==2*Psi(a,b,c,tau))
    print("the same at 6 random rational points:",ok)
