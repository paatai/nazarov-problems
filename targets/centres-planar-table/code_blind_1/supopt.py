# Curated by Paata Ivanisvili
# Own optimizer: polygons with N equally spaced outer normals, variables = support numbers h_i (convexity is linear).
# perimeter L = c^T h, first moment of the boundary M = h^T Q h (exact for polygons), Steiner point linear in h.
# modes: 2: M/L, 3: (M/L)/(L/pi)  [K in unit disc, K contains 3 points p_j of the unit circle with 0 in their hull]
#        6: (M/L - s_y)/(L/pi)    [no constraint but convexity]
import sys, numpy as np
from scipy.optimize import minimize
def setup(N):
    th=-np.pi/2+2*np.pi*np.arange(N)/N; d=2*np.pi/N; I=np.eye(N); P=np.roll(I,1,axis=1); Mi=np.roll(I,-1,axis=1)
    U=np.column_stack([np.cos(th),np.sin(th)]); T=np.column_stack([-np.sin(th),np.cos(th)])
    D=(P+Mi-2*np.cos(d)*I)/np.sin(d)                      # edge lengths
    a=(P-np.cos(d)*I)/np.sin(d); b=(np.cos(d)*I-Mi)/np.sin(d) # tangential coordinates of the end/start vertex of edge i
    vx=U[:,[0]]*I+T[:,[0]]*a; vy=U[:,[1]]*I+T[:,[1]]*a     # vertex between normals i,i+1
    my=U[:,[1]]*I+T[:,[1]]*(a+b)/2
    Q=D.T @ my; Q=(Q+Q.T)/2
    # Steiner point: vertices weighted by exterior angle d
    s=vy.sum(0)*d/(2*np.pi)
    return th,U,D,vx,vy,Q,D.sum(0),s
def solve(N,mode,p,S,rng,h0=None):
    th,U,D,vx,vy,Q,c,s=S
    def f(h):
        L=c @ h; M=h @ Q @ h; gM=2*Q @ h
        if mode==2: return -M/L, -(gM/L-M/L**2*c)
        if mode==3: return -np.pi*M/L**2, -np.pi*(gM/L**2-2*M/L**3*c)
        if mode==6: return -np.pi*(M/L**2-s @ h/L), -np.pi*(gM/L**2-2*M/L**3*c-s/L+(s @ h)/L**2*c)
    cons=[dict(type='ineq',fun=lambda h:D @ h,jac=lambda h:D)]
    if mode!=6:
        low=(U @ p.T).max(1)
        cons.append(dict(type='ineq',fun=lambda h:h-low,jac=lambda h:np.eye(N)))
        cons.append(dict(type='ineq',fun=lambda h:1-(vx @ h)**2-(vy @ h)**2,jac=lambda h:-2*(vx @ h)[:,None]*vx-2*(vy @ h)[:,None]*vy))
        if h0 is None:
            lam=rng.uniform(); disc=np.cos(np.pi/N)*np.ones(N); h0=lam*low+(1-lam)*disc
    else:
        cons.append(dict(type='eq',fun=lambda h:np.array([c @ h-2*np.pi]),jac=lambda h:c[None,:]))
        if h0 is None:
            q=rng.normal(size=(rng.integers(3,9),2)); h0=(U @ q.T).max(1); h0*=2*np.pi/(c @ h0)
    r=minimize(f,h0,jac=True,constraints=cons,method='SLSQP',options=dict(maxiter=500,ftol=1e-12))
    bad=max(-(D @ r.x).min(),0)
    if mode!=6: bad=max(bad,-(r.x-low).min(),((vx @ r.x)**2+(vy @ r.x)**2).max()-1)
    return -r.fun,bad,r.x
if __name__=="__main__":
    mode=int(sys.argv[1]); N=int(sys.argv[2]); runs=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4])); S=setup(N); best=(-1,)
    for k in range(runs):
        if mode!=6:
            while True:
                al=np.sort(rng.uniform(0,2*np.pi,3)); g=np.diff(np.append(al,al[0]+2*np.pi))
                if g.max()<=np.pi: break
            if k%4==1:
                t=rng.uniform(-.5,.5); al=np.array([t,np.pi/2,np.pi+t])
            if k%4==2: al=np.array([0,np.pi/2,np.pi])
            p=np.column_stack([np.cos(al),np.sin(al)])
        else: p=None; al=np.zeros(3)
        v,bad,h=solve(N,mode,p,S,rng); print(mode,N,k,"%.8f"%v,"viol %.0e"%bad,np.round(al,3),flush=True)
        if bad<1e-7 and v>best[0]: best=(v,h,al)
    print("BEST",mode,N,"%.9f"%best[0],best[2]); np.savetxt("best_mode%d_N%d.txt"%(mode,N),best[1],header="Curated by Paata Ivanisvili; support numbers, contact angles "+str(best[2]))
