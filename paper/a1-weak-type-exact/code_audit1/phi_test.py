# Curated by Paata Ivanisvili
# Audit 1: Theorem 1.10 on lattice data: phi from the line b = C by (1.20), then the three normalizations and (i).
import numpy as np, sys
L=open('g_line.txt').read().split(); Q=float(L[0]); h=float(L[1]); N=int(L[2]); g=np.array([float(x) for x in L[4:]]).reshape(N+1,N+1)
D=np.array([g[i,i] for i in range(N+1)]); i0=np.argmax(D<=1e-9); jC=i0          # first lattice zero is taken as C
C=jC*h; n=jC; rho=np.array([-g[jC-k,jC] for k in range(n+1)])                   # u = k h
u=np.arange(n+1)*h
# piecewise linear rho: on (u_{k-1},u_k) rho = m s + e, (rho/s)' = -e/s^2, tau = sqrt(-e)
m=np.diff(rho)/h; e=rho[1:]-m*u[1:]; tau=np.sqrt(np.maximum(-e,0))
print('Q',Q,'C',C,'rho convex defect',max(0,-np.diff(m).min()),'tau monotone defect',max(0,-np.diff(tau).min()))
chi=np.zeros(n+1); I=0.0; chi[n]=np.sqrt(Q)
for k in range(n-1,0,-1):
    I+=tau[k]*(1/u[k]-1/u[k+1]); chi[k]=u[k]*(np.sqrt(Q)/C+I)
# energy: chi on (u_{k-1},u_k): chi/u = A + tau/u ... chi = A u + tau => chi' = A
A=np.array([(chi[k]-tau[k-1])/u[k] for k in range(1,n+1)])
print('concave defect of phi',max(0,np.diff(A).max()),' min slope',A.min(),' int phi\'^2 =',(A**2).sum()*h,'(1/2)')
sig=np.concatenate([[0],np.cumsum(A**2)*h])                                       # sigma(C-u_k)
worst=1e9; eq=0
for ka in range(n+1):
    a=n-ka
    for b in range(a,n+1):
        v=chi[ka]**2-(b-a)*h*sig[ka]-g[a,b]; worst=min(worst,v)
        if b==n: eq=max(eq,abs(v))
print('equality at b=C up to %.2e ; smallest slack in (i) %.2e' % (eq,worst))
Var=(A**2).mean()-(A.mean())**2
print('2Q+2C^2Var =',2*Q+2*C*C*Var,' |phi\'| near C:',A[:4])
