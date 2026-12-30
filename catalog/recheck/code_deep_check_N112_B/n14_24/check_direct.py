# Curated by Paata Ivanisvili
# Independent floating-point test of the certificates, from the definitions (evidence only).
# (1) E Psi >= 0 for bodies of revolution in the covariance / balanced position (they are not solutions; apart from the moment terms, which are removed here, the mean of Psi does not use the equation), all functions by quadrature;
# (2) Psi < 0 at random points (x,z,t,Y,v,T,y,s,zeta) that satisfy the pointwise inequalities of a solution.
import sys;
import numpy as np
from scipy.special import roots_gegenbauer
import vs3
from sl import L0,H0,a0,qofC,Ival
def psi_parts(D):
    """returns function (i,data)->Psi_i for the data dictionary of pointwise values"""
    n,k,p=D['n'],D['k'],D['p']; m=n-1; cov=D['cov']; T0=np.array(D['T0']).reshape(k,k); T1=np.array(D['T1']).reshape(k,k); SG=np.array(D['SG']).reshape(k,p); QQ=np.array(D['QQ']).reshape(p,p); lin=np.array(D['lin']).reshape(p+1,2); nT=D['nT']; dg=max(D['hg']-D['cen'][1],D['cen'][1]-D['lg']) if cov else 0
    def F(i,e,c=None,gm=None):
        full=c is None; c=D['c'][i] if full else c; x=e['x']; g=np.array([x**(-a*1.0)-ce for a,ce in zip(D['ex'],D['cen'])]); dP=np.array([-a*x**(-a-1.0) for a in D['ex']]); V=e['v']; w=c*x-(1+V[0])
        s=np.einsum('i...,ij,j...->...',g,T0,g)+np.einsum('i...,ij,j...->...',V,QQ,V)+2*np.einsum('i...,ij,j...->...',g,SG,V)+lin[0,i]*(x**(-m*1.0)-1)+np.einsum('j,j...->...',lin[1:,i],V)
        for q in range(nT): s=s-lin[p-nT+q+1,i]*g[k-nT+q]
        if cov: s=s-D['om']*x**(-(n+2.0))*V[2]**2+2*D['gY'][i]*g[1]*V[2]+D['kg']*(dg**2 if full else (gm-D['cen'][1])**2)
        if full: s=s-D['m3'][i]*x**(-n*1.0)-D['m5'][i]*x**(-(n+2.0))+D['k0'][i]
        ps=D['psi0']+sum(q*x**(-a*1.0) for a,q in zip(D['px'],D['psi'])); dps=sum(-a*q*x**(-a-1.0) for a,q in zip(D['px'],D['psi'])); s=s+ps*V[1]+dps*e['s']-D['N']*(V[0]*V[1]+e['zeta'])
        pw=lambda co: (sum(q*x**(-a*1.0) for a,q in zip(D['pb'],co)),sum(-a*q*x**(-a-1.0) for a,q in zip(D['pb'],co))); b,db=pw(D['bb']); y0,dy0=pw(D['y0'])
        return s+m*x*(b*w+y0)-(db*w+c*b+dy0)*e['y']+b*e['s']+e['y']*np.einsum('i...,ij,j...->...',dP,T1,dP)
    return F
