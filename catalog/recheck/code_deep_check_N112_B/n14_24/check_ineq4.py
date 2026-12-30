# Curated by Paata Ivanisvili
# Floating-point test of the relations (N1)-(N5) of METHOD4.md on bodies of revolution (evidence only).   usage: python3 check_ineq4.py n
import sys; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"search4"))
from check_direct4 import *
n=int(sys.argv[1]); m=n-1; rng=np.random.default_rng(3); print("# Curated by Paata Ivanisvili"); tot=dict(N1=[],N2=[],N3=[],N4=[],N5=[])
for nm,rad in RADS:
    B=Body(n,rad,'cov',N=160); w,T,rho=B.w,B.T,B.rho; A=(w*rho**n).sum(); Eg=(w*rho**(n+2)).sum(); s2=Eg/A; Y=B.Y; R=rho.max()
    # (N1),(N2) for z=1/h: h on a fine grid of angles, derivatives by finite differences (smoothed: only points where h is twice differentiable numerically)
    a=np.linspace(0,np.pi/2,4001); ph=np.linspace(0,np.pi,8001); rp=B.r(np.cos(ph)); h=np.array([np.max(rp*np.cos(q-ph)) for q in a[::4]]); a4=a[::4]; z=1/h; d1=np.gradient(z,a4); d2=np.gradient(d1,a4); q=slice(20,-20); t=d2+(n-2)*np.cos(a4)/np.maximum(np.sin(a4),1e-9)*d1; ze=d1**2; xr=1/B.r(np.cos(a4)); R_=rp.max()
    tot['N1'].append(((m*z*z+2*ze-t*z)[q]/(m*z*z)[q]).min()); tot['N2'].append(((z*z*(R_**2*xr**2-1)-ze)[q]/(z*z)[q]).min())
    for _ in range(40):
        L=rng.normal(size=(2,2)); p=L @ L.T; lhs=(w*rho**(n+4)*(p[0,0]*Y*Y+2*p[0,1]*Y+p[1,1])).sum(); rhs=(n+1)/(n+3)*A*s2**2*(4*p[0,0]*(w*Y*Y).sum()+(n+8)/(n+2)*p[1,1]); tot['N3'].append((rhs-lhs)/rhs)
    p0=(n-1)/(n+2); q_=1+2*Y/(n+2)
    for tj in (Eg*.9,Eg,Eg*1.2): be=p0*tj**(p0-1); tot['N4'].append((tj**p0-be*tj+be*Eg-q_).min())
    g1,g2=rho.min()**(n+2),rho.max()**(n+2); al=(g2**p0-g1**p0)/(g2-g1); tot['N4'].append((q_-(g1**p0-al*g1+al*Eg)).min())
    ex=[n-1,n+2,n//2,n+10]; cen=[1.0,1.1,1.0,1.3]; phi=[rho**e for e in ex]; Dk=phi[3]; Tk=B.Tk(5); ww=rng.normal(size=5); W=ww[0]+sum(ww[i+1]*(phi[i]-cen[i]) for i in range(4)); lhs=(w*(W*Tk-ww[0]*Dk-cen[3]*sum(ww[i+1]*(phi[i]-cen[i]) for i in range(1,4)))).sum()
    lam=lambda l: np.prod([(10-2*i)/(n+10+2*i) for i in range(l//2)]) if l<=10 else 0.0
    rhs=sum(ww[i+1]*((w*phi[i]).sum()-cen[i])*((w*Dk).sum()-cen[3]) for i in range(1,4))
    for l in range(2,11,2): P=B.P[l]; N2=(w*P*P).sum(); rhs+=lam(l)*sum(ww[i+1]*(w*phi[i]*P).sum() for i in range(4))*(w*Dk*P).sum()/N2
    tot['N5'].append(abs(lhs-rhs)/(w*np.abs(W*Tk)).sum())
for k,v in tot.items(): print("n=%d %s: %s over %d tests: %.3e"%(n,k,"largest relative error of the identity" if k=='N5' else "smallest slack (must be >= 0 up to rounding and finite differences)",len(v),max(v) if k=='N5' else min(v)))
