# Curated by Paata Ivanisvili
# Checks for the two bad modes (N165, Section 5.3 of main.tex, version 3). a = 3/4, e = sin(a x) sin(y), lambda_e = 5/4.
# Class: f(x,-y) = -f(x,y), f(-x,2pi-y) = f(x,y), period 2pi/a in x and 4pi in y.
from fractions import Fraction as F
import numpy as np
a=F(3,4)
# 1. frequencies: |k|^2 = (9 j^2 + 4 k^2)/16 for cos(j a x) sin(k y/2), k odd, j>=0 and sin(j a x) sin(k y/2), k even, j>=1
modes=[('c',j,k) for j in range(0,9) for k in range(1,13,2)]+[('s',j,k) for j in range(1,9) for k in range(2,13,2)]
m16=lambda m: 9*m[1]**2+4*m[2]**2
low=sorted(modes,key=m16)[:8]
print('16|k|^2 of the lowest modes:',[(m,m16(m)) for m in low])
assert [m for m in modes if m16(m)<25]==[('c',0,1),('c',1,1)] and [m for m in modes if m16(m)==25]==[('s',1,2)]
c=lambda m: 1-1.25/np.sqrt(m16(m)/16)
c1,cN,c3,cN3,cC1,cC3=[c(m) for m in (('c',0,1),('c',1,1),('c',0,3),('c',1,3),('c',2,1),('c',2,3))]
print('c1,cN,c3,cN3,cC1,cC3 =',[round(v,6) for v in (c1,cN,c3,cN3,cC1,cC3)])
g=np.sqrt((18*c3+cC3+9*cC1)*abs(cN))/8; g2=np.sqrt((2*c1/cN)*cN3*abs(cN))/8
print('growth bound / a :',g,' (other coefficient %.4f)'%g2)
# 2. the two Jacobians, checked on a grid
n=96; x=np.arange(n)*(2*np.pi/.75)/n; y=np.arange(n)*4*np.pi/n; X,Y=np.meshgrid(x,y,indexing='ij'); A=.75
s=lambda k: np.sin(k*Y/2); C=np.cos(2*A*X); ex=A*np.cos(A*X)*np.sin(Y); ey=np.sin(A*X)*np.cos(Y)
JS=ex*.5*np.cos(Y/2); JN=ex*.5*np.cos(A*X)*np.cos(Y/2)+ey*A*np.sin(A*X)*s(1)
print('J(e,S) error',abs(JS-A/4*np.cos(A*X)*(s(3)+s(1))).max(),' J(e,N) error',abs(JN-A/8*(3*s(3)-s(1)-C*s(3)+3*C*s(1))).max())
# 3. random test of  |P'| <= 2 g a sqrt(P) sqrt(|cN| P + E/A0)  for the linear part
rng=np.random.default_rng(0); worst=0
for _ in range(200000):
    q1,nn,q3,n3,w1,w3=rng.normal(size=6)*10.0**rng.uniform(-2,2,size=6)
    P=2*c1/cN*q1**2+nn**2; E=2*c1*q1**2+cN*nn**2+2*c3*q3**2+cN3*n3**2+cC1*w1**2+cC3*w3**2
    dq=-(A/8)*(cN*nn+cN3*n3); dn=-(A/8)*(6*c3*q3-2*c1*q1-cC3*w3+3*cC1*w1)
    dP=2*(2*c1/cN)*q1*dq+2*nn*dn; worst=max(worst,abs(dP)/(2*g*A/np.sqrt(abs(cN))*np.sqrt(P)*np.sqrt(abs(cN)*P+E)))
print('worst ratio (must be <= 1):',worst)