class Body:
    """body of revolution rho(T), T=u.e; normalized to I=1; optional axial scaling to reach the covariance or balanced position"""
    def __init__(B,n,rad,pos,N=220):
        B.n=n; m=n-1; T,w=roots_gegenbauer(N,(n-2)/2.0); w=w/w.sum(); B.T,B.w=T,w
        def scaled(la):   # K' = diag(la on axis,1): rho'(u)=1/|(u_perp,u_e/la)|_K
            def r(T_): q=np.sqrt(1-T_**2+(T_/la)**2); return rad((T_/la)/q)/q
            return r
        def defect(la):
            r=scaled(la); h=r(T)**((n+2.0) if pos=='cov' else m); return (w*h*(n*T*T-1)).sum()
        lo,hi=.02,50.0; 
        for _ in range(80):
            md=(lo*hi)**.5
            if defect(md)<0: lo=md
            else: hi=md
        r=scaled((lo*hi)**.5); I=(w*r(T)**m).sum(); B.r=lambda T_: r(T_)*I**(-1.0/m)
        B.rho=B.r(T); B.f=B.rho**m; h=1e-5
        # zonal expansion of f; Gegenbauer polynomials normalized at 1
        L=60; P=[np.ones_like(T),T]; dP=[0*T,np.ones_like(T)]
        for j in range(1,L): P.append(((2*j+n-2)*T*P[j]-j*P[j-1])/(j+n-2)); dP.append(((2*j+n-2)*(P[j]+T*dP[j])-j*dP[j-1])/(j+n-2))
        B.P,B.dP=P,dP; al=[(w*B.f*P[j]).sum()/(w*P[j]**2).sum() for j in range(L+1)]; B.al=al
        # Funk transform by direct integration over the equator of a direction with v.e=T: u.e=sqrt(1-T^2) U
        U,wu=roots_gegenbauer(120,(n-3)/2.0); wu=wu/wu.sum(); B.z=np.array([(wu*B.r(np.sqrt(1-t*t)*U)**m).sum() for t in T]); mu=[(wu*np.interp(U*0,[0,1],[1,1])).sum()]
        rl=[(P0:=None)]*0
        def Pl(l,x):
            a,b=np.ones_like(x),x
            if l==0: return a
            for j in range(1,l): a,b=b,((2*j+n-2)*x*b-j*a)/(j+n-2)
            return b
        B.Pl=Pl; rl=[ Pl(l,np.array([0.0]))[0] if l%2==0 else 0.0 for l in range(L+1)]; B.rl=rl
        lam=[l*(l+n-2) for l in range(L+1)]; B.t=sum(-lam[l]*rl[l]*al[l]*P[l] for l in range(0,L+1,2)); st=np.sqrt(1-T*T); B.dz=sum(rl[l]*al[l]*dP[l] for l in range(0,L+1,2))*(-st)   # d/dtheta
        x=1/B.rho; B.x=x; dr=(B.r(np.minimum(T+h,1))-B.r(np.maximum(T-h,-1)))/(np.minimum(T+h,1)-np.maximum(T-h,-1)); B.dx=-dr/B.rho**2*(-st)
        B.Y=al[2]*P[2]; B.zser=sum(rl[l]*al[l]*P[l] for l in range(0,L+1,2)); B.L=L
    def latf(B,xi): return sum(B.Pl(l,np.array([xi]))[0]*B.al[l]*B.P[l] for l in range(0,B.L+1,2))-1
    def latz(B,xi): return sum(B.Pl(l,np.array([xi]))[0]*B.rl[l]*B.al[l]*B.P[l] for l in range(0,B.L+1,2))-1
    def Tk(B,k):
        n=B.n; D=B.rho**(n+2*k); out=0
        for l in range(0,2*k+1,2):
            # multiplier of the kernel (e.w)^(2k) by quadrature (Funk-Hecke)
            la=(B.w*B.T**(2*k)*B.P[l]).sum()/(B.w*B.T**(2*k)).sum(); out=out+la*(B.w*D*B.P[l]).sum()/(B.w*B.P[l]**2).sum()*B.P[l]
        return out
def test_mean(D,B,cs):
    n=D['n']; cov=D['cov']; V=[B.z-1,B.t]+([B.Y] if cov else [])+[B.latz(q) for q in D['xiz']]+[B.latf(q) for q in D['xif']]+[B.Tk(kq)-D['cen'][D['k']-D['nT']+q] for q,kq in enumerate(D['dk'])]
    e=dict(x=B.x,v=np.array(V),y=B.dx**2,s=B.dx*B.dz,zeta=B.dz**2); F=psi_parts(D); a,b=(B.w*F(0,e)).sum(),(B.w*F(1,e)).sum(); th=(cs-D['c'][0])/(D['c'][1]-D['c'][0]); sc=(B.w*np.abs(F(0,e))).sum(); return (1-th)*a+th*b,sc
