# Curated by Paata Ivanisvili
# Test of Lemma 1 and Lemma 6 of constructor_A.md in the plane (evidence only, floating point).
# nu >= 0 lives on a grid in [-1,1]^2 minus the origin.  We minimize
#     t = max over all test pairs (R,a) of |int_R chi(|y|/a) kappa(y) dnu(y)|_inf ,   kappa = k(0,.),
# over all squares R of the grid (sides between the grid points) with 0 in the interior and several a.
#   Lemma 1: constraints nu(Q) = 1 and nu(Q \ Q(0,eps)) >= eps ;  prediction t_min > 0 if kappa has no zero, t_min = 0 can occur otherwise.
#   Lemma 6: constraints nu(Q) = 1 and nu(P) >= c for all 16 dyadic squares P of side 1/2 ; prediction t_min > 0 if kappa is not 0 in one direction.
import sys, numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
def chi(r):                                  # smooth step: 0 on [0,1], 1 on [2,oo)
    u=np.clip(r-1,0,1); return u*u*u*(10-15*u+6*u*u)
KER={
 'beurling e^{-2i th}/r^2':  lambda x,y,r,th: (np.cos(2*th)/r**2,-np.sin(2*th)/r**2),
 'riesz vector y/r^3':       lambda x,y,r,th: (x/r**3,y/r**3),
 'rotating e^{7i th}/r^2':   lambda x,y,r,th: (np.cos(7*th)/r**2,np.sin(7*th)/r**2),
 'spiral e^{i(3th+4log r)}/r^2': lambda x,y,r,th: (np.cos(3*th+4*np.log(r))/r**2,np.sin(3*th+4*np.log(r))/r**2),
 'one riesz y1/r^3':         lambda x,y,r,th: (x/r**3,),
 'y1*y2/r^4':                lambda x,y,r,th: (x*y/r**4,),
}
def run(M,na,name,mode,eps=1/16,onea=False,ext=True):
    # ext: a square with side h in general position contains k or k+1 columns (rows) of the grid; so k x k, k x (k+1), (k+1) x k blocks occur
    g=np.arange(-M,M+1)/M                    # grid points, spacing 1/M
    X,Y=np.meshgrid(g,g,indexing='ij'); X=X.ravel(); Y=Y.ravel()
    keep=(X!=0)|(Y!=0); X=X[keep]; Y=Y[keep]; r=np.hypot(X,Y); th=np.arctan2(Y,X)
    comps=KER[name](X,Y,r,th)
    amin=0.5/M; A=[amin] if onea else list(np.geomspace(amin,0.9,na))
    rows=[]; edges=np.arange(-M-0.5,M+1)/M   # possible sides of squares
    E=len(edges)
    lo=[i for i in range(E) if edges[i]<0]; 
    for i in lo:
        for j in lo:
            for s in range(1,E):
              for s2 in ((s-1,s,s+1) if ext else (s,)):
                if i+s>=E or j+s2>=E or s2<1: continue
                if max(s,s2)==E-1 and s!=s2: continue      # 2M+1 columns only for the full square
                if edges[i+s]<0 or edges[j+s2]<0: continue
                m=(X>edges[i])&(X<edges[i+s])&(Y>edges[j])&(Y<edges[j+s2])
                for a in A:
                    c=chi(r/a)*m
                    if not c.any(): continue
                    for k in comps: rows.append(c*k)
    T=np.array(rows); T=np.unique(np.round(T,12),axis=0); N=len(X)
    Aub=np.vstack([np.hstack([T,-np.ones((len(T),1))]),np.hstack([-T,-np.ones((len(T),1))])]); bub=np.zeros(2*len(T))
    if mode=='lemma1':
        far=(np.maximum(abs(X),abs(Y))>eps).astype(float)
        # an atom at 0 is allowed: nu(Q)=1 means sum <= 1 for the rest
        Aub=np.vstack([Aub,np.append(-far,0),np.append(np.ones(N),0)]); bub=np.append(bub,[-eps,1])
        Aeq=None; beq=None
    else:
        ex=[]
        for p in range(4):
            for q in range(4):
                m=(X>=-1+p/2)&(X<=-1+(p+1)/2)&(Y>=-1+q/2)&(Y<=-1+(q+1)/2); ex.append(np.append(-m.astype(float),0))
        Aub=np.vstack([Aub]+ex); bub=np.append(bub,[-0.02]*16)
        Aeq=np.append(np.ones(N),0)[None,:]; beq=[1]
    c=np.zeros(N+1); c[-1]=1
    s=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*(N+1),method='highs')
    return s.x[-1],len(T),N
if __name__=='__main__':
    if len(sys.argv)>1:                      # finer grid for two kernels
        for name in ('beurling e^{-2i th}/r^2','rotating e^{7i th}/r^2'):
            print('lemma1 |',name,'| grid 17: %.2e'%run(8,6,name,'lemma1')[0],flush=True)
        sys.exit()
    for mode in ('lemma1','lemma6'):
        for name in KER:
            out=[]
            for M in (3,4,5,6):
                t,nt,N=run(M,6,name,mode); out.append('%.2e'%t)
            print(mode,'|',name,'| t_min for grids 7,9,11,13:',' '.join(out),flush=True)
