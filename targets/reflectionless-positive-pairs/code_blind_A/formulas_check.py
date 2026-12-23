# Curated by Paata Ivanisvili
# Tests of formula (2.12), of the coefficient comparison N < N_1, and of g = tr_T D_x^2 + d_s^2 on the minimal cone |x'|=|x''| in R^4
import numpy as np
from scipy.special import digamma, loggamma
from scipy.integrate import quad
# (2.12)
p=lambda u: np.pi/2/np.cosh(np.pi*u)**2
for x,y in ((0.8,0.3),(1.5,2.0),(3.2,0.0),(6.5,7.0)):
    v=quad(lambda u:0.5*p(u)*np.log((x-.5)**2+(y-u)**2),-12,12,points=[y],limit=400)[0]
    print('Re psi(%g+%gi): %.10f  %.10f'%(x,y,np.real(digamma(x+1j*y)),v))
# coefficient comparison N < N1 for s, d-s >= 1
rng=np.random.default_rng(1); m=1e9
for _ in range(200000):
    s,t=1+rng.exponential(5,2); d=s+t
    N=np.poly([-1,-(d+1)**2,-(s-1)**2,-(t-1)**2]); M=np.poly([-4,-d**2,-s**2,-t**2]); q=(M-N)
    assert abs(q[1])<1e-8*M[1] and q[2]>0 and q[3]>0 and q[4]>0
print('N<N1: coefficients confirmed on 200000 random (s,d)')
# Test of tr_T D_x^2 + d_s^2 = g on the Clifford-type minimal cone |x'|=|x''| in R^4 (n=3,d=4), mu = H^3 on it (not reflectionless):
# u_s(x) := int_{|y|<64} Phi((x-y,s)) dmu(y), up to a constant; check Delta_M u_s + d_s^2 u_s = (n+1) int |(x-y)_perp|^2/(..)^3, by truncation to |y|<Rmax and symmetric quadrature
n=3
th=(np.arange(60)+.5)*2*np.pi/60
g,w=np.polynomial.legendre.leggauss(40)
def cone(Rm):
    r=np.concatenate([a+(b-a)*(g+1)/2 for a,b in zip(E[:-1],E[1:])]); wr=np.concatenate([(b-a)*w/2 for a,b in zip(E[:-1],E[1:])]); return r,wr
E=[0,.3,.6,.8,.9,1,1.1,1.2,1.4,1.8,2.5,4,8,16,32,64]
r,wr=cone(64)
A,B,RR=np.meshgrid(th,th,r,indexing='ij'); W=(2*np.pi/60)**2*0.5*RR**2*wr[None,None,:]
Y=np.stack([RR*np.cos(A),RR*np.sin(A),RR*np.cos(B),RR*np.sin(B)],-1)/np.sqrt(2)
def U(X,s): D=np.sqrt(np.sum((X-Y)**2,-1)+s*s); return np.sum(W*(-D**(1-n)/(n-1)))
def pt(a,b,rho): return rho*np.array([np.cos(a),np.sin(a),np.cos(b),np.sin(b)])/np.sqrt(2)
s=0.7; h=0.02; X0=pt(0,0,1.0); nu=np.array([1,0,-1,0])/np.sqrt(2)
f=lambda a,b,rho:U(pt(a,b,rho),s)
d2=lambda F:(F(h)-2*F(0)+F(-h))/h**2
Lap=d2(lambda q:f(0,0,1+q))+2*(f(0,0,1+h)-f(0,0,1-h))/(2*h)+2*d2(lambda q:f(q,0,1.0))+2*d2(lambda q:f(0,q,1.0))
dss=(U(X0,s+h)-2*U(X0,s)+U(X0,s-h))/h**2
G=np.sum(W*(n+1)*((X0-Y)@nu)**2/(np.sum((X0-Y)**2,-1)+s*s)**((n+3)/2))
print('minimal cone in R^4: Delta_M u_s + u_ss = %.6f,  g = %.6f'%(Lap+dss,G))
