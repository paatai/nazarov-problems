# Curated by Paata Ivanisvili
# evaluates the function F of Proposition 6.3 of the paper from its definition, with the rounded numbers of Table 1
import numpy as np
from math import *
from scipy.special import jn_zeros
from scipy.optimize import brentq
from scipy.integrate import quad
def run(n,lam1,x0,e,ep,c,cp,C,g1,g2,N1,b,BQ,By,Bs,Lam,kap,th):
    r0=sqrt(3/(n+2));R0=sqrt((n+1)*lam1/2);sb=lam1**(1/(2*n));nu2=1/(n-1);nu4=3/((n-1)*(n+1));d2=(n-1)*(n+2)/2
    if n==5: om0=lambda x:np.sqrt(r0)*(2/3*(x+r0)**1.5-2*r0*(x+r0)**.5)
    else: om0=lambda x:np.sqrt(r0)*(np.sqrt(x*(x+r0))*(x/2-3*r0/4)+3*r0**2/4*np.log((np.sqrt(x)+np.sqrt(x+r0))/sqrt(r0)))
    om=lambda x:om0(x)-om0(1.0);y=lambda x:x**(n-1)-1;Q=lambda x:x**(n+2)-1
    h=1e-6;d=(om(1+h)-om(1-h))/(2*h)/(n-1);assert abs(d-sqrt(r0/(1+r0))/(n-1))<1e-8;b1=b+d*By
    # derivative of omega
    X=np.linspace(r0,R0,2000001);t=np.minimum(X,x0);oh,yh,Qh=om(t),y(t),Q(t);ot,yt,Qt=om(X)-oh,y(X)-yh,Q(X)-Qh
    Eo=(1+e)*(oh-c*Qh)**2+(1+1/e)*c*c*d2*BQ*Qt;Ey=(1+e)*(yh-cp*Qh)**2+(1+1/e)*cp*cp*d2*BQ*Qt
    xi=np.maximum(X/sb-1,0);gam=g1*xi**2/(1+g2*xi);vol=((n-1)*(X**n-1)-n*(X**(n-1)-1))/n
    F=th*(4*(n+2)*(oh**2-b1*(d*y(X)-oh))-(2*n+8)*Eo+Lam*ot**2)-C*((1+ep)*(nu4**2*yh**2+(nu2**2-nu4**2)*Ey)+(1+1/ep)*kap*yt)+gam-vol
    D=F-(X-1)**2/4;q=np.where(abs(X-1)>1e-4,D/(X-1)**2,1);i=q.argmin();print('n',n,'min (F-(x-1)^2/4)/(x-1)^2 = %.4f at x = %.4f'%(q[i],X[i]),'range',r0,R0)
    # Lambda, kappa, theta from their definitions
    j={5:3.8317059702,6:4.4934094579}[n];J=lambda k:quad(lambda s:sin(s)**k,0,pi)[0];cap=lambda be:quad(lambda s:sin(s)**(n-2),0,be)[0]/J(n-2)
    be=brentq(lambda z:cap(z)-Bs,1e-6,1);m=y(R0)-y(x0)
    k=min((J(n-2)/J(n-3)*(By/sin(z)+2*m/J(n-2)*quad(lambda s:(1/sin(s)-1/sin(z))*sin(s)**(n-2),0,z)[0]),z) for z in np.linspace(.05,1.5,400))
    print('  Lambda',(j/be)**2-(n-1)*(n-2)/6,'kappa',k,'w1',d)
    return
run(5,1.01,1.5,.2,.17,.026,.26,5.5787,1.2997,4.3,1.00418,.00180,.0111,.00148,.00148,160,.0096,.9962)
run(6,1.003,1.3,.34,.29,.033,.374,8.7184,2.0111,5.9,1.00136,.00066,.0048,.00103,.00150,127,.0066,.9939)
# example of Remark 7.1
x=np.linspace(.9965,3.0551,1000001);f=x**5-1+.2085*(1.4945*x**6-x**7);print('example min',f.min(),x[f.argmin()])
from math import gamma
n=6;p=1;ep=gamma((p+1)/2)*gamma(n/2)/(sqrt(pi)*gamma((n+p)/2));c1=(n+p)/(n*ep)*factorial(p)*factorial(n)/factorial(n+p)*((n+1)/2)**(p/2);print('c1',c1,c1*sqrt(2.6485),sqrt(3*2.6485/8),sqrt(3.5*8/3))
