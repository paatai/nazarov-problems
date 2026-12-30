# Curated by Paata Ivanisvili
# Certificate for PLANE_1.md, Part A, Proposition A10: c(K)_u < 0.42788 for planar convex bodies with R = 1. Program of a second reader; the pieces of the range of S overlap.
# From Lemmas A2, A8 (tau = 0) and A6 (chi = psi): Om(S) = R(-S)+R(S)+(2/3)S^2 sqrt(1-S^2) < 0 at G = 0.42788 for 0 <= S <= 2-3G. Ball arithmetic (python-flint), a few seconds.
from flint import arb, ctx
ctx.prec=80
class T2:
    def __init__(s,v,d=0,e=0): s.v,s.d,s.e=arb(v),arb(d),arb(e)
    def __add__(s,o): return T2(s.v+o.v,s.d+o.d,s.e+o.e) if isinstance(o,T2) else T2(s.v+o,s.d,s.e)
    __radd__=__add__
    def __neg__(s): return T2(-s.v,-s.d,-s.e)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o): return T2(s.v*o.v,s.d*o.v+s.v*o.d,s.e*o.v+2*s.d*o.d+s.v*o.e) if isinstance(o,T2) else T2(s.v*o,s.d*o,s.e*o)
    __rmul__=__mul__
def sqrtT(x): r=x.v.sqrt(); a,b=1/(2*r),-1/(4*r*x.v); return T2(r,a*x.d,b*x.d*x.d+a*x.e)
def acosT(x): r=(1-x.v*x.v).sqrt(); a,b=-1/r,-x.v/(r*r*r); return T2(x.v.acos(),a*x.d,b*x.d*x.d+a*x.e)
G=arb('0.42788')
def cap(y): r=sqrtT(1-y*y); return r*r*r*(arb(1)/3)-G*((acosT(y)-y*r)*(arb(1)/2))      # int_y^1 (t-G) sqrt(1-t^2) dt
def R(s,below): 
    if below: a=G-s; return cap((3*G-s)*(arb(1)/2))-(arb(3)/8)*(a*a*sqrtT(1-s*s))
    return cap(s)
def Om(S,below): return R(-S,True)+R(S,below)+(arb(2)/3)*(S*S*sqrtT(1-S*S))
z=T2(0,1,0); o=Om(z,True); print('Om(0) =',o.v.str(8),' Om\'(0) =',o.d.str(5),' Om\'\'(0) =',o.e.str(6))
ok=True; w=-9
for i in range(40):
    x=T2((arb(i)/400).union(arb(i+1)/400),1,0); q=Om(x,True); ok=ok and bool(q.e<0); w=max(w,float(q.e.upper()))
print("Om''<0 on [0,.1]:",ok,'max',round(w,3))
# S from .0999 to .71635 (2-3G=.71636): values, mean value form; the cap argument (3G+S)/2 <= 1
import math
ok2=True; m=-9; n=620; a,b=.0999,.71635
for i in range(n):
    l,h=a+(b-a)*i/n,a+(b-a)*(i+1)/n; c=(l+h)/2; I=arb(l).union(arb(h)); 
    for below in ([True] if h<.42788 else [False] if l>.42788 else [True,False]):
        try: v=Om(T2(c,1,0),below).v+Om(T2(I,1,0),below).d*arb(0,(h-l)/2*1.000001)
        except Exception: v=arb(9)
        good=bool(v<0); ok2=ok2 and good; m=max(m,float(v.upper())) if v.is_finite() else 9
print('Om<0 on [.0999,.71635]:',ok2,'max',m)
# the rest [.7163, 2-3G=.71636]: cap argument near 1: use cap <= int_y^1 t sqrt(1-t^2)
y=(3*G+arb('0.7163'))/2; S=arb('0.7163').union(arb('0.71636')); r=(1-y*y).sqrt(); up=r**3/3-(arb(3)/8)*(G+S)**2*(1-S*S).sqrt()+((1-S*S).sqrt()**3/3-G*((S.acos()-S*(1-S*S).sqrt())/2))+(arb(2)/3)*S*S*(1-S*S).sqrt()
ok3=bool(up<0); print('last piece: upper bound',up.str(6),ok3)
good=bool(o.v<0) and ok and ok2 and ok3                      # o.v = Om(0); Om'(0) = 0 because Om is even near 0
print('all parts proved' if good else 'NOT PROVED'); raise SystemExit(0 if good else 1)
