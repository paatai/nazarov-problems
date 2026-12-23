# Curated by Paata Ivanisvili
# Question (c), evidence only: for even d (alpha = d/2-1 integer) the solution g ~ a ln S of Var g(St)=1/(1-S^2) as an ODE for m = E g(St) in s = ln S.
# phi = g-m = P(D)m-m, P(D) = prod (D+2i+1)/(2i+1), phi^2 = W+Gamma(m), W = P(D)(1-S^2)^{-1}; with w = 1/(1-S^2): D w^k = 2k(w^{k+1}-w^k).
import sys
import numpy as np
from scipy.integrate import solve_ivp
from math import comb
from series import coeffs
for d in ([int(v) for v in sys.argv[1:]] or (6,8,10,12,14,16,18,20,22,24)):
    al=d//2-1; P=np.array([1.]); w=np.zeros(al+3); w[1]=1.
    for i in range(al):
        P=np.convolve(P,np.array([2*i+1.,1.])/(2*i+1)); Dw=np.zeros_like(w)
        for k in range(1,al+2): Dw[k+1]+=2*k*w[k]; Dw[k]-=2*k*w[k]
        w=(Dw+(2*i+1)*w)/(2*i+1)
    W=lambda s: np.polyval(w[::-1],1/(1-np.exp(2*s))); J=16; a,c=coeffs(d,J); lam=lambda q: 1/np.polyval(P[::-1],q)
    s0=-.5*np.log(60.*d); z0=np.array([float(a)*(1 if k==1 else s0 if k==0 else 0)+sum(float(c[j])*lam(2*j)*(2*j)**k*np.exp(2*j*s0) for j in range(1,J+1)) for k in range(al)])
    pairs=[(P[k]*comb(k,i),i,k-i) for k in range(2,al+1) for i in range(1,k)]; Gam=lambda y: sum(q*y[i]*y[j] for q,i,j in pairs); low=[9.,9.]
    def rhs(s,y):
        Ws=W(s); q=Ws+Gam(y); low[0]=min(low[0],q/Ws); r=np.sqrt(max(q,0)); return np.append(y[1:],(r-sum(P[k]*y[k] for k in range(1,al)))/P[al])
    ev=lambda s,y: (W(s)+Gam(y))/W(s)-1e-4
    ev.terminal=True; sol=solve_ivp(rhs,(s0,np.log(.99)),z0,rtol=1e-9,atol=1e-11,events=ev,method="Radau"); ph=[np.sqrt(max(W(s)+Gam(y),0)) for s,y in zip(sol.t,sol.y.T)]; g=np.array(ph)+sol.y[0]
    print("d=%2d: from S=%.3f to S=%.4f %s; min of phi^2/W = %.5f; g increasing: %s; m' > 0: %s"%(d,np.exp(s0),np.exp(sol.t[-1]),"BREAKDOWN" if len(sol.t_events[0]) else "(end)",low[0],bool((np.diff(g)>0).all()),bool((sol.y[1]>0).all())),flush=True)
