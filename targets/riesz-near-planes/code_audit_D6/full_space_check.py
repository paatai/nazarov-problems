# Curated by Paata Ivanisvili
# (A) multistart maximization of Theta for the factor of (30,60) in the full space R^4 x (0,oo), direct 2d Gauss quadrature of the definition (no reduction).
# (B) validated check of (2.1) for the cross in R^2 (k=1, a=1/2), and T for its n-fold products (s=n, d=2n).
import numpy as np
from math import *
from scipy.special import erf
from scipy.optimize import minimize, brentq
h=lambda x:x*exp(-x*x/2)
Ph=lambda u:0.5*(1+erf(u/sqrt(2)))
a0,b0=0.298663782471,0.0; b0=brentq(lambda u:h(u)-h(a0),1,10,xtol=1e-15)
x,w=np.polynomial.legendre.leggauss(48); e=np.linspace(a0,b0,7)
X=np.concatenate([0.5*(e[i+1]-e[i])*x+0.5*(e[i+1]+e[i]) for i in range(6)]);W=np.concatenate([0.5*(e[i+1]-e[i])*w for i in range(6)])
X=np.concatenate([X,-X]);W=np.concatenate([W,W])
def Theta(z,t):   # definition: t^{-1} int exp(-|x-z|^2/2t) dH^2 over (Q x 0) u (0 x Q)
    G=lambda c:np.sum(W*np.exp(-(X-c)**2/(2*t)))
    return (G(z[0])*G(z[1])*exp(-(z[2]**2+z[3]**2)/(2*t))+G(z[2])*G(z[3])*exp(-(z[0]**2+z[1]**2)/(2*t)))/t
T0=Theta(np.zeros(4),1.0); rng=np.random.default_rng(5); best=0; loc=set()
for i in range(1500):
    z=rng.uniform(-2.3,2.3,4)*(rng.random(4)<rng.uniform(0.2,1)); l=rng.uniform(-3.5,1.5)
    f=lambda v:-Theta(v[:4],exp(min(max(v[4],-4),4)))/T0+50*max(0,-3.5-v[4])**2
    r=minimize(f,np.append(z,l),method='L-BFGS-B'); best=max(best,-r.fun); loc.add(round(-r.fun,3))
print('(A) a0=%.12f b0=%.12f Theta(0,1)=%.9f=2 pi*%.9f; largest value Theta/Theta(0,1) found: %.12f; local maxima (rounded):'%(a0,b0,T0,T0/2/pi,best),sorted(loc)[-6:])
# (B)
a=0.5; b=brentq(lambda u:h(u)-h(a),1,10,xtol=1e-15); g=Ph(b)-Ph(a); F0=4*g
al=lambda z,t:0.5*(erf((b-z)/np.sqrt(2*t))-erf((a-z)/np.sqrt(2*t))+erf((b+z)/np.sqrt(2*t))-erf((a+z)/np.sqrt(2*t)))
Q=lambda u:1-Ph(u)
print('(B) b=%.12f F0=4g=%.9f; t<=0.04: 1+2Q(a/sqrt t)=%.6f; t>=8: 2*2(b-a)/sqrt(2 pi t)=%.4f; x>=5,t<=8: %.3f'%(b,F0,1+2*Q(a/sqrt(0.04)),4*(b-a)/sqrt(2*pi*8),Q((5-b)/sqrt(8))+exp(-25/16)))
l0,l1=log(0.04),log(8.0);nx=200;nl=200;hx=5/nx/2;hl=(l1-l0)/nl/2
XX,LL=[q.ravel() for q in np.meshgrid((np.arange(nx)+0.5)*5/nx,l0+(np.arange(nl)+0.5)*(l1-l0)/nl,indexing='ij')];tot=0
for lev in range(12):
    tot+=len(XX);t=np.exp(LL);tl=np.exp(LL-hl);th=np.exp(LL+hl)
    ub=np.minimum(1,al(XX,t)+0.39895/np.sqrt(tl)*hx+0.48395*hl)+np.exp(-np.maximum(XX-hx,0)**2/2/th)*(al(0*XX,t)+0.24198*hl)
    ins=(XX+hx<=0.3)&(abs(LL)+hl<=0.3); k=(ub>F0-1e-7)&~ins; XX,LL=XX[k],LL[k]
    if len(XX)==0: break
    hx/=2;hl/=2; s=np.array([(1,1),(1,-1),(-1,1),(-1,-1)]); XX=(XX[:,None]+s[:,0]*hx).ravel();LL=(LL[:,None]+s[:,1]*hl).ravel()
# near (0,1): q(v)+1<=2 exp(v/2t): enough kap<=1/t
from scipy.integrate import quad
wst=0
for l in np.linspace(-0.3,0.3,301):
    t=exp(l); m2=quad(lambda x:x*x*exp(-x*x/2/t),a,b)[0]/quad(lambda x:exp(-x*x/2/t),a,b)[0]; wst=max(wst,m2*cosh(0.3*b/t)/(2*t*t)*t)
print('    verified:',len(XX)==0,'boxes',tot,' near (0,1): %.3f<1'%wst)
from verify_T_3060 import ABf
Lg=np.arange(-60,14.05,0.1); A,A1,B,B1=ABf(a,b,g,Lg,60,16)
for n in (20,30,32,34,36,40,50): 
    w=(A+B)/F0;M=(A1+B1)/F0; f=M*w**(n-1); print('    n=%d (s=%d,d=%d) T=n*int M w^{n-1}=%.6e  pos %.3e neg %.3e'%(n,n,2*n,n*f.sum()*0.1,n*f[f>0].sum()*0.1,n*f[f<0].sum()*0.1))
