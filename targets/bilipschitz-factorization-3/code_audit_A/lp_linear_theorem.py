# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): numerical attack on Theorem 2 (case Q=0, F harmonic).
# For harmonic F the equation L_F(psi,mu)=eF is Delta(psi F + V.grad F)=eF. So with w0: Delta w0 = eF one needs a
# harmonic H with |w0+H-V.grad F| <= C|F| and |DV| <= C. LP on a grid (necessary condition at resolution h).
# e is then replaced by the sign pattern given by the dual solution (ascent for the worst e).
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog
class Grid:
    def __init__(s,n,K=40):
        t=(np.arange(n)+0.5)/n*2-1; X,Y=np.meshgrid(t,t,indexing='ij'); Z=X+1j*Y
        s.h=2/n; m=np.abs(Z)<1-0.3*s.h; idx=-np.ones((n,n),int); idx[m]=np.arange(m.sum()); s.z=Z[m]; s.N=m.sum()
        e1=[(idx[i,j],idx[i+1,j]) for i in range(n-1) for j in range(n) if m[i,j] and m[i+1,j]]
        e2=[(idx[i,j],idx[i,j+1]) for i in range(n) for j in range(n-1) if m[i,j] and m[i,j+1]]
        s.ed=np.array(e1+e2); s.K=K
        E=len(s.ed); r=np.repeat(np.arange(E),2); s.D=sp.csr_matrix((np.tile([-1.,1.],E),(r,s.ed.ravel())),shape=(E,s.N))/s.h
        d=np.abs(s.z[:,None]-s.z[None,:]); np.fill_diagonal(d,1)
        s.L=np.log(d)/(2*np.pi)*s.h**2
        # self cell: mean of log|z| over a square of side h
        np.fill_diagonal(s.L,(np.log(s.h)-1.0611)/(2*np.pi)*s.h**2)
        k=np.arange(K+1); P=s.z[:,None]**k; s.H=np.hstack([P.real,P.imag[:,1:]])
def solve(g,F,Fx,Fy,e,verbose=False):
    w0=g.L @ (e*F); N=g.N; nh=g.H.shape[1]
    # variables: V1(N),V2(N),c(nh),C
    A1=sp.hstack([-sp.diags(Fx),-sp.diags(Fy),sp.csr_matrix(g.H),-sp.csr_matrix(np.abs(F)[:,None])])
    A2=sp.hstack([sp.diags(Fx),sp.diags(Fy),-sp.csr_matrix(g.H),-sp.csr_matrix(np.abs(F)[:,None])])
    E=g.D.shape[0]; O=sp.csr_matrix((E,N)); Oh=sp.csr_matrix((E,nh)); one=-sp.csr_matrix(np.ones((E,1)))
    rows=[A1,A2]
    for sg in (1,-1): rows+= [sp.hstack([sg*g.D,O,Oh,one]),sp.hstack([O,sg*g.D,Oh,one])]
    A=sp.vstack(rows).tocsr(); b=np.concatenate([-w0,w0,np.zeros(4*E)])
    # scaling of the first rows
    sc=1/np.maximum(np.abs(F)+g.h*np.hypot(Fx,Fy),1e-12); S=sp.diags(np.concatenate([sc,sc,np.ones(4*E)])); A=S @ A; b=S @ b
    c=np.zeros(2*N+nh+1); c[-1]=1
    r=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]*(2*N+nh)+[(0,None)],method='highs-ipm')
    if r.status!=0: return None,None
    lam=-r.ineqlin.marginals; l1=lam[:N]*sc; l2=lam[N:2*N]*sc
    chi=g.L.T @ (l1-l2)   # d C / d (eF) up to sign
    return r.x[-1],chi
def worst(g,F,Fx,Fy,it=4):
    e=np.ones(g.N); best=[]; 
    for k in range(it):
        C,chi=solve(g,F,Fx,Fy,e)
        if C is None: best.append(np.nan); break
        best.append(C); en=np.sign(F*chi)
        if np.all(en==e): break
        # choose the sign that increases
        e=en if np.sum(en*F*chi)*np.sign(np.sum(e*F*chi)+1e-300)>=0 else -en
    return best
def poly(c,z):  # F=Re p, p=sum c_k z^k
    p=np.polyval(c[::-1],z); dp=np.polyval((c*np.arange(len(c)))[1:][::-1],z); return p.real,dp.real,-dp.imag
if __name__=='__main__':
    g=Grid(int(sys.argv[1]) if len(sys.argv)>1 else 32); print('nodes',g.N)
    t0=time.time()
    for name,c in [('1',[1.]),('x',[0,1.]),('1+x',[1.,1.]),('Re z^2',[0,0,1.]),('Re z^4',[0,0,0,0,1.]),('0.1+Re z^4',[.1,0,0,0,1.])]:
        F,Fx,Fy=poly(np.array(c,complex),g.z); m=np.abs(F).max(); print(name,worst(g,F/m,Fx/m,Fy/m,3),round(time.time()-t0,1),flush=True)
