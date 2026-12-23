from lp import *
from scipy.integrate import cumulative_trapezoid
mus=np.linspace(.25,5.,150); J1=np.pi*(iv(1,mus)+modstruve(-1,mus)); ag=np.linspace(0,2.2,221)
Dm=mus[:,None]*J1[:,None]+2*np.c_[np.zeros(len(mus)),cumulative_trapezoid(np.sinh(mus[:,None]*ag/np.sqrt(1+ag**2)),ag,axis=1)]
rg=np.linspace(.55,1.2114,67)
UP=np.array([np.min(mus[:,None]*np.pi-2*r*np.log(Dm),0) for r in rg])     # UP[rho,a]
from scipy.interpolate import RegularGridInterpolator
UPf=RegularGridInterpolator((rg,ag),UP)
def box(slope=True,extra=lambda r:0.,shift=0.):
    def f(rho,a,x):
        aa=np.abs(a) if slope else 0*a
        u=UPf(np.c_[np.full(N,min(rho,1.2114)),aa]); l=lower_rh(rho)-extra(rho); return np.full(N,l),u+shift
    return f
H0=.57
def points(nr=10,xs=(0,.05,.15,.3,.5,.8,1.2,1.7),H0=H0,extra=(.98,1.,1.02)):
    pts=[]
    for rho in list(np.linspace(H0+.003,M0,nr))+list(extra):
        xm=np.sqrt(max((rho/H0)**2-1,0))
        for x in xs:
            if x<=xm: pts.append((rho,x))
        if xm>0: pts.append((rho,xm))
    return pts
TD=[(i,m,j) for i in (0,1,2) for m in (0,1,3) for j in (0,1)]
F=[0,1,2,3]
Phi=[(i,j,m) for i in range(5) for (j,m) in ((0,0),(1,2),(2,4),(0,1))]
Th=[(i,j,m) for i in range(5) for (j,m) in ((0,0),(0,1),(1,2),(2,4))]
if __name__=='__main__':
    print('UP at a=0,1,2 for rho=.6,1,1.2:',[[float(UPf([[r,a]])[0]) for a in (0,.5,1,2)] for r in (.6,1,1.2)])
    B=Basis(TD,F,Phi,Th,np.linspace(0,np.pi/2,7)); pts=points(); print(len(pts),'points',B.n,'unknowns',flush=True)
    for name,bx in (('no slope',box(False)),('slope',box(True)),('slope, lower -0.2 for rho>1',box(True,lambda r:.2*(r>1))),('slope, -.4(r>1)',box(True,lambda r:.4*(r>1))),('slope,-4(r-1)',box(True,lambda r:4*max(r-1,0))),('slope, better for rho<1 (+.3)',box(True,lambda r:-.3*min(1,max(0,(1-r)/.2)))) ):
        t0=time.time(); r=solve(B,pts,bx,rounds=10,verbose=False); print(name,'t=',None if r is None else round(r[0],4),'time',round(time.time()-t0,1),flush=True)
