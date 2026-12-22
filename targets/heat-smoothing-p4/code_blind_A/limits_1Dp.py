# Curated by Paata Ivanisvili
"""Numerical check of Theorem 11 of the report (evidence only): sqrt(n)*delta_alpha(n) for the line (alpha = -1/2), for R^2, R^3, R^4, R^6
and for alpha = n/2, compared with the limits sqrt(e_p(theta))*|xi|_p."""
import numpy as np
from math import sqrt, pi, gamma
from scipy.optimize import minimize_scalar
# numerics for general p, with logarithmic scaling
def delta(p,n,al):
    th=max(al,0)/n; c=1+th; ws=((p-2)+sqrt((p-2)**2+4*(p-1)*c))/2; us=2+th+ws+c/ws
    x,gw=np.polynomial.legendre.leggauss(24); smax=n*us+60*sqrt(n*us)+200; e=np.linspace(0,sqrt(smax),1200+1); r=((e[1:]+e[:-1])/2)[:,None]+((e[1:]-e[:-1])/2)[:,None]*x; W=((e[1:]-e[:-1])/2)[:,None]*gw; r=r.ravel(); W=W.ravel(); s=r*r
    # orthonormal-type recurrence with rescaling in log
    A=np.ones_like(s); B=(1+al-s); lg=np.zeros_like(s)
    P0,P1=A,B
    for k in range(1,n+1):
        P2=((2*k+1+al-s)*P1-(k+al)*P0)/(k+1); P0,P1=P1,P2
        m=np.maximum(np.abs(P0),np.abs(P1))+1e-300; P0=P0/m; P1=P1/m; lg+=np.log(m)
    ex=p*lg+(2*al+1)*np.log(r)-s; ex-=ex.max(); M=W*np.exp(ex)
    # P0~L_n, P1~L_{n+1} (same scaling)
    den=(np.abs(P0)**p)@M; rho=(P1/np.where(P0==0,1e-300,P0)); sc=((np.abs(P0)**p*rho)@M)/den
    F=lambda a:((np.abs(P0-a/sc*P1)**p)@M)/den
    res=minimize_scalar(F,bounds=(0.2,2.0),method='bounded',options={'xatol':1e-10}); return res.fun**(1/p)
nrm=lambda p:(2**(p/2)*gamma((p+1)/2)/sqrt(pi))**(1/p)
def e(p,th):
    c=1+th; w=((p-2)+sqrt((p-2)**2+4*(p-1)*c))/2; u=2+th+w+c/w; return w*w*u/((w*w-c)*(w*w+(p-1)*c))
for p in (2.2,2.5,3.0,4.0,6.0):
    print('p=%g  limit for the line: %.5f;'%(p,sqrt(e(p,0))*nrm(p)),' for theta=1/2: %.5f'%(sqrt(e(p,.5))*nrm(p)))
    for n in (1,2,3,5,8,12,20,40,80,160):
        l=delta(p,n,-.5); rad=[delta(p,n,al) for al in (0,.5,1,2)]+[delta(p,n,n/2)]
        print('   n=%3d  sqrt(n)delta: line %.5f   R^2,3,4,6: %s   alpha=n/2: %.5f  %s'%(n,sqrt(n)*l,' '.join('%.5f'%(sqrt(n)*v) for v in rad[:4]),sqrt(n)*rad[4],'fails' if min(rad)<l-1e-9 else ''))
