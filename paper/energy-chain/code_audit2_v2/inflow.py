"""Second paper audit of version 2, optional addition: the inflow lemma B' <= 1 - f u_0 with
B = (1/2) sum (-1/2)^k u_k + sum 2^{-k}(u_k-1)^2, by computer algebra (R and the case u_0<1/2) and on random and optimized states."""
import numpy as np, sympy as sp
from scipy.optimize import minimize
# symbolic: chain with u_k=1 for k>=5, f free
w=list(sp.symbols('w0:5'))+[0]*3; f=sp.symbols('f'); r=-sp.Rational(1,2); u=[1+x for x in w]; N=len(u)-1
d=[(f if k==0 else u[k-1]**2)-u[k]*u[k+1] for k in range(N)]
Bp=sp.Rational(1,2)*sum(r**k*d[k] for k in range(N))+sum(2*w[k]*d[k]/2**k for k in range(N))
L=sp.expand(f*u[0]-1+Bp)
R=sp.Rational(1,2)*sum(r**k*(r*w[k]**2-w[k]*w[k+1]) for k in range(N))-sum((1+u[k+1])*w[k]**2/2**k for k in range(N))
print('L = R + (1-f)(3/2-3u_0):',sp.expand(L-R-(1-f)*(sp.Rational(3,2)-3*u[0]))==0)
x=sp.symbols('x'); print('case u_0<1/2:',sp.expand(-sp.Rational(9,4)*x**2+x**2-x/2+3*x-sp.Rational(3,2)+sp.Rational(5,4)*(1-x)**2+sp.Rational(1,4))==0,'; 1/4+sqrt2/2-1 =',round(.25+2**-.5-1,4))
c=2**-.5; print('range of B: [-%.3f, %.3f]'%((1+2**.5)/2**.5,(1+2**.5)/2**.5+2*(2-c)**2))
n=40; K=np.arange(n)
def Ln(v,ff):
    v=np.maximum(v,0); vp=np.append(v[1:],v[-1]); d=np.append(ff,v[:-1]**2)-v*vp
    return ff*v[0]-1+.5*np.sum((-.5)**K*d)+np.sum(2.*(v-1)*d/2.**K)
rng=np.random.default_rng(0); mx=-9
for _ in range(20000): mx=max(mx,Ln(np.exp(rng.normal(size=n)*rng.choice([.1,.5,1.5]))*(rng.random(n)>rng.choice([0,.3])),rng.random()))
for ff in(0,.5,1):
    for _ in range(12): mx=max(mx,-minimize(lambda z:-Ln(z*z,ff),rng.random(n)*1.5,method='L-BFGS-B').fun)
print(f'largest value of f u_0 - 1 + B\' over random and optimized states: {mx:.2e} (proved: <= 0, with 0 at u=1, f=1)')
