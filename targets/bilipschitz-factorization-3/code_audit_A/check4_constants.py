# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): elementary numerical constants.
import numpy as np
from math import *
from scipy.integrate import quad
print('Lemma 1.4: (2/pi)atan(1/8)=%.4f (<=0.08), (2/pi)atan(3/8)=%.4f (<=0.23), 0.31 <= (1-0.08)/2=%.3f'%(2/pi*atan(1/8),2/pi*atan(3/8),0.46))
print('Lemma 2.3: Poisson bound at t=3/8: %.3f (<=3)'%((3/8+1/4)/(2*pi*3/8*(3/8-1/4))))
for R0 in (100,1e3,1e6): print('3.3: M >= %.4f R0 (claimed R0/8)'%(0.5/((8/pi)*atan(1/R0))/R0))
for R0 in (100,1e3,1e4): print('3.3: 8/R0 <= (1+2R0)^(-1/8)/4 :',8/R0<=0.25*(1+2*R0)**(-1/8),'; far: 8/R0*(32(1+R0))^(1/8)<=1/4 :',8/R0*(32*(1+R0))**(1/8)<=0.25)
for R0 in (100,1e4): print('3.5: (1+2R0^2)^(-1/8)*R0^(1/4)=%.3f (>=1/2); (32(1+R0^2))^(1/8)/R0^(1/4)=%.3f (<=2)'%((1+2*R0**2)**(-1/8)*R0**.25,(32*(1+R0**2))**(1/8)/R0**.25))
print('2.2: 4 tau < theta/2 and 8 tau N2 <= theta/12 :',all((4/(1e4*(n+1)**2)<1/(200*(n+1))) and (8*n/(1e4*(n+1)**2)<=1/(1200*(n+1))) for n in range(0,10000)))
print('2.3: N2 pi theta^2 < (3/4)^2 l^2 :',all(n*pi/(1e4*(n+1)**2)<9/16 for n in range(0,10000)))
print('(4.0): (1/2pi) int log(1/|z|)/(1-|z|) dA = %.4f ; int_{1-h}^1 log(1/t)t dt/h^2 at h=.5,.1,.01: '%quad(lambda t:log(1/t)*t/(1-t),0,1)[0],[round(quad(lambda t:log(1/t)*t,1-h,1)[0]/h**2,4) for h in (.5,.1,.01)])
for A in (0.25,0.5/7*3/3,0.07): print('6.1: A=%.3f: e^A-1<=2A %s, e^{3A}<=3 %s'%(A,exp(A)-1<=2*A,exp(3*A)<=3))
# harmonic measure in slit disc: BM from -a, segment [r,1] in the unit disc; exact value by conformal maps, compare with C sqrt(r)
def om(a,r):
    # D\[r,1] -> z->(z-r)/(1-rz): D\[0,1]... point -a -> w=-(a+r)/(1+ra); sqrt: D\[0,1) -> upper half disc; harmonic measure of the arc
    w=(a+r)/(1+r*a); u=1j*sqrt(w)   # sqrt of negative number: i sqrt(|w|)
    # upper half disc, point i y: harmonic measure of the arc = (4/pi) atan(y)
    return 4/pi*atan(sqrt(w))
for r in (1e-2,1e-4,1e-6): print('(H1): slit disc from 0: omega(circle)/sqrt(r) = %.4f'%(om(0,r)/sqrt(r)))
