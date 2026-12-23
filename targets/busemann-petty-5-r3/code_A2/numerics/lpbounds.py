# Curated by Paata Ivanisvili
# flat-linear icosahedral system, linear constraints only (delta>=0, zeros on the axes, |curvature|<=MU): how large can phi be?
import numpy as np, cvxpy as cp, sys
from icobasis import *
K=int(sys.argv[1]); ng=int(sys.argv[2]); MU=float(sys.argv[3])
P,W=tri_grid(max(44,K//2+14))
G,_=tri_grid(ng)
G=np.vstack([G]+[np.array([ (1-t)*a+t*b for t in np.linspace(.03,.97,ng)]) for a,b in ((p5,p3),(p3,p2),(p2,p5))]+[np.array([p5,p3,p2])]);G/=np.linalg.norm(G,axis=1)[:,None]
ks,B,Bg=basis(K,P,W,extra=G)
F=Bg[:,0,:];N=F.shape[1];m=np.array([mk(k) for k in ks]);n=len(ks)
c=cp.Variable(n);e=cp.Variable()
phi=F.T@c;d=e-(F.T*(1+m))@c
cons=[d>=0,d[N-3:]==0]
arr=Bg[:,3:,:]
for mult in (np.ones(n),m):
    h=[(arr[:,i].T*mult)@c for i in range(3)]
    cons.append(cp.SOC(MU-(h[0]+h[2])/2,cp.vstack([(h[0]-h[2])/2,h[1]])))
def run(name,obj):
    pr=cp.Problem(cp.Maximize(obj),cons);pr.solve(solver=cp.CLARABEL)
    cc=c.value;L=ks*(ks+1.);x=L*cc**2
    ph=F.T@cc
    print('%-22s %.4f  e=%.4f a6=%.4f  phi range %.3f %.3f  D=%.2f Dphi=%.4f 4e/(Dphi+Dpsi)=%.2f'%(name,pr.value,e.value,cc[0],ph.min(),ph.max(),x.sum()/(m**2*x).sum(),x.sum(),4*e.value/(x.sum()+(m**2*x).sum())),flush=True)
run('max a6',c[0]);run('max -a6',-c[0]);run('max e',e)
for nm,i in (('p5',N-3),('p3',N-2),('p2',N-1)):
    run('max phi(%s)'%nm,phi[i]);run('max -phi(%s)'%nm,-phi[i])
run('max phi(p5)-phi(p3)',phi[N-3]-phi[N-2]);run('max phi(p3)-phi(p5)',phi[N-2]-phi[N-3])
for k_ in range(1,4): run('max c_%d'%ks[k_],c[k_]);run('max -c_%d'%ks[k_],-c[k_])
