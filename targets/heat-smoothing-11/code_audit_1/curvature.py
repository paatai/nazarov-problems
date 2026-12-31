# Curated by Paata Ivanisvili
# Gauss measure on [0,x_1], reflecting ends, y = x_1(x_1-x), eps = x_1^-2: N_eps on [0,1/eps], weight exp(y-eps y^2/2), grid of mesh h.
# min over f with levels >= D of E f^3 N f/(D E f^4), p = 4. Limit eps -> 0 for mesh h -> 0: 3/(16 D). Low modes with multiprecision.
import numpy as np, sys, time
from mpmath import mp, mpf, exp
from scipy.optimize import minimize
def run(Y,h,D,dps=70):
    mp.dps=dps; n=int(round(Y/h))+1; eps=mpf(1)/Y; H=mpf(h); w=lambda y: exp(y-eps*y*y/2)
    m=[w(j*H)*(H/2 if j in (0,n-1) else H) for j in range(n)]; c=[w((j+mpf(1)/2)*H)/H for j in range(n-1)]
    dg=[((c[j] if j<n-1 else 0)+(c[j-1] if j>0 else 0))/m[j] for j in range(n)]
    A=np.diag([float(x) for x in dg])-np.diag([float(c[j]/mp.sqrt(m[j]*m[j+1])) for j in range(n-1)],1); A=np.triu(A)+np.triu(A,1).T; lam=np.linalg.eigvalsh(A); low=lam[lam<D]
    def rec(l):     # solution of (N-l)f=0 from the left; returns f and the residual at the right end, with derivative
        f=[mpf(1)]; g=[mpf(0)]
        for j in range(n):
            a=(dg[j]-l)*m[j]; r=a*f[j]-(c[j-1]*f[j-1] if j else 0); s=a*g[j]-m[j]*f[j]-(c[j-1]*g[j-1] if j else 0)
            if j==n-1: return f,r,s
            f.append(r/c[j]); g.append(s/c[j])
    V=[]
    for l in low:
        l=mpf(l)
        for _ in range(8):
            f,r,s=rec(l); d=r/s; l-=d
            if abs(d)<mpf(10)**(-dps+15): break
        f,r,s=rec(l); V.append([a*b**(mpf(3)/4) for a,b in zip(f,m)])      # constraint sum f_k h_k m_k = 0, h = m^{-1/4} H_k
    Q=[]
    for v in V:
        nn=mp.sqrt(mp.fdot(v,v)); v=[a/nn for a in v]
        for _ in range(2):
            for u in Q: t=mp.fdot(u,v); v=[a-t*b for a,b in zip(v,u)]
        nn=mp.sqrt(mp.fdot(v,v)); Q.append([a/nn for a in v])
    Q=np.array([[float(a) for a in u] for u in Q]); P=lambda x:x-Q.T @ (Q @ x)
    q=np.array([float(m[j]**(-mpf(1)/4)*c[j]**(mpf(1)/4)) for j in range(n-1)]); q2=np.array([float(m[j+1]**(-mpf(1)/4)*c[j]**(mpf(1)/4)) for j in range(n-1)])
    def fg(x):
        x=P(x); S=(x**4).sum(); a=x[:-1]*q; b=x[1:]*q2; d1=b-a; d3=b**3-a**3; E=(d1*d3).sum(); G=np.zeros(n); G[1:]+=(3*b*b*d1+d3)*q2; G[:-1]-=(3*a*a*d1+d3)*q; return E/(D*S),P(G-E/S*4*x**3)/(D*S)
    best=9; k=np.arange(n)/n; rng=np.random.default_rng(0)
    for t in range(6):
        x=np.exp(-((k-rng.uniform(0,.8))/rng.uniform(.1,.6))**2)+.1*rng.normal(size=n)*(t%2)
        for _ in range(3): o=minimize(fg,x/np.abs(x).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=5000,maxfun=9000,maxcor=30)); x=o.x
        best=min(best,o.fun)
    return best,len(low),n-len(low)
if __name__=="__main__":
    for D in (1.,2.):
        for Y in (25,50,100,200,400):
            t=time.time(); r=run(Y,.25,D); print("D=%g x_1^2=%d (x_1=%.1f): min quotient %.3f; %d low levels removed, %d levels kept; limit %.3f  [%.0f s]"%(D,Y,Y**.5,r[0],r[1],r[2],3/16/D,time.time()-t),flush=True)
