# Curated by Paata Ivanisvili
# LP: maximise u(0)-sup_E u over subharmonic u (real zeros, optional complex zeros) with the VERTICAL VARIATION constraint
#   (V)  int_{-inf}^{inf} |u_x(x+iy)| dy <= pi  for every x   (limit form of Descartes' rule on vertical lines)
import numpy as np, sys, time
import scipy.sparse as sp
from scipy.optimize import linprog
def F(z):  # antiderivative of log: int log(z-t)dt over t = -(z-t)(log(z-t)-1)
    with np.errstate(all='ignore'):
        r=z*(np.log(z)-1); r=np.where(z==0,0,r)
    return r
def setup(R=5.,h0=.02,h1=.1,s=2.,cplx=True):
    e=np.concatenate([np.arange(-R,-.5,h1),np.arange(-.5,1.5,h0),np.arange(1.5,1+R+1e-9,h1)]); e=np.unique(np.round(e,6))
    return e
def solve(E,s,R=5.,h0=.02,h1=.1,V=True,cplx=True,Lang=False,verbose=False):
    e=setup(R,h0,h1,s); a,b=e[:-1],e[1:]; w=b-a; nr=len(a); lo,hi=e[0],e[-1]
    # real cells: variables = mass in the cell
    def U(z): z=np.asarray(z,complex)[:,None]; return ((F(z-a)-F(z-b))/w).real
    def G(z): z=np.asarray(z,complex)[:,None]; return ((np.log(z-a)-np.log(z-b))/w).real
    # far part: density s/2pi outside [lo,hi]; u_far(z)=(s/2pi) Re int log(1-(z-c)/(t-c)) , c=center
    c=(lo+hi)/2; H=(hi-lo)/2
    def Ufar(z): z=np.asarray(z,complex)-c; return (s/2/np.pi)*(( -(H-z)*np.log(1-z/H)-(H+z)*np.log(1+z/H) )).real*(1.)  # derivative = log((H-z)/(H+z))
    def Gfar(z): z=np.asarray(z,complex)-c; return (s/2/np.pi)*(np.log((H-z)/(H+z))).real
    W=[]
    if cplx:
        ys=np.array([.03,.07,.15,.3,.6,1.2,2.5]); xs=np.concatenate([np.arange(lo+.25,-.5,.5),np.arange(-.5,1.55,.1),np.arange(1.75,hi,.5)]); W=np.array([x+1j*y for x in xs for y in ys])
    nc=len(W)
    def Uc(z): z=np.asarray(z,complex)[:,None]; return .5*(np.log(abs(z-W))+np.log(abs(z-W.conj()))) if nc else np.zeros((len(z),0))
    def Gc(z): z=np.asarray(z,complex)[:,None]; return .5*((1/(z-W)).real+(1/(z-W.conj())).real) if nc else np.zeros((len(z),0))
    nv=nr+nc+1 # last = t (sup over E)
    eps=1e-9j
    xE=np.unique(np.concatenate([np.linspace(p,q,max(3,int((q-p)/h0)*2+1)) for p,q in E]))
    A=np.hstack([U(xE+eps),Uc(xE+eps),-np.ones((len(xE),1))]); rhs=-Ufar(xE+eps)
    rows=[A]; r=[rhs]
    obj=-np.concatenate([U(np.array([0+eps]))[0],Uc(np.array([0+eps]))[0],[-1.]]); const=Ufar(np.array([0+eps]))[0]
    if Lang: # nu(strip) - s l/2pi in [-1,1] only (Langer)
        pass
    Aub=sp.csr_matrix(np.vstack(rows)); bub=np.concatenate(r); naux=0
    if V:
        y=np.concatenate([[0],np.geomspace(.01,60,46)]); ym=(y[1:]+y[:-1])/2; dy=np.diff(y); xg=np.unique(np.round(np.concatenate([np.arange(lo+.3,-.5,.25),np.arange(-.5,1.5,.05),np.arange(1.5,hi-.3,.25)])+.0033,5))
        blocks=[];k=len(ym);nx=len(xg)
        Z=(xg[:,None]+1j*ym[None,:]).ravel(); M=np.hstack([G(Z),Gc(Z),np.zeros((len(Z),1))]); m0=Gfar(Z)
        Ms=sp.csr_matrix(M); I=sp.identity(len(Z),format='csr')
        T=sp.csr_matrix((np.tile(dy,nx),(np.repeat(np.arange(nx),k),np.arange(nx*k))),shape=(nx,nx*k))
        Aub=sp.vstack([sp.hstack([Aub,sp.csr_matrix((Aub.shape[0],nx*k))]), sp.hstack([Ms,-I]), sp.hstack([-Ms,-I]), sp.hstack([sp.csr_matrix((nx,nv)),T])]).tocsr()
        tail=0.0
        bub=np.concatenate([bub,-m0,m0,np.full(nx,np.pi/2-tail)]); naux=nx*k
    cst=np.concatenate([obj,np.zeros(naux)])
    bounds=[(0,None)]*(nr+nc)+[(None,None)]+[(0,None)]*naux
    # total mass in window: s*(hi-lo)/2pi + [-1,1]
    row=np.zeros(nv+naux); row[:nr+nc]=1; M0=s*(hi-lo)/2/np.pi
    Aub=sp.vstack([Aub,sp.csr_matrix(row),sp.csr_matrix(-row)]).tocsr(); bub=np.concatenate([bub,[M0+1],[-(M0-1)]])
    t0=time.time(); res=linprog(cst,A_ub=Aub,b_ub=bub,bounds=bounds,method='highs-ipm')
    if res.status!=0: return None,res.message
    v=-res.fun+const
    sol=res.x[:nr+nc]
    if verbose:
        mid=(a+b)/2; print("  real density (nonzero cells):",[(round(mid[i],2),round(sol[i]/w[i],2)) for i in range(nr) if sol[i]/w[i]>1e-3][:60]); print("  complex:",[(np.round(W[j],2),round(sol[nr+j],3)) for j in range(nc) if sol[nr+j]>1e-3])
        print("  time",round(time.time()-t0,1))
    return v,sol
if __name__=="__main__":
    for s in (.5,2.,4.):
        for E in ([(.5,1.)],[(.75,1.)],[(.2,.45),(.75,1.)],[(.1,.2),(.6,1.)]):
            d=sum(q-p for p,q in E); 
            v,_=solve(E,s,cplx=True,verbose=False); g=np.log(4/d); 
            print("s=%.1f E=%s: V-class sup u(0)-sup_E u = %s ; log(4/|E|)=%.3f ; Chebyshev log %.3f"%(s,E,None if v is None else round(v,3),g,np.log(2/d-1+np.sqrt((2/d-1)**2-1))),flush=True)
