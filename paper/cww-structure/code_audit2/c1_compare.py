# Curated by Paata Ivanisvili
# compare the closed formulas A, B of four_points.py with mixed derivatives of Theta_R, Theta_P computed by numerical differentiation (mpmath)
import sys, random; sys.path.insert(0,'/tmp/cww/code')
from mpmath import mp, mpf, sqrt, log, diff, nstr
mp.dps=50
import four_points as F
from flint import arb, ctx
def M(a,b): return (a+b)/sqrt(4+(b-a)**2)
def R(a,b):
    h=(b-a)/2; d=1+h*h; m2=((a+b)/2)**2/d; return log(1-a*h)-mpf(3)/2*log(d)+(b*b-m2)/2
def P(a,b):
    h=(b-a)/2; d=1+h*h; m2=((a+b)/2)**2/d; return log(1+b*h)-mpf(3)/2*log(d)+(a*a-m2)/2
TR=lambda a,b,e: R(a,e)+R(M(a,b),M(a,e))-R(a,M(b,e))-R(b,e)
TP=lambda a,b,e: P(a,b)+P(M(a,b),e)-P(a,e)-P(M(a,e),M(b,e))
random.seed(11); worst=0; mnA=mnB=9
ctx.prec=200
for k in range(60):
    T=mpf(random.uniform(.02,.7320508)); y=mpf(random.uniform(0,.95)); t=mpf(random.uniform(0.02,.98))
    s3=sqrt(mpf(3)); a=s3-T; e=s3-T*y; b=a+t*(e-a); h=(e-a)/2
    A=-diff(lambda x,z:TR(x,b,z),(a,e),(1,1))/(T*h); B=-diff(lambda x,z:TP(x,b,z),(a,e),(1,1))/(T*h)
    Ap,Bp=F.AB(arb(str(T)),arb(str(y)),arb(str(t)))
    dA=abs(A-mpf(Ap.mid().str(40,radius=False))); dB=abs(B-mpf(Bp.mid().str(40,radius=False))); worst=max(worst,dA,dB); mnA=min(mnA,A); mnB=min(mnB,B)
print("max |A-A_prog|,|B-B_prog| at 60 random points:",nstr(worst,3)," min A,B seen:",nstr(mnA,6),nstr(mnB,6))
# grid minimum of A,B in floating point via the program's formulas (points) to see the margin
import itertools
ctx.prec=64; mA=mB=(9,)
for T,y,t in itertools.product([i*.7320508/12 for i in range(13)],[i/12 for i in range(13)],[i/12 for i in range(13)]):
    A,B=F.AB(arb(T),arb(y),arb(t)); A=float(A.mid());B=float(B.mid()); mA=min(mA,(A,T,y,t)); mB=min(mB,(B,T,y,t))
print("grid minima:",mA,mB)
