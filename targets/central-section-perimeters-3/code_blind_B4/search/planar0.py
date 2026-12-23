# exploration (floating point): min / max of A = int (rho-rho0) dr/|sin r| over symmetric convex polygons of perimeter 2 pi through P0=(rho0,0)
import numpy as np, sys
from scipy.optimize import minimize
M0=np.sqrt(np.pi**2/4-1); H0=0.57
def Lam(a,b):
    d=b-a
    with np.errstate(all='ignore'):
        r=np.where(np.abs(d)>1e-7*(a+b),(np.log(b)-np.log(a))/np.where(d==0,1,d),2/(a+b))
    return r
def A_of(V,rho0):
    X,Y=V[:,0],V[:,1]
    s=rho0*np.log(Y[0]/(2*rho0))+rho0*np.log(Y[-1]/(2*rho0))
    if len(V)>1:
        cr=X[:-1]*Y[1:]-X[1:]*Y[:-1]; s+=np.sum(cr*Lam(Y[:-1],Y[1:]))
    return s
def full(V,rho0):
    P=np.array([[rho0,0.]]); return np.vstack([P,V,-P])
def L_of(V,rho0):
    W=full(V,rho0); return np.sum(np.hypot(*(W[1:]-W[:-1]).T))
def conv(V,rho0):
    W=full(V,rho0); W=np.vstack([W,-V[:1]])
    E=W[1:]-W[:-1]; return E[:-1,0]*E[1:,1]-E[:-1,1]*E[1:,0]
def dist(V,rho0):
    W=full(V,rho0); E=W[1:]-W[:-1]; c=W[:-1,0]*W[1:,1]-W[:-1,1]*W[1:,0]
    return c/np.hypot(E[:,0],E[:,1])
def rho_at(V,rho0,ang):
    W=full(V,rho0); W=np.vstack([W,-V,W[:1]]); a=np.unwrap(np.arctan2(W[:,1],W[:,0])); ang=ang%(2*np.pi)
    i=np.searchsorted(a,ang)-1; i=min(max(i,0),len(W)-2); P,Q=W[i],W[i+1]; e=np.array([np.cos(ang),np.sin(ang)])
    d=Q-P; return (P[0]*d[1]-P[1]*d[0])/(e[0]*d[1]-e[1]*d[0])
def mfun(d):
    h=np.sqrt(np.pi**2/4-d*d)
    if h>=np.pi/2: return 0.
    lo,hi=0,np.pi/2
    for _ in range(40):
        m=(lo+hi)/2
        if m+np.cos(m)<np.pi/2/h: lo=m
        else: hi=m
    return h*np.sin(lo)
def run(rho0,K,sign,n=30,seed=0,perp=True,H=H0,M=M0):
    rng=np.random.default_rng(seed); best=None
    cons=[{'type':'eq','fun':lambda z:L_of(z.reshape(-1,2),rho0)-np.pi},{'type':'ineq','fun':lambda z:conv(z.reshape(-1,2),rho0)},
          {'type':'ineq','fun':lambda z:M**2-np.sum(z.reshape(-1,2)**2,1)},{'type':'ineq','fun':lambda z:dist(z.reshape(-1,2),rho0)-H}]
    if perp:
        def pc(z):
            V=z.reshape(-1,2); out=[rho_at(V,rho0,np.pi/2)-mfun(rho0)] if rho0>1 else [1.]
            for v in V:
                d=min(np.hypot(*v),M0); out.append(rho_at(V,rho0,np.arctan2(v[1],v[0])+np.pi/2)-mfun(d) if d>1.0 else 1.)
            return np.array(out)
        cons.append({'type':'ineq','fun':pc})
    for t in range(n):
        a=np.sort(rng.uniform(.15,np.pi-.15,K)); d=rng.uniform(.8,M,K); V=np.c_[d*np.cos(a),d*np.sin(a)]
        try: r=minimize(lambda z:sign*A_of(np.c_[z[::2],np.maximum(z[1::2],1e-6)],rho0),V.ravel(),constraints=cons,method='SLSQP',options={'maxiter':120,'ftol':1e-9})
        except Exception as e: continue
        z=r.x
        viol=max(abs(L_of(z.reshape(-1,2),rho0)-np.pi),*(max(0,-c['fun'](z).min()) for c in cons[1:]))
        if viol<1e-6 and (best is None or r.fun<best[0]-1e-9): best=(r.fun,z.reshape(-1,2).copy())
    return best
if __name__=='__main__':
    for rho0 in (.6,.7,.8,.9,1.,1.05,1.1,1.15,1.2):
        line=f'{rho0:.2f} '
        for perp in (False,True):
            v=[(run(rho0,K,1,n=10,seed=K,perp=perp),K) for K in (1,2,3)]
            v=[(b[0],K,b[1]) for b,K in v if b is not None]
            if v:
                b=min(v,key=lambda t:t[0]); line+=f' min(perp={perp}) {b[0]:.4f} K={b[1]} '+' '.join(f'({q[0]:.3f},{q[1]:.3f})' for q in b[2])
        b=run(rho0,6,-1,n=3,seed=1,perp=False)
        if b: line+=f'  max {-b[0]:.4f}'
        print(line,flush=True)
