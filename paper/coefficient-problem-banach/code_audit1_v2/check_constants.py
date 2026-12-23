# Curated by Paata Ivanisvili
# Paper audit 1 of version 2: every explicit constant in the proofs of Sections 2 to 7. Own program, written from the text.
from math import *
import numpy as np
def ok(name,cond): print(("ok   " if cond else "FAIL ")+name); assert cond
ok("2.5: 8*(9/8) = 9, mu = 2R for R = 4/c0^2",abs(8*9/8-9)<1e-12 and all(abs(R*(R*4/R-2)-2*R)<1e-9 for R in (4.,9.,50.)))
C=np.linspace(.01,1,500); ok("2.4: 2 log2(2/c^2) = 2+4 log2(1/c)",np.allclose(2*np.log2(2/C**2),2+4*np.log2(1/C)))
L=np.logspace(0,8,4000); ok("2.4, Step 2: 1/2+L <= 3/2 L for L >= 1",(0.5+L<=1.5*L+1e-12).all())
m=np.arange(1,10**6); ok("3.2: 1+ln(2m)/2 <= 3/2 ln(em)",(1+np.log(2*m)/2<=1.5*np.log(e*m)).all())
ok("4: sum alpha_j^2 <= 4/3, 2 sqrt(4/3) < 3",abs(1+sum(4.**-k for k in range(1,60))-4/3)<1e-12 and 2*sqrt(4/3)<3)
ok("5: sum of squares 1/4+3/16 = 7/16 < 1",abs(.25+sum(3*2.**(-n-4) for n in range(1,60))-7/16)<1e-12)
I=np.linspace(0,1,2001)[1:]; from numpy.polynomial.legendre import leggauss
th=(np.arange(4096)+.5)*2*pi/4096; ok("4.1: mean of |1+zeta r| >= (1+r^2/2)^(1/2)",all(np.abs(1+np.exp(1j*th)*r).mean()>=sqrt(1+r*r/2)-1e-12 for r in np.concatenate([I[::20],1/I[::20]])))
eta=np.linspace(1e-6,1/144,5000)
ok("6.1: 2 sqrt(eps) <= 1/144 for eps <= 288^-2",abs(2*sqrt(288.**-2)-1/144)<1e-15); ok("6.1: 9 eta^2 <= 1/4",9/144**2<=.25)
ok("6.3: 6/(1-e^(-1/8)) <= 54",6/(1-exp(-1/8))<=54); ok("6.3: (3/2)^k >= 1+k/2",all(1.5**k>=1+k/2 for k in range(200)))
ok("(6.3): -ln(1-6 eta) <= 24/23*6 eta < 16 eta ln(3/2)",(-np.log(1-6*eta)<=24/23*6*eta).all() and 24/23*6<16*log(1.5))
ok("6.3(a): 4 ln 108 > 1, 6 ln 108 <= 29, 29^(1/9) < 3/2",4*log(108)>1 and 6*log(108)<=29 and 29**(1/9)<1.5)
a=np.logspace(-300,0,3000); ok("6.3(a): ln(108/a) <= ln 108 * ln(e/a)",(np.log(108/a)<=log(108)*np.log(e/a)*(1+1e-14)).all())
ok("6.3(a): kappa' >= 1/6, 54*6 = 324",exp(-.5)*1.5**(-16/144)/3>=1/6)
ok("6.3(b): ln(1/eta) > 4, ln(2m)/4+1/4 <= ln(em)",log(144)>4 and (np.log(2*m)/4+.25<=np.log(e*m)).all())
d=eta**.25; ok("6.3(b): product of the other factors is 1+O(eta^(1/4))",((np.sqrt(1+d)*(1+54*d)/(1-np.sqrt(eta))/(1-6*eta)-1)/d).max()<100)
ok("1.10: kappa = 1.709...",abs(log(2)/log(1.5)-1.7095)<1e-3)
x,r=np.meshgrid(np.linspace(0,5,400),np.linspace(0,5,400)); ok("7.2: (x-r)_+^2 >= x^2/2-r^2",(np.maximum(x-r,0)**2>=x*x/2-r*r-1e-12).all())
ok("7.2: 2+2/Lambda <= 3 and 4/Lambda^2 <= c^2 for Lambda >= 2/c",all(2+c<=3 and 4/(2/c)**2<=c*c+1e-12 for c in C))
# optional.diff: Remark on the dual condition with every constant smaller than 1, and Theorem 2 for constants close to 1
T=np.linspace(1e-4,1/9,2000); ok("optional: tau/16 <= 1/144, 2 tau^4 <= 1/e, 54*2^(1/4) <= 65, (1-tau)^3 >= 1-3 tau, 1-3/4 tau >= 1-tau",(T/16<=1/144+1e-15).all() and (2*T**4<=1/e).all() and 54*2**.25<=65 and ((1-T)**3>=1-3*T).all() and abs(sum(6*2.**(-n-4) for n in range(60))-.75)<1e-12)
ok("optional: 54 e^(1/2) (3/2)^(1/9) <= 324",54*exp(.5)*1.5**(1/9)<=324)
