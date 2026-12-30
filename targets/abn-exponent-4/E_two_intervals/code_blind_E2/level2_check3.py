# Curated by Paata Ivanisvili
# Level 2 check 3 (see section 10 of n131_E2_blind_reconstruction.md)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from k7 import *
import numpy as np
# u_Sigma on Sigma_2 at distance s from the left end of the gap (elliptic integral), via mpmath for accuracy
from mpmath import mp, mpf, quad, sqrt, asinh, sinh
mp.dps=30
def uS(q,k,pts):
    s1=1-q
    g1=lambda j,t: 2*(-k*sinh(t)**2)**j/sqrt((s1-k*sinh(t)**2)*(k+q+k*sinh(t)**2)); h1=lambda j,r: 2*(-(s1-r*r))**j/sqrt((s1-r*r)*(k+s1-r*r)*(k+q+s1-r*r))
    I1=[quad(lambda t:g1(j,t),mp.linspace(0,asinh(sqrt(s1/2/k)),9))+quad(lambda r:h1(j,r),[0,sqrt(s1/2)]) for j in range(3)]
    g2=lambda j,t: 2*(k+k*sinh(t)**2)**j/sqrt((q-k*sinh(t)**2)*(s1+k+k*sinh(t)**2)); h2=lambda j,r: 2*(k+q-r*r)**j/sqrt((q-r*r)*(k+q-r*r)*(s1+k+q-r*r))
    A=lambda j,S: quad(lambda t:g2(j,t),mp.linspace(0,asinh(sqrt(S/k)),9))
    I2=[A(j,q/2)+quad(lambda r:h2(j,r),[0,sqrt(q/2)]) for j in range(3)]
    det=I1[1]*I2[0]-I1[0]*I2[1]; al=(-I1[2]*I2[0]+I2[2]*I1[0])/det; be=(-I1[1]*I2[2]+I2[1]*I1[2])/det
    return [abs(A(2,S)+al*A(1,S)+be*A(0,S)) for S in pts]
for q in [mpf('.01'),mpf('.05'),mpf('.0999')]:
    for R in [mpf(10)**6,mpf(10)**8]:
        k=q/R; pts=[q/1000,q/100,q/16,q/8,q/4]; u=uS(q,k,pts); ell=mpf('1.0421')/mp.log(37.5*R+50)
        print('q',float(q),'R',float(R),'(U-u)/sqrt q at s=q/1000..q/4:',[round(float((sqrt((1-q+k+S)*(q-S))-v)/sqrt(q)),4) for S,v in zip(pts,u)],' bound ell =',round(float(ell),4))
# (NEW) for q=1/2: adversarial S, N up to 5
from testC import *
rng=np.random.default_rng(5); w=(0,None)
for t in range(60):
    N=int(rng.integers(2,6)); k=float(10**rng.uniform(-1,.7)); per=1/(k+.5)
    l=rng.uniform(.5,1.5,N); l/=l.sum(); g=rng.uniform(.01,1,N-1)*max(per-1/N,.02)
    S=union(l,list(g)); r=A(S,sig(.5,k),6,9)/mS(S)
    if r>w[0]: w=(r,(k,l.round(3),g.round(3)))
print('q=1/2: largest A/(|Sigma|m(S)) in 60 random S:',w)
