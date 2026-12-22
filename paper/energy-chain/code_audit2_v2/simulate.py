"""Second paper audit of version 2: numbers of Section 11, and Proposition 5.1 (cone estimate) and Lemma 2.2 on computed solutions (own code, RK4)."""
import numpy as np
def run(u,f,T,dt,every,extra=None):
    n=len(u); w=lambda v,t:np.concatenate([[f(t)],v[:-1]**2])-v*np.concatenate([v[1:],[v[-1]]]); t=0; Q=0.; H=[];tt=[];pk=0;arg=None
    N=int(round(T/dt))
    for i in range(N+1):
        if u[:n-20].max()>pk: j=int(u[:n-20].argmax()); pk=u[j]; arg=(j,t)
        if i%every==0: H.append(Q+np.cumsum(u*u)); tt.append(t)          # heights Q_k(t), k>=0
        q1=f(t)*u[0]; k1=w(u,t); k2=w(u+dt/2*k1,t+dt/2); k3=w(u+dt/2*k2,t+dt/2); k4=w(u+dt*k3,t+dt); un=u+dt/6*(k1+2*k2+2*k3+k4)
        Q-=2*dt*(q1+4*f(t+dt/2)*((u[0]+un[0])/2+dt/8*(k1[0]-k4[0]))+f(t+dt)*un[0])/6; u=un; t+=dt
    return np.array(H),np.array(tt),pk,arg,u
H,tt,pk,arg,u=run(np.zeros(700),lambda t:1.,300,.01,500); print(f"front, f=1, zero data: largest value {pk:.6f} at site {arg[0]}, t={arg[1]:.2f} (paper: 1.40069...)")
E=(H[-1]-np.concatenate([[H[-1][0]-u[0]**2],H[-1][:-1]])); 
for n in(4,8,16,32): print(f"  largest window average, n={n}: {max(((h[n-1:]-np.concatenate([[h[0]-0]*1,h[:-n]]))[1:]/n).max() for h in H):.3f}",end=';')
print(' (paper: 1.246, 1.132, 1.066, 1.033; coarse time grid here)')
rng=np.random.default_rng(0)
for name,u0,f in(('random data, f random steps',rng.random(1600),(lambda r:lambda t:float(r[int(t*2)%400]))(rng.integers(0,2,400))),('data 0/1 blocks, f=1',(np.arange(1600)//37%2).astype(float),lambda t:1.),('data 1, f=0',np.ones(1600),lambda t:0.)):
    H,tt,pk,arg,u=run(u0.copy(),f,300,.01,250); worst=-1e9; end=0
    for a in range(len(tt)):
        for b in range(a+4,len(tt)):
            tau=tt[b]-tt[a]; d=np.arange(int(np.ceil(2.9*tau)),int(4*tau)+1)
            for D in d[::max(1,len(d)//6)]:
                if D<1200: worst=max(worst,(H[b][D:1500]-H[a][:1500-D]-D**3/27/tau**2).max())
    print(f"{name}: max u = {pk:.4f}; sup of Q_X(t)-Q_y(s)-(X-y)^3/(27 tau^2) over 10<=tau<=300, 2.9<=(X-y)/tau<=4: {worst:.3f}; max u_k-(1+1.2 sqrt(k+5)) = {(u-(1+1.2*np.sqrt(np.arange(len(u))+5))).max():.2f}",flush=True)
