"""Curated by Paata Ivanisvili.
Illustration (evidence only) of the two halves of the one-scale estimate on computed solutions, at moderate scales l.
For a solution up to time T0 put A = max(1, largest average of u_k^2 over windows of >= 2l sites, all times) and v = A^{-1/2} u(A^{-1/2} .).
For many (X,t0) we record  a = max_s  -G(y_R(s),s)          (cone estimate: should be O(l^{1-alpha}))
                           b = max_{s, k in K(s)} -G(k,s)      (comparison with the plane)
                           c = max_{l<=n<=2l} -G(X-n,t0) = max (window energy - n).   All divided by l."""
import numpy as np
rng=np.random.default_rng(11)
N=1300; T0=360.0; dt=0.02; sk=10
def rhs(u,f):
    d=np.empty_like(u); d[0]=f-u[0]*u[1]; d[1:-1]=u[:-2]**2-u[1:-1]*u[2:]; d[-1]=u[-2]**2-u[-1]*u[-1]; return d
sw=rng.random(4000)<.6
cases={"front":(lambda t,u:1.0,np.zeros(N)),"random":(lambda t,u:float(sw[int(t/3)]),(rng.random(N)<.7)*1.0),
 "blocks":(lambda t,u:float(int(t/50)%2==0),((np.arange(N)//60)%2==0)*1.0)}
print("Curated by Paata Ivanisvili")
for name,(fun,u) in cases.items():
    steps=int(round(T0/dt)); rec=[]; qm=0.0; Qm=[]
    for s in range(steps+1):
        f=fun(s*dt+1e-9,u)
        if s%sk==0: rec.append(u[:1000].copy()); Qm.append(qm)
        k1=rhs(u,f); k2=rhs(u+.5*dt*k1,f); k3=rhs(u+.5*dt*k2,f); k4=rhs(u+dt*k3,f); un=u+dt/6*(k1+2*k2+2*k3+k4)
        qm-=dt*f*(u[0]+un[0]); u=un
    U=np.array(rec); Qm=np.array(Qm); times=np.arange(len(Qm))*dt*sk
    cs=np.concatenate([np.zeros((U.shape[0],1)),np.cumsum(U**2,axis=1)],axis=1); Q=Qm[:,None]+cs            # column j <-> site j-1
    for l in (25,50,100,200):
        A=1.0
        for n in range(2*l,900,max(1,l//5)): A=max(A,((cs[:,n:]-cs[:,:-n])/n).max())
        QA=Q/A; tv=times*np.sqrt(A); a=b=c=-9.0
        for it in range(40,len(tv),45):
            for X in range(l,900,max(7,l//6)):
                t0=tv[it]; tau=t0-tv[:it+1]; G=QA[:it+1]-QA[it,X+1]+(X-np.arange(-1,1000))[None,:]-2*tau[:,None]
                h1=0.3*l; ok=(tau>=h1)&(tau<=2.5*l)&(X-3*tau>=-1)
                if ok.any():
                    idx=np.where(ok)[0]; y=np.floor(X-3*tau[idx]).astype(int); a=max(a,(-G[idx,y+1]).max())
                    for j,yy in zip(idx[::4],y[::4]): b=max(b,(-G[j,max(1,yy-2*l+1):yy+2]).max() if yy>=0 else -9)
                n=np.arange(l,min(2*l,X+1)+1); c=max(c,(-G[it,X-n+1]).max())
        print("%-7s l=%4d  A=%.4f  a/l=%.3f  b/l=%.3f  c/l=%.3f"%(name,l,A,a/l,b/l,c/l),flush=True)
