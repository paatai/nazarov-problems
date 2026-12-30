# Curated by Paata Ivanisvili
# common functions for the certified check (ball arithmetic, python-flint) of the inequalities of Section 9
from flint import arb, ctx
import math
from functools import lru_cache
ctx.prec=80; PI=arb.pi()
def iv(a,b): return arb((a+b)/2,(b-a)/2*(1+1e-12)+1e-18)
def lo(x): return float(x.lower())*(1-1e-15) if float(x.lower())>0 else float(x.lower())*(1+1e-15)
def hi(x): return float(x.upper())*(1+1e-15) if float(x.upper())>0 else float(x.upper())*(1-1e-15)
def a_low(D):           # lower bound of a(D)=2 sqrt(D(1+D))/(1+2D), a increasing
    if D<=0: return 0.
    D=arb(D); return lo(2*(D*(1+D)).sqrt()/(1+2*D))
def af(D): return 2*math.sqrt(D*(1+D))/(1+2*D) if D>0 else 0.
# ---------- levels: M1(z)=max_{D>=1/5}(z-D)a(D-1/10); M2(z)=max min{(z-D1)a(D1-.24)+(z-D2)a(D2-D1-.24),(z-D1)a(D2-.48)}, D2<=3
@lru_cache(None)
def best1(j): z=j/50; return max((( z-D)*af(D-.1),D) for D in [.2+i*.005 for i in range(400)] if D<=z or D==.2)[1]
def M1(z):
    if z<=.2: return 0.
    D=best1(int(z*50)); return max((z-D)*(1-1e-14),0.)*a_low(D-.1-1e-15)
@lru_cache(None)
def best2(j):
    z=j/50; b=(0,.3,1.)
    for i in range(1,80):
        D1=.24+i*.01
        for m in range(1,140):
            D2=.48+m*.02
            if D2>min(z,3.) or D2-D1<.24: continue
            v=min((z-D1)*af(D1-.24)+(z-D2)*af(D2-D1-.24),(z-D1)*af(D2-.48))
            if v>b[0]: b=(v,D1,D2)
    return b[1:]
def M2(z):
    if z<=1.: return 0.
    D1,D2=best2(int(z*50)); f=1-1e-14; e=1e-14; return min((z-D1)*f*a_low(D1-.24-e)+(z-D2)*f*a_low(D2-D1-.24-e),(z-D1)*f*a_low(D2-.48-e))*(1-1e-14)
# ---------- lower bound of H_N = min_x (1/2-(1-q)/2 cos x)/om(x), om(x)=(2/pi)arctan(rho tan(pi/4+x/2)), rho^2=(q+k)/(1+k); q>=q1, rho<=r
def HNf(q,r,N=3000):
    best=1e9
    for i in range(N):
        x=(i/N)**2*1.57; best=min(best,(.5-(1-q)/2*math.cos(x))/((2/math.pi)*math.atan(r*math.tan(math.pi/4+x/2))))
    return best
@lru_cache(None)
def HNlow(q1,r,rel=.004):
    T=min(HNf(q1,r,400),.5)*(1-rel); st=[(1.57*i/40,1.57*(i+1)/40) for i in range(40)]; q=arb(q1); R=arb(r)
    while st:
        x1,x2=st.pop(); num=(1-(1-q)*arb(x1).cos())/2; om=(2/PI)*(R*(PI/4+arb(x2)/2).tan()).atan() if x2<1.5699 else arb(1)
        if num/om>T: continue
        assert x2-x1>1e-7,(q1,r,x1,T); m=(x1+x2)/2; st+=[(x1,m),(m,x2)]
    assert (1-(1-q)*arb(1.57).cos())/2>T      # x in [1.57,pi/2]: om<=1
    return T
