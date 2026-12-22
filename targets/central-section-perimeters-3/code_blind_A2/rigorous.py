"""Rigorous verification of the two numerical facts used in blind_reconstruction_A2.md.
Own interval arithmetic with integers: a number is an integer multiple of 2^-96, every operation is rounded outwards. No floating point is used.
(R1)  sqrt2*A+(sqrt2-1)*cos A < sqrt(1+sin^2 A) and (pi/2) sin A/(A+cos A) > 0.57 for A=0.54.
(R2)  F(v)=8 P(v)-(6v-7(e^v-1))^2 > 0, P(v)=4v^2-2(e^v-1)-(e^{-2v}-1), for 1/4<=|v|, -0.5622<=v<=0.4516; and e^{-0.5622}<0.57, e^{0.4516}>pi/2.
(R3)  the bounds used for |v|<=1/4 (tails of the Taylor series)."""
from fractions import Fraction as Q
S=1<<96
fl=lambda a,b:a//b
ce=lambda a,b:-((-a)//b)
class I:
    def __init__(s,lo,hi=None): s.lo=lo; s.hi=lo if hi is None else hi; assert s.lo<=s.hi
    @staticmethod
    def q(a,b=None):
        a=Q(a); b=a if b is None else Q(b); return I(fl(a.numerator*S,a.denominator),ce(b.numerator*S,b.denominator))
    def __add__(s,o): o=c(o); return I(s.lo+o.lo,s.hi+o.hi)
    def __neg__(s): return I(-s.hi,-s.lo)
    def __sub__(s,o): return s+(-c(o))
    def __mul__(s,o):
        o=c(o); p=[s.lo*o.lo,s.lo*o.hi,s.hi*o.lo,s.hi*o.hi]; return I(fl(min(p),S),ce(max(p),S))
    def inv(s): assert s.lo>0; return I(fl(S*S,s.hi),ce(S*S,s.lo))
    def sq(s):
        a=min(abs(s.lo),abs(s.hi)) if s.lo*s.hi>0 else 0; b=max(abs(s.lo),abs(s.hi)); return I(fl(a*a,S),ce(b*b,S))
    __radd__=__add__; __rmul__=__mul__
    def __rsub__(s,o): return c(o)-s
    def __str__(s): return f"[{s.lo/S:.9f}, {s.hi/S:.9f}]"
def c(x): return x if isinstance(x,I) else I.q(x)
def exp0(x,n=40):                      # x: Fraction, 0<=x<=2
    t=Q(1); a=Q(1)
    for k in range(1,n+1): t=t*x/k; a+=t
    r=2*t*x/(n+1)                      # tail <= t*x/(n+1)*(1+1/2+1/4+...) since x/(n+2)<=1/2
    return I.q(a,a+r)
def ex(x): x=Q(x); return exp0(x) if x>=0 else exp0(-x).inv()
def expi(a,b): return I(ex(a).lo,ex(b).hi)      # exp on [a,b], monotone
def trig(x,n=30):                      # alternating series, 0<=x<=1
    s=Q(0);k=Q(0);t=Q(1)
    for j in range(n):
        if j%2==0: k+=t*(-1)**(j//2)
        else: s+=t*(-1)**(j//2)
        t=t*x/(j+1)
    return I.q(s-t,s+t),I.q(k-t,k+t)
def isqrt_i(x):
    from math import isqrt
    lo=isqrt(x.lo*S); hi=isqrt(x.hi*S)+1; return I(lo,hi)
def arctan_inv(m,n=60): 
    s=Q(0)
    for j in range(n): s+=Q((-1)**j,(2*j+1)*m**(2*j+1))
    e=Q(1,(2*n+1)*m**(2*n+1)); return I.q(s-e,s+e)
PI=16*arctan_inv(5)-4*arctan_inv(239)
print("pi in",PI)
A=Q(54,100); sn,cs=trig(A); r2=isqrt_i(I.q(2))
left=r2*A+(r2-1)*cs; right=isqrt_i(1+sn.sq()); print("(R1) left",left,"right",right,"left<right:",left.hi<right.lo)
r=PI*Q(1,2)*sn*(A+cs).inv(); print("     r(0.54) in",r," > 0.57:",r.lo>I.q(Q(57,100)).hi)
def F(a,b):
    v=I.q(a,b); E=expi(a,b); G=expi(-2*b,-2*a); P=4*v.sq()-2*(E-1)-(G-1)
    B=6*v-7*(E-1); return 8*P-B.sq()
def dF(a,b):                           # F'=8(8v-2e^v+2e^{-2v})-2(6v-7(e^v-1))(6-7e^v)
    v=I.q(a,b); E=expi(a,b); G=expi(-2*b,-2*a); return 8*(8*v-2*E+2*G)-2*(6*v-7*(E-1))*(6-7*E)
def check(a,b,n):
    m=None
    for j in range(n):
        p=a+(b-a)*j/n; q=a+(b-a)*(j+1)/n; mid=(p+q)/2; w=I.q(-(q-p)/2,(q-p)/2); f=F(mid,mid)+dF(p,q)*w; lo=Q(f.lo,S)
        if lo<=0: return False,None
        t=lo/max(p*p,q*q); m=t if m is None else min(m,t)
    return True,float(m)
print("(R2) F>0 on [-0.5622,-0.25]: (ok, lower bound of F/v^2) =",check(Q(-5622,10000),Q(-1,4),400))
print("     F>0 on [0.25,0.4516]:   (ok, lower bound of F/v^2) =",check(Q(1,4),Q(4516,10000),400))
print("     exp(-0.5622) in",ex(Q(-5622,10000)),"<0.57:",ex(Q(-5622,10000)).hi<I.q(Q(57,100)).lo," exp(0.4516) in",ex(Q(4516,10000)),"> pi/2:",ex(Q(4516,10000)).lo>(PI*Q(1,2)).hi)
import math
x=Q(1,4); s1=sum(Q(2+2**k,math.factorial(k))*x**(k-2) for k in range(3,30))+Q(1,10**12); s2=sum(Q(7,math.factorial(k))*x**(k-1) for k in range(2,30))+Q(1,10**12)
# tails for k>=30 are < 1e-12: (2+2^k)x^(k-2)/k! <= 32*2^-k/k!, 7x^(k-1)/k! <= 28*4^-k/k!
print("(R3) |v|<=1/4: P >= (1-s1)v^2, |6v-7(e^v-1)| <= (1+s2)|v| with s1<=",float(s1)," s2<=",float(s2),"; 8(1-s1)-(1+s2)^2 =",float(8*(1-s1)-(1+s2)**2),">0:",8*(1-s1)>(1+s2)**2)
