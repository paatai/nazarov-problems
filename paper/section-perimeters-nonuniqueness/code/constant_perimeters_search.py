# Curated by Paata Ivanisvili
# Experiment of Section 11.3 (not used in the proofs): minimize the oscillation of log per over convex bodies (gauge function Gamma = 1 + sum c_i Y_i, convexity is linear in c) with one coefficient prescribed.
# Usage: python3 constant_perimeters_search.py [class degree]; class D4 = symmetry of a square prism, O = symmetry of the cube. Without arguments: D4 14 and O 18.
import numpy as np, sys, time
if len(sys.argv)<3:  # without arguments: the two runs of the paper
    import subprocess
    for args in (('D4','14'),('O','18')): subprocess.run([sys.executable,__file__,*args],check=True)
    sys.exit()
t0=time.time(); rng=np.random.default_rng(0); cls=sys.argv[1]; L=int(sys.argv[2]); nt=128; t=np.arange(nt)*2*np.pi/nt
def inv(X):
    x,y,z=X[...,0],X[...,1],X[...,2]
    if cls=='O': return [(x**4+y**4+z**4-.6,4),(x*x*y*y*z*z-1/105.,6)]
    n=int(cls[1:]); w=(x+1j*y)**n; return [(z*z-1/3.,2),(w.real if n%2==0 else z*w.real,n+(n%2))]
def feats(X):
    a,b=inv(X); F=[]
    for i in range(0,L//a[1]+1):
        for j in range(0,(L-i*a[1])//b[1]+1):
            if i+j>0: F.insert(0 if (i==1 and j==0) else len(F),a[0]**i*b[0]**j)
    return np.array(F)
M=300; U=rng.normal(size=(M,3)); U/=np.linalg.norm(U,axis=1)[:,None]; A=rng.normal(size=(M,3))
E1=np.cross(U,A); E1/=np.linalg.norm(E1,axis=1)[:,None]; E2=np.cross(U,E1); X=E1[:,None,:]*np.cos(t)[None,:,None]+E2[:,None,:]*np.sin(t)[None,:,None]
F=feats(X); nf=len(F); k=1j*np.arange(nt//2+1); k[-1]=0
G=F.reshape(nf,-1); m0=G.mean(1); G=G-m0[:,None]; C=np.linalg.cholesky(G@G.T/G.shape[1]); Ci=np.linalg.inv(C); F=np.tensordot(Ci,F-m0[:,None,None],1)
FF=np.fft.rfft(F,axis=-1); Ft=np.fft.irfft(FF*k,n=nt,axis=-1); K2=-np.arange(nt//2+1)**2.; Ftt=np.fft.irfft(FF*K2,n=nt,axis=-1); S=(F+Ftt).reshape(nf,-1).T
half=nt//2; Fh,Fth=F[...,:half],Ft[...,:half]
def ev(c,jac=True):
    g=1+np.tensordot(c,Fh,1); p=np.tensordot(c,Fth,1); q=np.sqrt(g*g+p*p); P=(q/g**2).mean(1); l=np.log(P); r=l-l.mean()
    if not jac: return r,g.min()
    Ey=-(g*g+2*p*p)/g**3/q; Ep=p/g**2/q; J=np.array([(Ey*Fh[i]+Ep*Fth[i]).mean(1) for i in range(nf)]).T/P[:,None]; return r,J-J.mean(0)
def mini(c,s,mu_end=1e-9):
    c=c.copy(); c[0]=s; free=np.arange(1,nf); mu=1e-3
    # make feasible by damping the other coefficients
    while (1+S@c).min()<=0:
        c[1:]*=.8
        if np.abs(c[1:]).max()<1e-6: return None
    while mu>mu_end:
        for it in range(25):
            r,J=ev(c); J=J[:,free]; sl=1+S@c; W=S[:,free]/sl[:,None]; nn=len(sl)
            g=J.T@r/M-mu*W.sum(0)/nn; H=J.T@J/M+mu*W.T@W/nn+1e-12*np.eye(len(free)); d=np.zeros(nf); d[free]=-np.linalg.solve(H,g)
            f0=(r@r)/2/M-mu*np.log(sl).mean(); a=1.0
            while a>1e-8:
                cn=c+a*d; sn=1+S@cn
                if sn.min()>0:
                    rn,gm=ev(cn,False)
                    if gm>0 and (rn@rn)/2/M-mu*np.log(sn).mean()<f0+1e-4*a*(g@d[free]): break
                a/=2
            if a<=1e-8: break
            c=cn
            if -(g@d[free])<1e-4*mu: break
        mu/=10
    return c
print("class",cls,"degree",L,"unknowns",nf,"%.0fs"%(time.time()-t0),flush=True)

def start(par):
    if cls=='O': g=(np.abs(X)**par).sum(-1)**(1/par)
    else: g=np.sqrt(X[...,0]**2+X[...,1]**2+X[...,2]**2/par**2)
    g=g/g.mean(); return (F*(g-1)[None]).reshape(nf,-1).mean(1)
pars=[1.5,1.7,2.3,2.7,3.5] if cls=='O' else [.4,.5,.6,.7,.85,1.2,1.5,2.0,2.5]
for par in pars:
    c0=start(par); best=None
    if (1+S@c0).min()<=0: print("  start",par,"not convex after projection"); continue
    for tr in range(3):
        cc=c0+(0 if tr==0 else 1)*rng.normal(size=nf)*.02/np.sqrt(nf); cc[0]=c0[0]
        q=mini(cc,c0[0],1e-8)
        if q is None: continue
        r,_=ev(q,False); v=np.sqrt(r@r/M)
        if best is None or v<best[0]: best=(v,q)
    if best is None: print("  start",par,"infeasible"); continue
    c=best[1]; g=1+np.tensordot(c,Fh,1); r0=np.sqrt((ev(c0,False)[0]**2).mean())
    print("  start %.2f s=%+.3f rms osc of log per: start %.4f, minimum %.5f (ratio to |s| %.3f)  radial range %.3f min curvature %.1e |other coeffs| %.3f  %.0fs"%(par,c0[0],r0,best[0],best[0]/abs(c0[0]),g.max()/g.min(),(1+S@c).min(),np.linalg.norm(c[1:]),time.time()-t0),flush=True)
