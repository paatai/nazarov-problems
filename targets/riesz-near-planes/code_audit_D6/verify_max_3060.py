# Curated by Paata Ivanisvili
# Validated check of (2.1) for nu_1 = H^2 on (Q x 0) u (0 x Q) in R^2 x R^2, Q={a<=|x_1|<=b, a<=|x_2|<=b}, a=3/10, b exp(-b^2/2)=a exp(-a^2/2).
# al(z,t)=P(z+sqrt(t) xi in [a,b] u [-b,-a]).  For z=(z1,z2) in R^2 x R^2: Theta(z,t)/(2 pi)=sum_i exp(-(|z|^2-|z_i|^2)/2t) al(z_i1,t) al(z_i2,t).
# Convexity in v_i=|z_i|^2 (cosh(sqrt v y) is convex in v): the maximum over |z_1|^2+|z_2|^2=v is attained with z_1=0 or z_2=0.  So it is enough:
#   F(x,y,t)=al(x,t)al(y,t)+exp(-(x^2+y^2)/2t)al(0,t)^2 <= F0=F(0,0,1)=2(2g)^2,  x>=y>=0, t>0.
# t<=0.04: F<=1+al(0,t)^2<=1+(2Q(1.5))^2<F0.   t>=3.5: al<=2(b-a)/sqrt(2 pi t).   x>=4, t<=3.5: trivial bound.
# x,y<=0.3, |log t|<=0.3: inequality kappa+kappa^2 v0/2<=1/t (see report).   Rest: branch and bound with Lipschitz constants
#   |d_x al|<=phi(0)/sqrt t, |d_log t al|<=4*(1/2)*max|u phi(u)|=0.48395, |d_log t al(0,t)|<=0.24198.
import numpy as np
from scipy.special import erf, erfc
from scipy.optimize import brentq
from math import exp, log, sqrt, pi, cosh
h=lambda x:x*exp(-x*x/2)
a=0.3; b=brentq(lambda u:h(u)-h(a),1,10,xtol=1e-15,rtol=1e-15)
Ph=lambda u:0.5*(1+erf(u/sqrt(2)))
g=Ph(b)-Ph(a); F0=2*(2*g)**2
print('b=%.15f g=%.15f F0=%.12f'%(b,g,F0))
def al(z,t):
    r=np.sqrt(2*t); return 0.5*(erf((b-z)/r)-erf((a-z)/r)+erf((b+z)/r)-erf((a+z)/r))
Q=lambda u:0.5*erfc(u/sqrt(2))
print('t<=0.04: 1+(2Q(1.5))^2 = %.6f < F0'%(1+(2*Q(1.5))**2))
print('t>=3.5 : 2*(2(b-a))^2/(2 pi 3.5) = %.6f < F0'%(2*(2*(b-a))**2/(2*pi*3.5)))
print('x>=4   : Q((4-b)/sqrt 3.5)+exp(-16/7) = %.6f < F0'%(Q((4-b)/sqrt(3.5))+exp(-16/7)))
# neighbourhood of (0,0,1)
from scipy.integrate import quad
w=0
for l in np.linspace(-0.3,0.3,601):
    t=exp(l); m2=quad(lambda x:x*x*exp(-x*x/2/t),a,b)[0]/quad(lambda x:exp(-x*x/2/t),a,b)[0]
    kap=m2*cosh(0.3*b/t)/(2*t*t); w=max(w,(kap+kap**2*0.09/2)*t)
print('near (0,0,1): max t(kappa+kappa^2 v0/2) = %.4f < 1'%w)
C1=0.3989422804; C2=0.48395; C3=0.24198
def bound(X,Y,Lc,hx,hy,hl):
    t=np.exp(Lc); tlo=np.exp(Lc-hl); thi=np.exp(Lc+hl)
    A=np.minimum(1,al(X,t)+C1/np.sqrt(tlo)*hx+C2*hl); B=np.minimum(1,al(Y,t)+C1/np.sqrt(tlo)*hy+C2*hl)
    xl=np.maximum(X-hx,0);yl=np.maximum(Y-hy,0)
    E=np.exp(-(xl**2+yl**2)/(2*thi)); D=al(0*X,t)+C3*hl
    return A*B+E*D*D
l0,l1=log(0.04),log(3.5)
nx=40;nl=45
xs=(np.arange(nx)+0.5)*4/nx; ls=l0+(np.arange(nl)+0.5)*(l1-l0)/nl
X,Y,LL=[q.ravel() for q in np.meshgrid(xs,xs,ls,indexing='ij')]
hx=2/nx;hl=(l1-l0)/nl/2
m=Y<=X+1e-12; X,Y,LL=X[m],Y[m],LL[m]
tot=0;mx=0;lev=0
while len(X):
    tot+=len(X)
    inside=(X+hx<=0.3)&(Y+hx<=0.3)&(abs(LL)+hl<=0.3)
    ub=bound(X,Y,LL,hx,hx,hl); keep=(ub>F0-1e-6)&~inside
    mx=max(mx,np.max(np.where(inside|keep,0,ub)))
    X,Y,LL=X[keep],Y[keep],LL[keep]
    print(' level',lev,'hx %.5f hl %.5f'%(hx,hl),'boxes left',len(X),flush=True)
    if len(X)>3e7 or lev>12: print('STOP'); break
    hx/=2;hl/=2;lev+=1
    s=np.array([(i,j,k) for i in (-1,1) for j in (-1,1) for k in (-1,1)])
    X=(X[:,None]+s[:,0]*hx).ravel();Y=(Y[:,None]+s[:,1]*hx).ravel();LL=(LL[:,None]+s[:,2]*hl).ravel()
print('verified:',len(X)==0,'number of boxes',tot,'largest accepted upper bound %.6f'%mx)
