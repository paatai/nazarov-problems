# Curated by Paata Ivanisvili
# flat-linear icosahedral system: maximise (D_phi+D_psi)/(4e) under the linear constraints only (convex-concave iteration, several starts)
import numpy as np, cvxpy as cp, sys
from icobasis import *
MODE=sys.argv[5];ONLYPHI=int(sys.argv[6]);K=int(sys.argv[1]); ng=int(sys.argv[2]); MU=float(sys.argv[3])
P,W=tri_grid(max(44,K//2+14))
G,_=tri_grid(ng)
G=np.vstack([G]+[np.array([ (1-t)*a+t*b for t in np.linspace(.03,.97,ng)]) for a,b in ((p5,p3),(p3,p2),(p2,p5))]+[np.array([p5,p3,p2])]);G/=np.linalg.norm(G,axis=1)[:,None]
ks,B,Bg=basis(K,P,W,extra=G)
F=Bg[:,0,:];N=F.shape[1];m=np.array([mk(k) for k in ks]);n=len(ks);L=ks*(ks+1.)
c=cp.Variable(n);e=cp.Variable();lin=cp.Parameter(n);r=cp.Parameter(nonneg=True)
d=e-(F.T*(1+m))@c
cons=[d>=0,d[N-3:]==0]
arr=Bg[:,3:,:]
for mult in ((np.ones(n),) if ONLYPHI else (np.ones(n),m)):
    h=[(arr[:,i].T*mult)@c for i in range(3)]
    cons.append(h[0]+h[2]<=2*MU) if MODE=='trace' else cons.append(cp.SOC(MU-(h[0]+h[2])/2,cp.vstack([(h[0]-h[2])/2,h[1]])))
q=4*L*m**2
pr=cp.Problem(cp.Maximize(lin@c-r*4*e),cons)
rng=np.random.default_rng(3)
best=0
for trial in range(int(sys.argv[4])):
    x=rng.normal(size=n)/L*(1 if trial%2 else np.where(ks<=16,1,0)); 
    if trial==0: x=np.zeros(n);x[0]=-.02
    if trial==1: x=np.zeros(n);x[0]=.013
    rr=0.5
    for it in range(14):
        lin.value=2*q*x; r.value=rr
        try: pr.solve(solver=cp.CLARABEL,ignore_dpp=True)
        except Exception as ex: break
        if c.value is None: break
        y=c.value;Q=(q*y**2).sum();ratio=Q/(4*e.value) if e.value>1e-7 else 0
        if np.abs(y-x).max()<1e-5: break
        x=y;rr=max(ratio,.2)
    Dphi=(L*x**2).sum();Dpsi=(L*m**2*x**2).sum()
    print('trial %d ratio D_psi/e = %.3f  e=%.4f a6=%.4f c10=%.4f c12=%.4f D=%.2f osc=%.3f'%(trial,ratio,e.value,x[0],x[1],x[2],Dphi/Dpsi,np.ptp(F.T@x)),flush=True)
    ps=np.tensordot(-m*x,B,axes=1);A11=1+ps[3];A12=ps[4];A22=1+ps[5];EA=(W*(A11*ps[1]**2+2*A12*ps[1]*ps[2]+A22*ps[2]**2)).sum()
    print('      E A[p,p]/D_psi = %.3f ; (D_psi-EA/2)/e = %.3f'%(EA/Dpsi,(Dpsi-EA/2)/e.value),flush=True)
    best=max(best,ratio)
print('best',best)
