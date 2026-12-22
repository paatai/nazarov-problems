# Curated by Paata Ivanisvili
# Claim 4 for even d (alpha = d/2-1 integer): the solution g ~ a ln S of Var g(St)=1/(1-S^2) as an ODE for m = E g(St) in s = ln S. phi = g-m = P(D)m-m, phi^2 = W+Gamma(m), W = sum_j P(2j) S^{2j}.
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
from math import comb
from series import coeffs
for d in (4,6,8,10,12,14,16,20,24,30):
    al=d//2-1; P=np.array([1.])
    for i in range(al): P=np.convolve(P,np.array([2*i+1.,1.])/(2*i+1))              # P[k] = coefficient of D^k
    a,c=coeffs(d,14); a=float(a); lam=lambda q: 1/np.polyval(P[::-1],q)
    def W(s):
        S2=np.exp(2*s); j=0; t=0; u=1.
        while True:
            v=u*np.polyval(P[::-1],2*j); t+=v; j+=1; u*=S2
            if (v<1e-16*t and j>50) or j>200000: return t
    s0=-4. if d<12 else -5.; m=[sum(float(c[j])*lam(2*j)*(2*j)**k*np.exp(2*j*s0) for j in range(1,15))+(a if k==1 else a*s0 if k==0 else 0) for k in range(al)]
    def Gam(y): return sum(P[k]*comb(k,i)*y[i]*y[k-i] for k in range(2,al+1) for i in range(1,k))
    def full(y): return list(y)
    low=[9e9]
    def rhs(s,y):
        # Gamma contains only derivatives of order 1..al-1
        q=W(s)+Gam(np.append(y,0.)) ; low[0]=min(low[0],q/W(s)); r=np.sqrt(max(q,0)); top=(r-sum(P[k]*y[k] for k in range(1,al)))/P[al]; return np.append(y[1:],top)
    ev=lambda s,y: W(s)+Gam(np.append(y,0.))-1e-6; ev.terminal=True
    sol=solve_ivp(rhs,(s0,np.log(.995)),m,rtol=1e-9,atol=1e-12,events=ev,method="LSODA"); Se=np.exp(sol.t[-1])
    print("d=%2d: solved up to S=%.4f; min of phi^2/W = %.4f; min of m' = %.4f %s"%(d,Se,low[0],sol.y[1].min() if al>1 else np.nan,"(BREAKDOWN)" if len(sol.t_events[0]) else ""),flush=True)
