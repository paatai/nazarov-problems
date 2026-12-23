# Curated by Paata Ivanisvili
# Paper audit 1: every explicit constant in the proofs of "Lower bounds for large nodal components" (Sections 2, 6, 7, 8). Own program, written from the text.
import numpy as np
from fractions import Fraction as Fr
from math import pi,tan,sin,sqrt,ceil,e,log
def ok(name,cond): print(("ok   " if cond else "FAIL ")+name); assert cond
# Lemma 2.2, k>=1
x=np.linspace(1e-6,1,100001)
ok("4/3 tan R <= 3R on (0,1]",(4/3*np.tan(x)<=3*x).all())
ok("N/2+N^2 <= 4/3 N^2 for N >= 3/2",all(N/2+N*N<=4/3*N*N+1e-12 for N in np.arange(1.5,2000,1)))
ok("W_* >= 0.22 N^2",1/(2*(tan(pi/20)+2*pi/3))>=0.22)
ok("3/4(1-pi/20)-1/(20 sqrt3) >= 0.6",0.75*(1-pi/20)-1/(20*sqrt(3))>=0.6)
ok("0.6*0.22/2 >= 1/16",0.6*0.22/2>=1/16)
# Lemma 2.2, k=0
ok("Q <= 1.62 N^2",1+pi**2/16<=1.62); ok("sqrt(1.62)/2 <= 0.64",sqrt(1.62)/2<=0.64)
ok("Z <= 5/2 for n >= 2",(pi/2-0.4-1.28/2.5)/3.24>=0.2)
ok("0.88/(3.24 pi) >= 1/16",0.88/(3.24*pi)>=1/16 and 1-2.28/20>=0.88)
# Lemma 2.2(d)
ok("2e/15 <= 1/e",2*e/15<=1/e); ok("geometric series",2*e**-2/(1-e**-2)<=1)
# Section 6 (exact)
ok("7/8-1/16 = 13/16",Fr(7,8)-Fr(1,16)==Fr(13,16)); ok("12/13*13/16-1/4 = 1/2",Fr(12,13)*Fr(13,16)-Fr(1,4)==Fr(1,2)); ok("7/8*6/7 = 3/4",Fr(7,8)*Fr(6,7)==Fr(3,4))
# Section 7: K = 2 tau+1, m = ceil(2 pi (K+1)), a <= 1/(30 tau)
T=np.concatenate([1+np.logspace(-9,0,2000),np.logspace(0.3,6,4000)])
ok("m <= 26.2 tau, m/(30 tau) <= 0.88, 0.12/(1+m) >= 1/(300 tau), 4 tau+3 <= 7 tau",all(ceil(2*pi*(2*t+2))<=26.2*t and ceil(2*pi*(2*t+2))/(30*t)<=0.88 and 0.12/(1+ceil(2*pi*(2*t+2)))>=1/(300*t) and 4*t+3<=7*t for t in T))
# Section 7: neighbours z_j, z_{j+1} have distance <= r on the sphere and in the plane
def nb(K,r): m=ceil(2*pi*(K+1)); a=(K+1)*r; return 2*np.arcsin(np.sin(a)*np.sin(pi/m))<=r and 2*a*sin(pi/m)<=r
ok("d(z_j,z_{j+1}) <= r",all(nb(K,r) for K in np.linspace(3.001,60,300) for r in np.linspace(1e-4,pi/2/(2*K+1),40)))
# Section 8: two extrema of opposite sign with |P_n| >= c_1 R^{-1/2}, c_1 = (1.62 pi)^{-1/2} (1+4 pi)^{-1/2}, in [R/N,(R+4pi)/N]
from scipy.special import eval_legendre
c1=1/sqrt(1.62*pi*(1+4*pi)); worst=9.
for n in (200,1000,5000):
    N=n+.5
    for R in np.concatenate([np.linspace(1,30,59),np.logspace(1.5,np.log10(n/20),20)]):
        th=np.linspace(R/N,(R+4*pi)/N,4001); p=eval_legendre(n,np.cos(th)); worst=min(worst,min(p.max(),-p.min())*sqrt(R))
print("Section 8: min over n, R of min(max P_n, -min P_n) R^{1/2} = %.3f, claimed at least c_1 = %.3f"%(worst,c1)); assert worst>=c1
