# Curated by Paata Ivanisvili
"""Linear programme for solutions of Problem 8 in R^n (floating point).  Notation and rows: constructor_A2.md, Sections 2-5.
Unknown: the law of (h,x,A) at a random normal u; h = h_K(u), x = |grad h_K(u)| (Euclidean norm of the boundary point), A = s^{1/(n+1)}, s = density of S_K, |K| = |B|.
CellH(G,S,fk,l,T,m,e,x0): cell for lh = E min(rho,x0)^{n+2}, T = E (rho^{n+2}-x0^{n+2})_+, m = E rho^{n-1}, e = E A.
solve() > 0: multipliers were found with  min Psi > bound + mar  on the grid (rows scaled to size about 1, multipliers with sum <= 1); -1: a law exists on the grid; -2: numerical failure (never counted as closed).
NOTHING here is a proof: the inequalities are tested on a grid only."""
import sys, time
import numpy as np
from math import gamma, pi, sqrt, log, factorial as fac
from scipy.optimize import linprog, brentq
from scipy.integrate import cumulative_trapezoid
from scipy.special import jv
kap = lambda k: pi**(k/2)/gamma(k/2+1)
gl, gw = np.polynomial.legendre.leggauss(80)
gl, gw = (gl+1)/2, gw/2


class Dim:
    def __init__(s,n):
        s.n=n; m=n-1
        es=lambda p: gamma((p+1)/2)*gamma(n/2)/(gamma(.5)*gamma((n+p)/2))
        s.CP={p:(n+p)/n/es(p)*fac(p)*fac(n)/fac(n+p)*((n+1)/2)**(p/2) for p in (1,3,4,6,8,12,20)}
        t=np.linspace(0,1,2001); K=(1-np.outer(t,gl))**m; I0=K@gw; I2=K@(gw*gl**2); s.Is=I0[::-1]; s.Vs=(I2/I0)[::-1]       # V_sharp(I): linear profiles
        b=np.linspace(0,1,2001); X=b[:,None]+(1-b[:,None])*gl; k2=(1-gl)**m
        J0=b+(1-b)*(gw@k2); J2=b**3/3+(1-b)*((X**2*k2)@gw); s.If=J0; s.Vf=J2/J0
    def region(s,I):
        """V_flat(I), V_sharp(I)"""
        return np.interp(I,s.If,s.Vf),np.interp(I,s.Is,s.Vs)

class Geo:
    def __init__(s,n):
        D=Dim(n); s.D=D; s.n=n; t=np.linspace(0,1,2001); gl,gw=np.polynomial.legendre.leggauss(80); gl=(gl+1)/2; gw=gw/2; m=n-1
        K=(1-np.outer(t,gl))**m; I0=K@gw; I2=K@(gw*gl**2); s.plo=np.sqrt(I2/I0)/(2*I0); s.tlo=np.sqrt(I0/I2)
        X=t[:,None]+(1-t[:,None])*gl; k2=(1-gl)**m; J0=t+(1-t)*(gw@k2); J2=t**3/3+(1-t)*((X**2*k2)@gw); s.phi=(np.sqrt(J2/J0)/(2*J0))[::-1]; s.thi=np.sqrt(J0/J2)[::-1]
        s.pm=(1/sqrt(12),n/sqrt(2*(n+1)*(n+2))); s.cb=kap(n-1)/kap(n)
    def lo(s,f): return np.where(f<=s.pm[0],sqrt(3),np.interp(f,s.plo,s.tlo))
    def hi(s,f): return np.where(f>=s.pm[1],s.thi[-1],np.interp(f,s.phi,s.thi))

def jzero(nu): 
    x=np.linspace(max(nu,.5),nu+6,4000); v=jv(nu,x); i=np.argmax(v[:-1]*v[1:]<0); return brentq(lambda t: jv(nu,t),x[i],x[i+1])
class FK:
    def __init__(s,n):
        s.n=n; s.j=jzero((n-3)/2); th=np.linspace(0,np.pi,200001); w=np.sin(th)**(n-2); c=np.concatenate([[0],np.cumsum((w[1:]+w[:-1])/2)]); s.c=c/c[-1]; s.th=th
    def lam(s,mu):
        if mu>=.5: return 0.
        b=np.interp(mu,s.c,s.th); return max((s.j/b)**2-(s.n-1)*(s.n-2)/6,0.)

