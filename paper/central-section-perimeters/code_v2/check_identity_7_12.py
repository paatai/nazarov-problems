# floating-point check of (7.12) (with the surface areas not constant) for n=4, bodies of revolution
import numpy as np
from numpy.polynomial.legendre import leggauss
T,W=leggauss(400)
def U(j,x):
    a,b=np.ones_like(x),2*x
    if j==0: return a
    for k in range(j-1): a,b=b,2*x*b-a
    return b
def dU(j,x,h=1e-5): return (U(j,x+h)-U(j,x-h))/(2*h)
import numpy.polynomial.polynomial as P
def Upoly(j):
    a=np.array([1.]); b=np.array([0.,2.])
    if j==0: return a
    for k in range(j-1): a,b=b,P.polysub(P.polymulx(2*b),a)
    return b
cg={2:0.7,4:-0.3,6:0.2}        # g = sum c_j P_j,  P_j=U_j/(j+1), int g=0
gp=np.zeros(1); zp=np.zeros(1)
for j,c in cg.items():
    p=Upoly(j)/(j+1); gp=P.polyadd(gp,c*p)
    mu=4*np.pi*(-1)**(j//2)/(j+1); zp=P.polyadd(zp,c*mu/(-(j-1)*(j+3))*p)
g=lambda x:P.polyval(x,gp); ze=lambda x,m=0:P.polyval(x,P.polyder(zp,m) if m else zp)
zz=lambda x:0.2*np.cos(2*x)+0.1*x**4; dz=lambda x:-0.4*np.sin(2*x)+0.4*x**3   # even z
# direct check that zeta=C g:  at x4=x0
x0=.3; s=np.sqrt(1-x0**2)
# <x,u> = x0 u4 + s w sqrt(1-u4^2), w=first coordinate of a unit vector in R^3 (uniform on [-1,1], weight 2pi dw)
u4=T; A=x0*u4[:,None]+s*np.sqrt(1-u4[:,None]**2)*T[None,:]
val=.5*np.sum(W[:,None]*W[None,:]*2*np.pi*np.sqrt(1-u4[:,None]**2)*np.abs(A)*g(u4)[:,None])
print('C g',val,ze(x0))
b=lambda t:np.sqrt(1+t)-1-t/2
be,wb=(T+1)*np.pi/2,W*np.pi/2
def sarea(sb): x=sb*T; return 2*np.pi*np.sum(W*np.exp(2*zz(x))*np.sqrt(1+dz(x)**2*(sb**2-x**2)))
lhs=4*np.pi*np.sum(wb*np.sin(be)**2*np.array([sarea(np.sin(q)) for q in be])*g(np.cos(be)))
x=np.cos(be); w=4*np.pi*wb*np.sin(be)**2
e=np.exp(2*zz(x)); lap=ze(x,2)*(1-x**2)-3*x*ze(x,1); n2=dz(x)**2*(1-x**2)
hess=dz(x)**2*(ze(x,2)*(1-x**2)**2-x*ze(x,1)*(1-x**2))
t1=np.sum(w*e*(lap+3*ze(x))); t2=.5*np.sum(w*e*(n2*lap-hess+2*ze(x)*n2))
Q=np.sum(w*e*np.array([2*np.pi*np.sum(W*g(np.sqrt(1-a*a)*T)*b(m*(1-T**2))) for a,m in zip(x,n2)]))
print('lhs',lhs,'rhs',t1+t2+Q,'parts',t1,t2,Q)
