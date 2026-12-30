# Curated by Paata Ivanisvili
# n017 B2, Theorem B4: an example with a known norm. n=2, sigma = length on the line x_1=0 (arbitrary, not doubling), w=|x_1|dx (doubling).
# Fourier transform in x_2: R_2 has the multiplier -2i xi K_0(|x_1 xi|), so |R_2 f|^2_{L^2(w)} = 8 int u K_0(u)^2 du |f|^2 = 4|f|^2 (exact);
# R_1 has the multiplier 2 sgn(x_1)|xi| K_1(|x_1 xi|), and 8 int u K_1(u)^2 du = infinity (logarithmically at 0).
# Checked: the integrals; the tests |R_2 1_I|^2 = 4|I| by direct quadrature; the test for R_1 with |x_1|>a grows like log(1/a).
import numpy as np
from scipy.special import k0,k1
from scipy.integrate import quad,dblquad
print('8 int u K_0^2 du = %.8f'%(8*quad(lambda u:u*k0(u)**2,0,np.inf)[0]))
for a in (1e-2,1e-4,1e-6): print('8 int_{u>%g} u K_1^2 du = %.4f'%(a,8*(quad(lambda s:np.exp(2*s)*k1(np.exp(s))**2,np.log(a),0)[0]+quad(lambda u:u*k1(u)**2,1,np.inf)[0])))
# I=[0,1]: R_2 1_I(z,x) = int_0^1 (x-s)/(z^2+(x-s)^2)^{3/2} ds = (z^2+(x-1)^2)^{-1/2}-(z^2+x^2)^{-1/2}
f=lambda z,x:z*((z*z+(x-1)**2)**-.5-(z*z+x*x)**-.5)**2
t=np.linspace(-14,14,2801); r=np.exp(t)
# polar-free quadrature: substitution x=.5+-..., z=exp(t); integrate x by a fine graded grid
def inner(z):
    g=np.concatenate([-np.exp(np.linspace(np.log(1e7),np.log(1e-9),2500)),[0],np.exp(np.linspace(np.log(1e-9),np.log(.5),1500))])
    h=1-g[::-1]; x=np.concatenate([g,h[1:]]); y=f(z,x); return np.sum((y[1:]+y[:-1])/2*np.diff(x))
v=np.array([inner(z)*z for z in r]); print('|R_2 1_[0,1]|^2_{L^2(w)} = %.5f (exact 4)'%(2*np.sum((v[1:]+v[:-1])/2*np.diff(t))))
g1=lambda z,x:(1/z)*(x/(z*z+x*x)**.5-(x-1)/(z*z+(x-1)**2)**.5)     # R_1 1_I
for a in (1e-1,1e-2,1e-3,1e-4):
    zz=np.exp(np.linspace(np.log(a),np.log(1.),400)); q=[]
    for z in zz:
        x=np.concatenate([np.linspace(0,1,4001)]); y=z*g1(z,x)**2; q.append(np.sum((y[1:]+y[:-1])/2*np.diff(x))*z)
    q=np.array(q); s=np.log(zz); print('R_1: int over [a,1]x[0,1] of |R_1 1_I|^2 dw, a=%g: %.3f   4 log(1/a)=%.3f'%(a,np.sum((q[1:]+q[:-1])/2*np.diff(s)),4*np.log(1/a)))
