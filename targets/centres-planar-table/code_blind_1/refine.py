# Curated by Paata Ivanisvili
# (1) convergence in N for the contact set {0,pi/2,pi}; (2) local search over the contact triple (N=48), random starts.
import sys, numpy as np
from scipy.optimize import minimize
from supopt import setup, solve
mode=int(sys.argv[1]); what=sys.argv[2]; rng=np.random.default_rng(5)
P=lambda al: np.column_stack([np.cos(al),np.sin(al)])
if what=="conv":
    vals=[]
    for N in (40,80,120,160):
        S=setup(N); b=-1
        for k in range(6 if mode==6 else 2):
            h0=None
            if mode==6 and k==0:
                f=0.90824286; th=S[0]; q=[]; t=np.linspace(-f,f,400)
                x=np.cumsum(1+np.cos(f)/np.cos(t)**2*1.0)*0
                rho=1+np.cos(f)/np.cos(t)**2; dt=t[1]-t[0]
                X=np.concatenate([[0],np.cumsum((rho*np.cos(t))[:-1]+(rho*np.cos(t))[1:])*dt/2]); Y=np.concatenate([[0],-np.cumsum((rho*np.sin(t))[:-1]+(rho*np.sin(t))[1:])*dt/2])
                q=np.column_stack([X-X[-1]/2,Y]); h0=(S[1] @ q.T).max(1); h0*=2*np.pi/(S[6] @ h0)
            v,bad,h=solve(N,mode,None if mode==6 else P(np.array([0,np.pi/2,np.pi])),S,rng,h0)
            if bad<1e-7: b=max(b,v)
        vals.append((N,b)); print("conv",mode,N,"%.9f"%b,flush=True)
    for (n1,v1),(n2,v2) in zip(vals,vals[1:]): print("Richardson",mode,n1,n2,"%.8f"%((v2*n2**2-v1*n1**2)/(n2**2-n1**2)))
else:
    N=40; S=setup(N)
    def F(al):
        a=np.sort(np.mod(al,2*np.pi)); g=np.diff(np.append(a,a[0]+2*np.pi))
        if g.max()>np.pi+1e-12: return 1+g.max()-np.pi
        v,bad,h=solve(N,mode,P(a),S,rng,None); return -v if bad<1e-6 else 0.
    for k in range(6):
        while True:
            al=np.sort(rng.uniform(0,2*np.pi,3)); g=np.diff(np.append(al,al[0]+2*np.pi))
            if g.max()<=np.pi-.1: break
        r=minimize(F,al,method='Nelder-Mead',options=dict(maxfev=90,initial_simplex=al+np.vstack([np.zeros(3),.5*np.eye(3)])))
        print("triple",mode,k,"start",np.round(al,3),"end",np.round(np.sort(np.mod(r.x,2*np.pi)),3),"%.6f"%-r.fun,flush=True)
