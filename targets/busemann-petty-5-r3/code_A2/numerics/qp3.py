# Curated by Paata Ivanisvili
# as qp2, with the sharper family 4e + sum_{k>=10}[lam(1-3m^2)-(1+m^2)]x_k <= [(1+m6^2)+lam(3m6^2-1)]x_6
import numpy as np, cvxpy as cp, sys
from icobasis import *
K=int(sys.argv[1]); ng=int(sys.argv[2]); zeros=int(sys.argv[3]) if len(sys.argv)>3 else 1
P,W=tri_grid(max(44,K//2+14))
G,_=tri_grid(ng)
G=np.vstack([G]+[np.array([ (1-t)*a+t*b for t in np.linspace(.03,.97,ng)]) for a,b in ((p5,p3),(p3,p2),(p2,p5))]);G/=np.linalg.norm(G,axis=1)[:,None]
V=np.array([p5,p3,p2])
ks,B,Bg=basis(K,P,W,extra=np.vstack([G,V]))
F=Bg[:,0,:-3];FV=Bg[:,0,-3:]
m=np.array([mk(k) for k in ks]);L=ks*(ks+1.)
hi=ks>=10
print('K',K,'dim',len(ks),'grid',len(G),'zeros used',zeros)
def solve(a6,psi=True,phi=True,lams=(4.54,5,6,8,12,30)):
    n=hi.sum();c=cp.Variable(n);e=cp.Variable();mu=cp.Variable()
    mh=m[hi];Lh=L[hi];m6=m[0];x6=42*a6**2
    d=e-(1+m6)*a6*F[0]-(F[hi].T*(1+mh))@c
    dv=e-(1+m6)*a6*FV[0]-(FV[hi].T*(1+mh))@c
    cons=[d>=0]
    if zeros: cons.append(dv==0)
    cons+=[4*e>=cp.sum_squares(cp.multiply(np.sqrt(Lh*(1+mh**2)),c))+(1+m6**2)*x6]
    for lam in lams:
        cons.append(4*e+cp.sum_squares(cp.multiply(np.sqrt(np.maximum(0,Lh*(lam*(1-3*mh**2)-(1+mh**2)))),c))<=((1+m6**2)+lam*(3*m6**2-1))*x6)
    sets=[]
    if phi: sets.append(np.ones(len(ks)))
    if psi: sets.append(m)
    arr=Bg[:,3:,:]
    for mult in sets:
        h=[mult[0]*a6*arr[0,i]+(arr[hi][:,i].T*mult[hi])@c for i in range(3)]
        cons.append(cp.SOC(mu-(h[0]+h[2])/2,cp.vstack([(h[0]-h[2])/2,h[1]])))
    pr=cp.Problem(cp.Minimize(mu),cons)
    try: pr.solve(solver=cp.CLARABEL)
    except Exception as ex: return None
    if c.value is None: return (pr.status,)
    cc=c.value;x=Lh*cc**2
    Dps=m6**2*x6+(mh**2*x).sum();Dph=x6+x.sum();r1=-(m6*x6+(mh*x).sum())
    grad=np.sqrt(((np.tensordot(np.concatenate([[a6],cc]),Bg[:,1:3,:],axes=1))**2).sum(0)).max()
    amp=np.tensordot(np.concatenate([[a6],cc]),Bg[:,0,:],axes=1)
    return mu.value,e.value,Dph/Dps,r1/Dps,4*e.value/(Dps+Dph),grad,amp.min(),amp.max(),dict((int(k),round(float(v/a6),3)) for k,v in list(zip(ks[hi],cc))[:6])
fm=lambda r: ('mu=%.3f e=%.5f D=%.3f r1=%.3f 4e/(Dps+Dph)=%.3f tmax=%.3f amp %.3f %.3f '%r[:8]+str(r[8])) if r and len(r)>1 else str(r)
if __name__=='__main__':
    for a6 in [float(s) for s in sys.argv[4].split(',')]:
        print('a6=%.3f'%a6,fm(solve(a6)),flush=True)
