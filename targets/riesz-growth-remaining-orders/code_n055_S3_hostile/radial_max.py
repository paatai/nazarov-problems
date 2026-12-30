# Curated by Paata Ivanisvili
# Maximum of (right side)-(left side) of (2.1) over discrete radial data (Lemma 2.2 says: negative for m = 1/4). DC iteration with convex quadratic programmes. No proof.
import numpy as np, sys
def phi(t): return .5*t**4*(3-2*t)/(1-t)**2
def k(t): return t*t*(3-2*t)/(1-t)**2+.5*t**3*(2-t)/(1-t)**3
def S(a,b):
    t=a/b; t0=a/(1+a)
    with np.errstate(divide='ignore',invalid='ignore'): f=np.where(b>=1+a,phi(np.minimum(t,0.999999)),phi(t0)+k(t0)*(t*t-t0*t0))
    return f/a**6
def run(m,nin=40,nout=70,L=200.,starts=4,seed=0):
    ai=np.exp(np.linspace(np.log(.03),0,nin)); ao=np.concatenate([[1.0],np.exp(np.linspace(np.log(1.02),np.log(L),nout-1))])
    a=np.concatenate([ai[:-1],ao]); isout=np.arange(len(a))>=nin-1; n=len(a)      # mass at 1 is counted as outer (harmless for a check)
    # element 0 is not an atom but the core dN = 3 r^2 dr on (0,rho0) (constant p there, no energy); g = (al - M r^-2)/(2r) to the right of its radius
    rho0=a[0]; al=a**-2.; M=np.ones(n); al[0]=3*rho0; M[0]=rho0**3
    A,B=np.meshgrid(a,a,indexing='ij'); be=np.maximum(A,B)**-2.; aa=np.outer(al,al); am=np.outer(al,M); mm=np.outer(M,M)
    E=.5*aa*be-.75*(am+am.T)*be**2+1.5*mm*be**3
    Q=-E.copy()
    out=isout.astype(float)
    P1=out[:,None]*A**-4.*.5*(B<A)*(al[None,:]-M[None,:]*A**-2.); Q-=.5*(P1+P1.T)
    SI=np.zeros((n,n)); i,j=np.where(~isout[:,None]&isout[None,:]); SI[i,j]=S(a[i],a[j]); tq=(np.arange(200)+.5)/200*rho0; jo=np.where(isout)[0]; SI[0,jo]=(S(tq[:,None],a[jo][None,:])*3*tq[:,None]**2).mean(0)*rho0; Q+=.5*(SI+SI.T)
    i,j=np.where(isout[:,None]&isout[None,:]); mn=np.minimum(a[i],a[j]); mx=np.maximum(a[i],a[j]); So=np.zeros((n,n)); So[i,j]=mn**-6.*S(np.ones_like(mn),mx/mn); Q+=.5*So
    one=(a==1.0)&isout; Q[np.ix_(one,one)]+=.5
    c=out*a**(m-4)
    PP=lambda r: .5*(a<r)*(al-M*r**-2.)
    rg=np.concatenate([ao[1:],np.sqrt(ao[1:-1]*ao[2:]),L*np.exp(np.linspace(.1,4,12))]); G=np.array([PP(r) for r in rg]); h=rg**m; Aeq=PP(1.0)[None,:]
    # P'(1) <= m, i.e. total mass in [0,1] <= m, follows from P <= r^m near 1
    G=np.vstack([G,(a<=1.0)*M]); h=np.append(h,m)
    # difference-of-convex iteration: Q = Q_+ - Q_-, the convex part Q_+ is linearized; each step is a convex quadratic programme (cvxopt)
    from cvxopt import matrix, solvers
    solvers.options['show_progress']=False; solvers.options['abstol']=1e-7; solvers.options['reltol']=1e-7; solvers.options['feastol']=1e-7
    sc=a**3.; sc[0]=1.; Qs=Q*np.outer(sc,sc); cs=c*sc; Gs=np.vstack([G*sc,-np.eye(n)]); hs=np.concatenate([h,np.zeros(n)]); As=Aeq*sc
    w,U=np.linalg.eigh(.5*(Qs+Qs.T)); Qp=(U*np.maximum(w,0)) @ U.T; Qm=(U*np.maximum(-w,0)) @ U.T
    rng=np.random.default_rng(seed); best=-99
    for st in range(starts):
        z=np.zeros(n) if st==0 else rng.exponential(size=n)*rng.choice([0,1],size=n)*m
        old=-99
        for it in range(200):
            try: r=solvers.qp(matrix(2*Qm+1e-9*np.eye(n)),matrix(-(cs+2*Qp @ z)),matrix(Gs),matrix(hs),matrix(As),matrix([1.0]),kktsolver='ldl')
            except (ValueError,ArithmeticError): break
            z=np.array(r['x']).ravel(); F=cs @ z+z @ Qs @ z
            if F-old<1e-7: break
            old=F
        if F>best: best=F; xb=z*sc
    n_in=(xb*M)[a<=1].sum(); return best,n_in,[(float(round(a[i],3)),float(round(xb[i],4))) for i in np.argsort(-xb*a**-3.)[:6]]
for m in (0.20,0.22,0.25,0.27,0.28,0.30):
    b=run(m); print("m=%.2f  max(RHS-LHS)=%.4f  mass in B(y,1)=%.4f"%(m,b[0],b[1]),flush=True)
print("finer grids for m = 0.25 (atoms cost self-energy, so the values increase with the refinement)")
for ni,no in ((60,105),(90,150),(130,220)):
    b=run(.25,nin=ni,nout=no,L=100.,starts=2); print(ni,no,"max = %.4f"%b[0],flush=True)
