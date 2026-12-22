# Curated by Paata Ivanisvili
"""Numerical experiment (evidence only): the best gamma for which there are functions psi>=0, Psi=(Psi_h,Psi_v), |Psi|<=psi on the unit ball, rotationally symmetric
about the axis v, such that for EVERY symmetric matrix N>=0 with trace 1 the field Y=psi x-N Psi satisfies div Y <= gamma-<x,v>.
Then <g,v> <= gamma for every convex body K in the unit ball that contains N(ball) for one such N (contact points: N=sum lambda_j p_j p_j^T).
Pointwise condition: the matrix [[d_r Psi_h-G, (d_t Psi_h+d_r Psi_v)/2],[.,d_t Psi_v-G]] is >=0 and Psi_h/r>=G, with G=d psi+x.grad psi-gamma+t.
P1 finite elements on a polar mesh of the meridian half disc, second-order cone program.  usage: python3 universal_certificate.py d nr nth"""
import sys,time,numpy as np,cvxpy as cp,scipy.sparse as sp
from scipy.integrate import quad
from scipy.optimize import brentq
def cd(d):
    X=lambda g:quad(lambda t:(t-g)*t**(d-2)*(1-t*t)**.5,(d+1)*g/d,1,epsabs=1e-13)[0]-((d+1)*g/d)**d/((d-1)*d*(d+1))
    return brentq(X,1e-3,d/(d+1)-1e-9,xtol=1e-13)
def mesh(nr,nth):
    R=np.linspace(0,1,nr+1)[1:]; A=np.linspace(-np.pi/2,np.pi/2,nth+1); P=[(0.,0.)]+[(r*np.cos(a),r*np.sin(a)) for r in R for a in A]; P=np.array(P); P[np.abs(P)<1e-14]=0
    I=lambda i,j:1+i*(nth+1)+j; T=[(0,I(0,j),I(0,j+1)) for j in range(nth)]
    for i in range(nr-1):
        for j in range(nth):
            a,b,c,e=I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1); T+=[(a,b,c),(a,c,e)] if (i+j)%2 else [(a,b,e),(b,c,e)]
    return P,np.array(T)
def solve(d,nr,nth,verbose=False):
    P,T=mesh(nr,nth); n=len(P); m=len(T); r,t=P[:,0],P[:,1]
    x,y=r[T],t[T]; D=(x[:,1]-x[:,0])*(y[:,2]-y[:,0])-(x[:,2]-x[:,0])*(y[:,1]-y[:,0])
    gx=np.c_[y[:,1]-y[:,2],y[:,2]-y[:,0],y[:,0]-y[:,1]]/D[:,None]; gy=np.c_[x[:,2]-x[:,1],x[:,0]-x[:,2],x[:,1]-x[:,0]]/D[:,None]
    row=np.repeat(np.arange(m),3); Dx=sp.csr_matrix((gx.ravel(),(row,T.ravel())),(m,n)); Dy=sp.csr_matrix((gy.ravel(),(row,T.ravel())),(m,n))
    psi=cp.Variable(n,nonneg=True); H=cp.Variable(n); V=cp.Variable(n); g=cp.Variable()
    con=[cp.SOC(psi,cp.vstack([H,V])),H[np.where(r==0)[0]]==0]
    a=Dx@H; b=(Dy@H+Dx@V)/2; c=Dy@V; px=Dx@psi; py=Dy@psi
    for k in range(3):
        i=T[:,k]; S=sp.csr_matrix((np.ones(m),(np.arange(m),i)),(m,n)); G=d*(S@psi)+cp.multiply(r[i],px)+cp.multiply(t[i],py)-g+t[i]
        con.append(cp.SOC(a+c-2*G,cp.vstack([2*b,a-c])))
        if d>2: con.append(S@H-cp.multiply(r[i],G)>=0)
    pr=cp.Problem(cp.Minimize(g),con); t0=time.time(); pr.solve(solver=cp.CLARABEL,verbose=verbose); return g.value,pr.status,time.time()-t0,(P,T,psi.value,H.value,V.value)
if __name__=='__main__':
    d,nr,nth=map(int,sys.argv[1:4]); g,st,tm,_=solve(d,nr,nth); print('d=%d mesh %dx%d: gamma=%.5f, c_d=%.5f, ratio=%.4f, sqrt((d-1)/(d+1))=%.5f, d/(d+1)=%.5f'%(d,nr,nth,g,cd(d),g/cd(d),((d-1)/(d+1))**.5,d/(d+1)),st,'%.0fs'%tm,flush=True)