def rand_points(D,N,rng,theta):
    """random data satisfying the pointwise inequalities"""
    n=D['n']; m=n-1; r,R=D['r'],D['R']; c=(1-theta)*D['c'][0]+theta*D['c'][1]; x=np.exp(rng.uniform(np.log(1/R),np.log(1/r),N)); J=np.minimum(R,r*r*x+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*x)**2)))); zl=c/J; zh=c*x; u=rng.uniform(0,1,N)**rng.choice([.3,1,3],N); z=zl+(zh-zl)*u; w=c*x-z; ymax=r**-2-x*x
    y=ymax*rng.uniform(0,1,N)**rng.choice([.2,1,4],N); smin=z*w/c; s=smin*(1+rng.exponential(.5,N)*rng.integers(0,2,N)); ze=s*s/np.maximum(y,1e-12)*(1+rng.exponential(.5,N)*rng.integers(0,2,N)); S=n-3+2*(R*x)**2; t=S*z-rng.exponential(1,N)*rng.choice([0,1,10],N)
    V=[z-1,t]+([rng.normal(0,1,N)*rng.choice([.1,1,5],N)] if D['cov'] else [])
    for q in D['xiz']: lo,hi=c/R-1,c*x/q-1; V.append(lo+(hi-lo)*rng.uniform(0,1,N)**rng.choice([.2,1,4],N))
    for q in D['xif']: V.append(r**m-1+rng.exponential(1,N)*rng.choice([0,.3,3],N)); 
    for q in range(D['nT']):
        L=np.array(D['dl'][q]).reshape(-1,2); ub=(L[:,0,None]*c+L[:,1,None]*z).min(axis=0); V.append(ub*(1-rng.uniform(0,1,N)*rng.choice([0,.2,1],N))-D['cen'][D['k']-D['nT']+q])
    return dict(x=x,v=np.array(V),y=y,s=s,zeta=ze),theta
if __name__=="__main__":
    print("# Curated by Paata Ivanisvili"); rng=np.random.default_rng(5); 
    step=int(sys.argv[1])
    for fn in sys.argv[2:]:
        L=vs3.read(fn)[::step]; n=L[0]['n']; worst=-1e9; cnt=0
        for D in L:
            F=psi_parts(D); m=n-1
            for th in (0.0,.4,1.0):
                e,_=rand_points(D,6000,rng,th); v=(1-th)*F(0,e)+th*F(1,e); f=e['x']**(-m*1.0); sp=D.get('near',False); v=v/(1+f)**2; 
                if sp and th==0: q=np.abs(e['x']-1)>1e-3; v=v[q]
                worst=max(worst,float(v.max())); cnt+=len(v)
        print("%s: %d certificates; largest Psi/(1+f)^2 at %d random admissible points: %.3e"%(fn,len(L),cnt,worst),flush=True)
        # bodies of revolution
        rads=[("smooth bump",lambda T: 1+.05*np.exp(-8*(1-T*T))),("double cone",lambda T: 1/(np.sqrt(1-T*T)+.45*np.abs(T))),("cylinder",lambda T: np.minimum(1/np.sqrt(np.maximum(1-T*T,1e-12)),3.0/np.maximum(np.abs(T),1e-12))),("l4 revolution",lambda T: ((1-T*T)**2+T**4)**(-.25)),("l1.5 revolution",lambda T: ((1-T*T)**.75+np.abs(T)**1.5)**(-1/1.5)),("ball with caps cut",lambda T: np.minimum(1.0,.6/np.maximum(np.abs(T),1e-12))),("1+.12 P4 type",lambda T: 1+.05*(35*T**4-30*T**2+3)/8),("1+.02 cos 6t",lambda T: 1+.02*np.cos(6*np.arccos(np.clip(T,-1,1))))]
        cov=L[0]['cov']
        for nm,rad in rads:
            B=Body(n,rad,'cov' if cov else 'bal'); A=(B.w*B.rho**n).sum(); Eg=(B.w*B.rho**(n+2)).sum(); s=np.sqrt(Eg/A); vals=[]
            c=max(1.0,(B.z/B.x).max()*(1+1e-9)); gm=Eg
            for D in L:     # moment terms removed, c = smallest value with w>=0, kg-term with the true mean: the mean must be >=0 for every body
                V=[B.z-1,B.t]+([B.Y] if cov else [])+[B.latz(q) for q in D['xiz']]+[B.latf(q) for q in D['xif']]+[B.Tk(kq)-D['cen'][D['k']-D['nT']+q] for q,kq in enumerate(D['dk'])]
                e=dict(x=B.x,v=np.array(V),y=B.dx**2,s=B.dx*B.dz,zeta=B.dz**2); F=psi_parts(D)
                if D['r']>B.rho.min() or D['R']<B.rho.max(): continue      # b,y0>=0 is guaranteed only on [1/R,1/r]
                for i in (0,1): v=F(i,e,c,gm); vals.append((B.w*v).sum()/(B.w*np.abs(v)).sum())
            print("   %-22s rho in [%.3f,%.3f] A=%.4f s=%.4f  |z-series| %.1e  tests %d  smallest E Psi/E|Psi| = %s"%(nm,B.rho.min(),B.rho.max(),A,s,np.abs(B.z-B.zser).max(),len(vals),("%.3e"%min(vals)) if vals else "-"),flush=True)
