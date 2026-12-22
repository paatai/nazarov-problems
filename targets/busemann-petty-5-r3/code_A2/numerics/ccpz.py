# Curated by Paata Ivanisvili
# flat-linear system for bodies of revolution (zonal phi, degrees 4,6,8,...): maximise (D_phi+D_psi)/(4e)
import numpy as np, cvxpy as cp, sys
from numpy.polynomial.legendre import legval,legder,leggauss
K=int(sys.argv[1]);MU=float(sys.argv[2]);AMP=float(sys.argv[3])
ks=np.arange(4,K+1,2);L=ks*(ks+1.);n=len(ks)
nrm=np.sqrt(2*ks+1.)
def ev(th):
    x=np.cos(th);f=[];f1=[];f2=[]
    for k,c0 in zip(ks,nrm):
        c=np.zeros(k+1);c[k]=c0
        p=legval(x,c);p1=legval(x,legder(c));p2=legval(x,legder(c,2))
        f.append(p);f1.append(-np.sin(th)*p1);f2.append(np.sin(th)**2*p2-x*p1)
    return np.array(f),np.array(f1),np.array(f2)
th=np.linspace(0,np.pi/2,181);F,F1,F2=ev(th)
ct=np.where(th>0,np.cos(th)/np.where(th>0,np.sin(th),1),0)
Fc=F1*ct;Fc[:,0]=F2[:,0]
m=np.array([2*legval(0.,np.eye(k+1)[k]) for k in ks])
c=cp.Variable(n);e=cp.Variable();lin=cp.Parameter(n);r=cp.Parameter(nonneg=True)
d=e-(F.T*(1+m))@c
cons=[d>=0,d[0]==0,d[-1]==0,F2.T@c<=MU,Fc.T@c<=MU,(F2.T*m)@c<=MU,(Fc.T*m)@c<=MU]
if AMP>0: cons+=[F.T@c<=cp.max(F.T@c) if False else F.T@c<=AMP,F.T@c>=-AMP]
q=L*(1+m**2);pr=cp.Problem(cp.Maximize(lin@c-r*4*e),cons)
rng=np.random.default_rng(5);res=[]
for trial in range(int(sys.argv[4])):
    x=rng.normal(size=n)/L*np.where(ks<=[8,12,20,40][trial%4],1,0)
    if trial<8: x=np.zeros(n);x[trial//2]=(.03 if trial%2 else -.03)
    rr=.5;ratio=0
    for it in range(25):
        lin.value=2*q*x;r.value=rr
        try: pr.solve(solver=cp.CLARABEL,ignore_dpp=True)
        except Exception: break
        if c.value is None: break
        y=c.value;ratio=(q*y**2).sum()/(4*e.value) if e.value>1e-7 else 0
        if np.abs(y-x).max()<1e-5: break
        x=y;rr=max(ratio,.2)
    s1=(m*L*x**2).sum()
    res.append((ratio,e.value,x[:4].round(4),(L*x**2).sum()/(m**2*L*x**2).sum(),np.ptp(F.T@x),-s1/(m**2*L*x**2).sum()))
res.sort(key=lambda t:-t[0])
for t in res[:6]: print('ratio %.3f e=%.4f c4..c10=%s D=%.2f osc=%.3f r1=%.2f'%t)
