# Curated by Paata Ivanisvili
"""Extended linear programme for solutions of Problem 8 (NOTE_last.md): law of (h,x,A,rho) at the same direction v, Gram matrices G2, G4, G>=6 of
(rho^(n-1), rho^-3, rho^(n+2), h) (powers of min(rho,x0)), signed multipliers of the Radon transform.  Point parameters m = E rho^(n-1), lamh, T, e = E A, eta = E h, mF = E rho^-3.
Floating point, inequalities tested on a grid only: NOT a proof.  solve() > 0: multipliers found; -1: a law exists on the grid (up to the margin); -2: undecided (time or solver)."""
import sys,time,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code_A2'))
from p8_transport import *
from itertools import combinations_with_replacement as cwr
class ExtN:
    def __init__(q,G,m,lamh,T,e,eta,x0=1.7,NG=22,NA=18,use=('sign','l4','fk'),R=None,fk=None,eps=.12,mF=1.):
        pos='P'; q.mF=mF; q.fk=fk; q.mus=[]; q.x0,q.T,q.eps,q.lamh=x0,T,eps,lamh; lam=lamh+T; n=G.n; q.rp,q.rv=(n-1)/(n+2)*x0**-3.,n/(n+2)*x0**-2.
        n=q.n=G.n; q.G=G; q.m,q.lam,q.e,q.eta,q.pos,q.use=m,lam,e,eta,pos,use
        if pos=='P': L=(m-q.rp*T)**((n+2)/(n-1)); q1,q2=sqrt(L/(n+2)),sqrt((L+n*max(lam-L,0))/(n+2))
        else: q1=q2=sqrt(lam/(n+2))
        r,RR=sqrt(3)*q1,sqrt((n+1)*(n+2)/2)*q2; RR=min(RR,R or 9); q.r,q.R=r,RR
        c1,c2=G.cb*m/e*q1,G.cb*m/e*q2; A1,A2=G.pm[0]/c2,G.pm[1]/c1
        g=np.exp(np.unique(np.r_[np.linspace(log(r),log(RR),NG),np.linspace(-.09,.09,7)])); g=g[(g>=r-1e-12)&(g<=RR+1e-12)]; g=q.gr=np.unique(np.r_[g,x0*(1-1e-9),x0]) if x0<RR else g
        A=np.unique(np.r_[np.linspace(A1,A2,NA),np.linspace(.94,1.06,5)]); A=q.Ag=A[(A>=A1)&(A<=A2)]; ng,na=len(g),len(A); q.ng,q.na=ng,na
        I,X,K=[t.ravel() for t in np.meshgrid(range(ng),range(ng),range(na),indexing='ij')]; ok=(X>=I)&(g[I]>=q1*G.lo(c1*A[K])*(1-1e-9))&(g[I]<=q2*G.hi(c2*A[K])*(1+1e-9)); I,X,K=I[ok],X[ok],K[ok]
        q.h,q.x,q.A=g[I],g[X],A[K]; q.pair=I*na+K; q.K1=len(I)
        # P2: rho index <= h index
        q.rho=g; q.hh=np.repeat(g,na); q.AA=np.tile(A,ng)                                  # pair -> h, A
        nu=[0,0]; v=1.; q.nu={}
        for k in range(2,16,2): v*=(k-1)/(n-3+k); q.nu[k]=v
        q.ks=[n-1,-3.,n+2]; q.mu=np.array([m,mF,lam,eta]); q.k=4; q.ix2=list(cwr(range(4),2)); q.nG=len(q.ix2); q.nv=2*q.nG+4   # G2, G4, gamma_i, D_t
        q.rows()
    # each row: phi over P1, chi over (pair,rho), coefficient vector over extra variables, rhs ; meaning  E phi + E chi + c.z <= b
    def le(q,phi,chi,c,b):
        s=max(np.abs(phi[q.x<1.3]).max() if phi is not None else 0,np.abs(chi[:,q.rho<1.3]).max() if chi is not None else 0,abs(b),1e-3*(np.abs(phi).max() if phi is not None else 0),1e-3*(np.abs(chi).max() if chi is not None else 0),np.abs(c).max() if c is not None else 0,1e-9)
        q.Phi.append(np.zeros(q.K1) if phi is None else phi/s); q.Chi.append(np.zeros((q.ng*q.na,q.ng)) if chi is None else chi/s); q.c.append(np.zeros(q.nv) if c is None else np.asarray(c)/s); q.b.append(b/s)
    def rows(q):
        n=q.n; h,x,A=q.h,q.x,q.A; q.Phi,q.Chi,q.c,q.b=[],[],[],[]; s=A**(n+1); p=(n+1)/(n-1); J=q.J=s*h*x**(-float(n)); y=x*x/h/h-1; le=q.le; rho=q.rho[None,:]; hh,AA=q.hh[:,None],q.AA[:,None]; one=np.ones((q.ng*q.na,q.ng))
        for f,c in ((J,1),(s*h,1),(A,q.e),(s*h/x,q.m),(J*np.minimum(x,q.x0)**(n+2.),q.lamh),(J*np.maximum(x**(n+2.)-q.x0**(n+2),0)*.1,q.T*.1),(h,q.eta),(J*np.minimum(x,q.x0)**-3.,q.mF)): le(f,None,None,c); le(-f,None,None,-c)
        le(h**(-float(n)),None,None,1); le(-s,None,None,-1); le(-(h*h-(x*x-h*h)/(n-1)),None,None,-1)
        if q.pos=='P': L=(q.m-q.rp*q.T)**((n+2)/(n-1)); qq=L+n*max(q.lam-L,0)
        else: L=qq=q.lam
        for P,c in q.G.D.CP.items():
            f=s*h*x**P/q.R**P
            if P==1: le(-f,None,None,-c*L**.5/q.R)
            else: le(f,None,None,c*qq**((P-2)/2)*q.lam/q.R**P)
        for t in (.8,.88,.94,1.,1.06,1.15,1.3,1.6):
            for sg in (1,-1): F=np.maximum(sg*(t-h),0); dF=-sg*(sg*(t-h)>0); le(-((n-1)*F*(h-A**p)-dF*(x*x-h*h)),None,None,0)
        for t in (.8,.88,.95,1.02,1.1,1.25,1.5,1.9):
            for sg in (1,-1):
                F=np.maximum(sg*(t-x),0); dF=-sg*(sg*(t-x)>0)
                le(-(s*((n-1)*F+dF*x*(1-h*h/x/x))-(n-1)*s*A**(-p)*h*F),None,None,0); le(-(J*((n-1)*F*(1/x-(A*h/x)**(-p))+dF*y)),None,None,0)
        # marginals: E F(rho(v)) = E J F(x)
        lg=np.log(q.rho); nodes=np.unique(np.r_[np.linspace(lg[0],lg[-1],9)[1:-1],-.06,-.02,.02,.06])
        for t in nodes:
            f1,f2=np.maximum(np.log(x)-t,0),np.maximum(lg-t,0)[None,:]*one; le(-J*f1,f2,None,0); le(J*f1,-f2,None,0)
        for a in (1.,n-1.,n,n+2.): c=q.rho[-1]**a; le(-J*x**a/c,rho**a*one/c,None,0); le(J*x**a/c,-rho**a*one/c,None,0)
        # gamma_i >= a_i E rho^{a_i}(h-rho)
        for i,a in enumerate(q.ks): sg=1. if a>0 else -1.; z=np.zeros(q.nv); z[2*q.nG+i]=-sg; le(None,sg*a*rho**a*(hh-rho)*(rho<q.x0),z,0)
        # AM-GM tested with increasing functions of rho
        for t in (.85,.95,1.05,1.2,1.5): F=np.maximum(rho-t,0); le(None,-((n-1)*F*(hh-AA**p)-rho*(rho>t)*(hh-rho)),None,0)
        le(None,-((n-1)*(hh-AA**p)*rho**1.-rho*(hh-rho)),None,0)
        g=(q.e/q.m); nu2,nu4,nu6,nu8=(q.nu[k] for k in (2,4,6,8)); pp=q.ix2.index((0,0))
        # sign relation / plain relation for Var A
        z=np.zeros(q.nv); f=lambda rr: np.minimum(rr,q.x0)**(n-1.); iD=q.nv-1; ep=q.eps; ka=.1*nu6
        a1,a2=(nu6-nu8,nu6*nu8) if 'l4' in q.use else (-(nu4-nu6),nu4*nu6); aa=abs(a1); mh=q.m-.5*q.rp*q.T
        z[pp]=-(nu2**2+a1*(-nu2)-a2); z[q.nG+pp]=-(nu4**2+a1*nu4-a2); z[iD]=-(1/ep-1+aa/(2*ka))/g**2
        le((1-ep)*(A-q.e)**2/g**2,a1*(AA-q.e)*(f(rho)-mh)/g-(a2+aa*ka/2)*(f(rho)-mh)**2,z,0)
        from math import comb
        dl=lambda k: comb(n+k-1,k)-comb(n+k-3,k-2); pf=np.maximum(x**(n-1.)-q.x0**(n-1.),0); SL=0.; nus={}; v=1.
        for k in range(2,24,2): v*=(k-1)/(n-3+k); nus[k]=v
        for k in range(2,22,2):
            z=np.zeros(q.nv); z[iD]=1/g**2; le(-J*(SL*q.rp*q.T*pf+nus[k]**2*pf*pf),None,z,0); SL+=nus[k]**2*dl(k)
        if 'l4' not in q.use:                                             # forbid the separate degree 4
            for j in range(q.nG): z=np.zeros(q.nv); z[q.nG+j]=1; le(None,None,z,0); le(None,None,-z,0)
        i0=0 if q.pos=='P' else 2                                          # degree 2 row vanishes
        for j,(a,b) in enumerate(q.ix2):
            if i0 in (a,b): z=np.zeros(q.nv); z[j]=1; le(None,None,z,0); le(None,None,-z,0)
        if 'fk' in q.use:
            fk=q.fk; xs=np.linspace(q.r,q.R,300); 
            for x1 in (1.25,1.35,1.5,1.7,1.95,2.2):
                if x1>=q.R: continue
                rr=linprog(-(xs>=x1).astype(float),A_eq=np.array([np.ones_like(xs),xs**(n-1.),xs**float(n),xs**(n+2.)])/np.array([1,1,1,10])[:,None],b_eq=[1,q.m,1,q.lam/10],bounds=(0,None),method='highs'); mu1=min(1.,-rr.fun+1e-9) if rr.status==0 else 1.
                La=fk.lam(mu1); q.mus.append((x1,mu1,La))
                for k in (1.,(n-2)/2.,n-1.): F=np.maximum(x**k-x1**k,0); dF=k*x**k*(x>x1); le(-J*(dF*dF*y-La*F*F),None,None,0)
        q.nf=len(q.b)
    def quad(q,u,off):
        z=np.zeros(q.nv)
        for j,(a,b) in enumerate(q.ix2): z[off+j]=(1 if a==b else 2)*u[a]*u[b]
        return z
    def cut(q,kind,u,F0):
        n=q.n; h,x,A,J=q.h,q.x,q.A,q.J; hh,AA,rho=q.hh[:,None],q.AA[:,None],q.rho[None,:]; nG=q.nG
        if kind=='P2': q.le(None,None,-q.quad(u,0),0)
        elif kind=='P4': q.le(None,None,-q.quad(u,nG),0)
        elif kind=='S':                                                   # u over (p,v,W,h,A): E (F-F0)^2 - (G2+G4)[u with A eliminated] >= 0
            g=q.e/q.m; u2=np.array(u[:4]); u2[0]+=u[4]*g*(-q.nu[2]); u4=np.array(u[:4]); u4[0]+=u[4]*g*q.nu[4]
            rh=np.minimum(rho,q.x0); F=sum(a*rh**float(k) for a,k in zip(u,q.ks))+u[3]*hh+u[4]*AA; zz=q.quad(u2,0)+q.quad(u4,nG); fac_=1.
            if abs(u[4])>1e-12: fac_=1+q.eps; zz[q.nv-1]-=(1+1/q.eps)*u[4]**2
            q.le(None,-fac_*(F-F0)**2,zz,0)
        elif kind=='E':                                                   # Grad[u] - E2 G2 - E4 G4 - E6 (C-G2-G4) >= 0, exact means
            E2,E4,E6=2*n,4*(n+2),6*(n+4) if 'l4' in q.use else 4*(n+2); mus=[float(np.dot(u[:4],[q.m-q.rp*q.T*i,q.mF,q.lamh,q.eta])) for i in (0,1) for j in (0,1)]; F1,F2=min(mus),max(mus); dF=sum(a*k*x**float(k) for a,k in zip(u,q.ks))*(x<q.x0); y=x*x/h/h-1; rh=np.minimum(rho,q.x0)
            F=sum(a*rh**float(k) for a,k in zip(u,q.ks))+u[3]*hh; z=(E2-E6)*q.quad(u[:4],0)+(E4-E6)*q.quad(u[:4],nG); z[2*nG:2*nG+3]-=2*u[3]*np.array(u[:3])
            q.le(-(J*dF*dF*y+u[3]**2*(x*x-h*h)),E6*(F*F-(F1+F2)*F+F1*F2),z,0)
        q.cuts.append((kind,u,F0))
    def solve(q,iters=60,tl=20.,mar=2e-4,verbose=False,cuts=None):
        t0=time.time(); q.cuts=[]; n=q.n; rng=np.random.default_rng(0); nG=q.nG; hi=np.minimum(np.searchsorted(q.rho,q.hh+1e-12)-1,q.ng-1)
        cols=[(int(c),int(rng.integers(0,hi[q.pair[c]]+1))) for c in rng.choice(q.K1,min(300,q.K1),replace=False)]; i=int(np.argmin((q.h-1)**2+(q.x-1)**2+(q.A-1)**2)); cols.append((i,int(hi[q.pair[i]]))); have=set(cols)
        for c in cuts or []: q.cut(*c)
        Lmask=(np.arange(q.ng)[None,:]>hi[:,None])
        for it in range(iters):
            if time.time()-t0>tl: return -2.
            Phi=np.array(q.Phi); C1=np.array([c[0] for c in cols]); C2=np.array([c[1] for c in cols]); pr=q.pair[C1]; Chi=np.array([X[pr,C2] for X in q.Chi]); M=Phi[:,C1]+Chi; Z=np.array(q.c); b=np.array(q.b); L=len(cols); nr=len(b)
            cs=np.maximum(1.,np.abs(M).max(0))
            for meth in ('highs-ds','highs-ipm','highs'):
                r=linprog(np.r_[np.zeros(L+q.nv),1.],A_ub=np.hstack([M/cs,Z,-np.ones((nr,1))]),b_ub=b,A_eq=np.r_[1/cs,np.zeros(q.nv+1)][None],b_eq=[1],bounds=[(0,None)]*L+[(-50,50)]*q.nv+[(0,None)],method=meth,options=dict(time_limit=6.))
                if r.status==0: break
            q.meth=meth
            if r.status: return -2.
            tau=r.x[-1]; yy=-r.ineqlin.marginals; red1=yy@Phi; nz=np.nonzero(yy>1e-12)[0]; red2=sum(yy[k]*q.Chi[k] for k in nz); red2=np.where(Lmask,1e9,red2); l2=red2.argmin(1); m2=red2.min(1); red=red1+m2[q.pair]; val=red.min(); rhs=yy@b; q.tau,q.val=tau,val-rhs; q.y=yy
            w=r.x[:L]/cs; z=r.x[L:L+q.nv]; q.sol=(C1,C2,w,z)
            if val-rhs>mar and it>0: q.it=it; return val-rhs
            cur=(yy@M).min(); new=0
            for c in np.argsort(red)[:80]:
                if red[c]<cur-1e-9:
                    k=(int(c),int(l2[q.pair[c]]))
                    if k not in have: have.add(k); cols.append(k); new+=1
            if len(q.b)-q.nf>110:                                     # drop inactive cuts
                kp=[k for k in range(len(q.b)) if k<q.nf or yy[k]>1e-12 or k>=len(q.b)-15]; q.Phi=[q.Phi[k] for k in kp]; q.Chi=[q.Chi[k] for k in kp]; q.c=[q.c[k] for k in kp]; q.b=[q.b[k] for k in kp]
            # matrices
            def mat(off):
                S=np.zeros((4,4))
                for j,(a,bb) in enumerate(q.ix2): S[a,bb]=S[bb,a]=z[off+j]
                return S
            G2,G4=mat(0),mat(nG); h,x,A=q.h[C1],q.x[C1],q.A[C1]; rho=q.rho[C2]; J=q.J[C1]*w; rh=np.minimum(rho,q.x0); f=np.array([rh**float(k) for k in q.ks]+[h,A]); mu=f@w; C=(f*w)@f.T-np.outer(mu,mu); g=q.e/q.m
            T2=np.eye(5)[:4]; T2=T2.copy(); T2[0,4]=g*(-q.nu[2]); T4=np.eye(5)[:4].copy(); T4[0,4]=g*q.nu[4]; G2p,G4p=T2.T@G2@T2,T4.T@G4@T4
            y_=(x*x/h/h-1)*(x<q.x0); Gr=np.zeros((4,4)); d=np.array([k*x**float(k) for k in q.ks]); Gr[:3,:3]=(d*(J*y_))@d.T; Gr[3,3]=w@(x*x-h*h); Gr[3,:3]=Gr[:3,3]=z[2*nG:2*nG+3]
            E2,E4,E6=2*n,4*(n+2),6*(n+4) if 'l4' in q.use else 4*(n+2); nc=0
            CA=C.copy(); CA*=1.; CA[4,4]+=(1+1/q.eps)*z[-1]; 
            for S,kind in ((CA-G2p-G4p,'S'),(Gr-E2*G2-E4*G4-E6*(C[:4,:4]-G2-G4),'E'),(G2,'P2'),(G4,'P4')):
                dg=1/np.sqrt(np.maximum(np.diag(Gr if kind=='E' else C)[:len(S)],1e-7)); ev,U=np.linalg.eigh(S*np.outer(dg,dg))
                for t in range(len(S)):
                    if ev[t]<-2e-5: u=U[:,t]*dg; u=u/np.abs(u).max(); q.cut(kind,np.r_[u,np.zeros(5-len(u))],float(u@mu[:len(u)])); nc+=1
            if verbose and it%5==0: print('  it',it,q.meth,'tau %.5f val %.5f'%(tau,val-rhs),'cols',len(cols),'cuts',len(q.cuts),'%.1fs'%(time.time()-t0),flush=True)
            if not new and not nc: return -1.
        return -1.