class Sph:
    def __init__(s,n):
        th=np.linspace(0,np.pi,20001); w=np.sin(th)**(n-2); c=cumulative_trapezoid(w,th,initial=0); s.th=th; s.cdf=c/c[-1]; s.tot=c[-1]; s.n=n
        t=np.linspace(-1,1,200001)[1:-1]; 
        s.cn=np.trapezoid((1-t*t)**((n-3)/2),t)/np.trapezoid((1-t*t)**((n-4)/2),t)
        s.sn=cumulative_trapezoid(np.sin(th)**(n-3),th,initial=0)
    def kap(s,By,ymax):
        """sup over 0<=g<=ymax, E g <= By of E g k, k = c_n/sin: concentrate on two caps of total measure By/ymax"""
        mu=min(By/ymax,1.)/2; b=np.interp(mu,s.cdf,s.th); b=min(b,np.pi/2)
        return s.cn*2*ymax*np.interp(b,s.th,s.sn)/s.tot

class CellH:
    def __init__(q,G,S,fk,l,T,m,e,x0=1.3,NG=26,NA=24,eps=(.1,.35),hh=(.8,.9,1.,1.1,1.25,1.5),xh=(.8,.95,1.1,1.4,1.8),x1s=(1.42,1.6,1.8),x2s=(1.36,1.5,1.65,1.8,1.95,2.1),ths=(.25,.45,.65),rs=('I','III','II')):
        n=q.n=G.n; q.G,q.S,q.fk,q.l,q.T,q.mm,q.ee,q.x0,q.eps,q.hh,q.xh,q.x1s,q.x2s,q.ths,q.rs=G,S,fk,l,T,m,e,x0,eps,hh,xh,x1s,x2s,ths,rs
        q1,q2=sqrt(l[0]/(n+2)),sqrt((l[1]+n*T[1])/(n+2)); r,R=sqrt(3)*q1,sqrt((n+1)*(n+2)/2)*q2; q.r,q.R=r,R
        c1,c2=G.cb*(m[0]/e[1])*q1,G.cb*(m[1]/e[0])*q2; A1,A2=G.pm[0]/c2,G.pm[1]/c1; q.q=(q1,q2); q.c=(c1,c2)
        g=np.exp(np.unique(np.r_[np.linspace(np.log(r),np.log(R),NG),np.linspace(-.06,.06,7)])); g=g[(g>=r)&(g<=R)]; g=np.unique(np.r_[g,x0*(1-1e-9),x0]) if x0<R else g; A=np.unique(np.r_[np.linspace(A1,A2,NA),np.linspace(.94,1.06,7)]); A=A[(A>=A1)&(A<=A2)]
        H,X,AA=[t.ravel() for t in np.meshgrid(g,g,A,indexing='ij')]; ok=(X>=H-1e-12)&(H>=q1*G.lo(c1*AA)*(1-1e-9))&(H<=q2*G.hi(c2*AA)*(1+1e-9)); q.h,q.x,q.A=H[ok],X[ok],AA[ok]; q.K=int(ok.sum())
        q.ks=[n-1,n,n+2]; q.nu2,q.nu4=1/(n-1),3/((n-1)*(n+1)); q.cuts=[]; R_,b,g_=q.rowf(q.h,q.x,q.A); q.M=np.array(R_); q.b=np.array(b,float); q.g=np.array(g_,float); q.sc=np.maximum(np.abs(q.M).max(1),np.abs(q.b))+1e-12; q.sc=np.minimum(q.sc,50.)*1.; q.sc=np.where(q.sc<1,1.,q.sc); q.M/=q.sc[:,None]; q.b/=q.sc; q.g/=q.sc[:,None]
    def rowf(q,h,x,A):
        n=q.n; s=A**(n+1); p=(n+1)/(n-1); J=s*h*x**(-float(n)); l,T,m,e=q.l,q.T,q.mm,q.ee; out=[];b=[];g=[]; z=[0,0,0]; x0=q.x0
        def le(f,c,gg=z): out.append(f); b.append(c); g.append(gg)
        fh=[np.minimum(x,x0)**float(k) for k in q.ks]; ff=[np.maximum(x**float(k)-x0**float(k),0) for k in q.ks]; y=x*x/h/h-1
        for f,c1,c2 in ((J,1,1),(s*h,1,1),(A,e[0],e[1]),(s*h/x,m[0],m[1]),(J*fh[2],l[0],l[1]),(J*ff[2],T[0],T[1])): le(f,c2); le(-f,-c1)
        le(h**(-float(n)),1); le(-s,-1); le(-h,-1); le(-(h*h-(x*x-h*h)/(n-1)),-1)
        for P,c in q.G.D.CP.items():
            f=s*h*x**P/q.R**P
            if P==1: le(-f,-c*l[0]**.5/q.R)
            else: le(f,c*(l[1]+n*T[1])**((P-2)/2)*(l[1]+T[1])/q.R**P)
        for t in q.hh:
            for sg in (1,-1): F=np.maximum(sg*(t-h),0); dF=-sg*(sg*(t-h)>0); le(-((n-1)*F*(h-A**p)-dF*(x*x-h*h)),0)
        for t in q.xh:
            for sg in (1,-1):
                F=np.maximum(sg*(t-x),0); dF=-sg*(sg*(t-x)>0)
                if 'II' in q.rs: le(-(s*((n-1)*F+dF*x*(1-h*h/x/x))-(n-1)*s*A**(-p)*h*F),0)
                if 'III' in q.rs: le(-(J*((n-1)*F*(1/x-(A*h/x)**(-p))+dF*y)),0)
        W0=x0**(n+2)
        for x1 in q.x1s:
            if x1<=x0: continue
            L=q.fk.lam(min(T[1]/(x1**(n+2)-W0),1.))
            for k in (1.,3.): F=np.maximum(x**k-x1**k,0); dF=k*x**k*(x>x1); le(-J*(dF*dF*y-L*F*F),0)
        for x1 in q.x2s:
            if x1>=q.R or x1<=x0: continue
            mu=min(T[1]/(x1**(n+2)-W0),1.); I=J*(x>=x1)
            for th in q.ths:
                c=2*np.interp(th,q.fk.th,q.fk.c)/mu
                if c<1.5: continue
                le((c*I-(h>=x1*np.cos(th)))/max(c,1.),0); d=np.arccos(min(q.r/x1,1))-th
                if d>0: le((c*I-J*(x>=q.r/np.cos(d)))/max(c,1.),0)
        # domination: rho(v) <= h(v) at the same point;  gradient bound for E(h - rho);  Levy's inequality for the neighbourhoods of {rho >= x1}
        for t in (.75,.82,.88,.93,.97,1.,1.03,1.07,1.12,1.18,1.25,1.33,1.42,1.55,1.7,1.9): le(J*(x>=t)-(h>=t),0)
        for k in (.5,1.,2.): le(h-J*x-.5*k*J*y-.5/k*(x*x-h*h),0)
        for x1 in (1.34,1.38,1.42,1.47,1.53,1.6,1.7,1.85,2.):
            if x1>=q.R or x1<=x0: continue
            mu=T[1]/(x1**(n+2)-W0)
            if mu>.45: continue
            I=J*(x>=x1); be=np.interp(mu,q.fk.c,q.fk.th)
            for th in (.08,.16,.26,.38,.52,.7):
                c=np.interp(min(be+th,np.pi),q.fk.th,q.fk.c)/mu
                if c<1.05: continue
                le((c*I-(h>=x1*np.cos(th)))/max(c,1.),0); d=np.arccos(min(q.r/x1,1))-th
                if d>0: le((c*I-J*(x>=q.r/np.cos(d)))/max(c,1.),0)
        q.rp,q.rv=(n-1)/(n+2)*x0**-3.,n/(n+2)*x0**-2.; Bp=q.rp*T[1]; kf=q.S.kap(max(Bp,1e-12),q.R**(n-1.)-x0**(n-1.)) if q.R>x0 else 0.; ga=(e[1]/m[0])**2; m0=(m[0]+m[1])/2-Bp/2
        for ep in q.eps: le(A*A-(e[0]+e[1])*A-ga*(1+ep)*q.nu4**2*J*(fh[0]**2-2*m0*fh[0])-ga*(1+1/ep)*kf*J*ff[0],-e[0]*e[1]+ga*(1+ep)*q.nu4**2*m0*m0,[-ga*(1+ep)*(q.nu2**2-q.nu4**2),0,0])
        from math import comb
        dl=lambda k: comb(n+k-1,k)-comb(n+k-3,k-2); nu=1.; SL=0.
        nus={}
        for k in range(2,14,2): nu*=(k-1)/(n-3+k); nus[k]=nu
        for ep in q.eps:
            SL=0.
            for k in (2,4,6,8,10):
                if k>=4: le(A*A-(e[0]+e[1])*A-ga*(1+ep)*q.nu4**2*J*(fh[0]**2-2*m0*fh[0])-ga*(1+1/ep)*J*(SL*Bp*ff[0]+nus[k]**2*ff[0]**2),-e[0]*e[1]+ga*(1+ep)*q.nu4**2*m0*m0,[-ga*(1+ep)*(q.nu2**2-q.nu4**2),0,0])
                SL+=nus[k]**2*dl(k)
        return out,b,g
    def cutrow(q,cut,h,x,A):
        n=q.n; kind,u,F0=cut; J=A**(n+1)*h*x**(-float(n)); gg=np.array([u[0]**2,2*u[0]*u[1],u[1]**2])
        if kind=='P': return 0*x,0.,-gg
        xh=np.minimum(x,q.x0); F=sum(a*xh**float(k) for a,k in zip(u,q.ks))
        if kind=='E': dF=sum(a*k*xh**float(k) for a,k in zip(u,q.ks))*(x<q.x0); return -J*(dF*dF*(x*x/h/h-1)-4*(n+2)*(F*F-(F0[0]+F0[1])*F)),-4*(n+2)*F0[0]*F0[1],-(2*n+8)*gg
        return -J*(F*F-2*F0*F),F0*F0,gg
    def add(q,cut):
        v,b,g=q.cutrow(cut,q.h,q.x,q.A); c=min(max(np.abs(v).max(),abs(b),np.abs(g).max(),1e-9),1e9)/3; v,b,g=v/c,b/c,g/c; q.sc=np.r_[q.sc,c]; q.M=np.vstack([q.M,v]); q.b=np.r_[q.b,b]; q.g=np.vstack([q.g,g]); q.cuts.append(cut)
    def Fr(q,u):
        c=[u[0]*(m-a)+u[1]*(1-bb)+u[2]*l for m in q.mm for a in (0,q.rp*q.T[1]) for bb in (0,q.rv*q.T[1]) for l in q.l]; return min(c),max(c)
    def solve(q,iters=60,cuts=None,cols=None,tl=6.,mar=2e-4):
        K,n=q.K,q.n; rng=np.random.default_rng(0); S=set(rng.choice(K,min(350,K),replace=False)); S.add(int(np.argmin((q.h-1)**2+(q.x-1)**2+(q.A-1)**2)))
        for c in cuts or []: q.add(c)
        t00=time.time()
        for it in range(iters):
            if time.time()-t00>tl: return -2.
            C=np.array(sorted(S)); nr=len(q.b); L=len(C); Aub=np.hstack([q.M[:,C],q.g,-np.ones((nr,1))])
            r=linprog(np.r_[np.zeros(L+3),1.],A_ub=Aub,b_ub=q.b,A_eq=np.r_[np.ones(L),np.zeros(4)][None],b_eq=[1],bounds=[(0,None)]*L+[(0,None),(None,None),(0,None),(0,None)],method='highs',options=dict(time_limit=4.))
            if r.status: return -2.
            tau=r.x[-1]; y=-r.ineqlin.marginals; w=r.x[:L]; red=y@q.M; val=red.min(); rhs=y@q.b; q.y,q.val,q.rhs,q.tau=y,val,rhs,tau; q.P=(C,w); q.gsol=r.x[L:L+3]
            if val-rhs>mar and it>0: q.it=it; return val-rhs
            j=np.argsort(red)[:60]; new=[int(t) for t in j if red[t]<(red[C].min()-1e-9)]; S.update(new); nc=0; g=q.gsol; G2=np.array([[g[0],g[1],0],[g[1],g[2],0],[0,0,0]])
            h,x,A=q.h[C],q.x[C],q.A[C]; J=A**(n+1)*h*x**(-float(n))*w; xh=np.minimum(x,q.x0); f=[xh**float(k) for k in q.ks]; y_=(x*x/h/h-1)*(x<q.x0); mu=np.array([(J*t).sum() for t in f]); CC=np.array([[(J*a*b).sum() for a in f] for b in f])-np.outer(mu,mu); Gm=np.array([[(J*a*b*ka*kb*y_).sum() for a,ka in zip(f,q.ks)] for b,kb in zip(f,q.ks)])
            for M,kind in ((CC-G2,'S'),(Gm-2*n*G2-4*(n+2)*(CC-G2),'E'),(G2[:2,:2],'P')):
                k=len(M); d=1/np.sqrt(np.maximum(np.diag(Gm if kind=='E' else CC)[:k],1e-9)); ev,U=np.linalg.eigh(M*np.outer(d,d))
                for t in range(k):
                    if ev[t]<-1e-5: u=np.r_[U[:,t]*d,np.zeros(3-k)]; u=u/np.abs(u).max(); q.add((kind,u,q.Fr(u) if kind=='E' else float(u@mu))); nc+=1
            if not new and not nc: return val-rhs if val-rhs>mar else -1.
        return val-rhs if val-rhs>mar else -1.
