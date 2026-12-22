from lp4 import *
from low3 import m_of,bound3
import sys,os
H0=.577
rT=np.r_[np.linspace(.577,1.0,9),np.linspace(1.02,1.2,10),1.2113]
if not os.path.exists('lowtab.npy'):
    v=[]
    for r in rT:
        b=bound3(min(r,1.2112),nh=60,sig=False,H=.4); v.append(b[0])
    np.save('lowtab.npy',np.array(v))
LT=np.load('lowtab.npy'); low6=lambda r: np.interp(r,rT,LT)
def box6(slope=True,shift=0.):
    def f(rho,a,x):
        u=UPf(np.c_[np.full(N,min(rho,1.2114)),np.abs(a) if slope else 0*a]); return np.full(N,low6(rho)-shift),u
    return f
def Dd(r):
    m=max(m_of(min(r,M0-1e-9)),1e-9); return 1/np.sqrt(1/r**2+1/m**2)
def xmax(r): return np.sqrt(max((r/max(H0,Dd(r)))**2-1,0))
def points6(nr=14,xs=(0,.05,.15,.3,.45,.65,.9,1.2,1.5),extra=(.96,.98,1.,1.02,1.04)):
    pts=[]
    for rho in sorted(list(np.linspace(H0+.002,M0-1e-6,nr))+list(extra)):
        xm=xmax(rho)
        for x in xs:
            if x<=xm-.03 or x==0: pts.append((rho,x))
        if xm>0: pts.append((rho,xm))
    return pts
if __name__=='__main__':
    print('lower table',[(round(r,3),round(v,4),round(v-lower_rh(r),3)) for r,v in zip(rT,LT)]); print('xmax',[(round(r,3),round(xmax(r),3)) for r in rT])
    TDm=[(i,m,j) for i in (0,1,2,3) for m in (0,1,3) for j in (0,1,2)]; Fm=[-1,0,1,2,3,4]
    B=Basis(TDm,Fm,Phi,Th,np.linspace(0,np.pi/2,9)); pts=points6(); print(len(pts),'points',B.n,'unknowns',flush=True)
    for name,bx in (('lagr+cap slope',box6(True)),('lagr+cap noslope',box6(False))):
        t0=time.time(); r=solve2(B,pts,bx,verbose=False,l2=False); print(name,'t=',None if r is None else round(r[0],4),round(time.time()-t0,1),flush=True)
        for q in active(B,pts,bx,r,12): print('    rho %.3f x %.2f %s val %.5f nonlocal %.4f'%(q[1],q[2],q[3],q[4],q[5]))
