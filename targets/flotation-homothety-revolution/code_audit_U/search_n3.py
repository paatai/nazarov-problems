# Curated by Paata Ivanisvili
# n = 3: search for non-ellipsoidal unconditional solutions of B_delta(K)=lambda K, one density (evidence only).
import numpy as np, sympy as sp, time
X=sp.symbols('x y z',positive=True); r2=sum(s**2 for s in X); r=sp.sqrt(r2)
def harm(k):
    mons=[(a,b,k-a-b) for a in range(k+1) for b in range(k+1-a)]; cs=sp.symbols('c0:%d'%len(mons)); P=sum(c*X[0]**(2*a)*X[1]**(2*b)*X[2]**(2*g) for c,(a,b,g) in zip(cs,mons))
    L=sp.Poly(sp.expand(sum(sp.diff(P,s,2) for s in X)),*X); M=sp.Matrix([[sp.diff(e,c) for c in cs] for e in L.coeffs()])
    return [sum(v[i]*X[0]**(2*a)*X[1]**(2*b)*X[2]**(2*g) for i,(a,b,g) in enumerate(mons)) for v in M.nullspace()]
basis=[]
for k in (2,3,4):
    for H in harm(k): basis.append((k,H*r**(1-2*k)))
nt,nph=26,26
gx,gw=np.polynomial.legendre.leggauss(nt); gx=(gx+1)/2; gw=gw/2; gp,gq=np.polynomial.legendre.leggauss(nph); gp=(gp+1)*np.pi/4; gq=gq*np.pi/4
Z,PH=np.meshgrid(gx,gp,indexing='ij'); S=np.sqrt(1-Z**2); U=np.stack([S*np.cos(PH),S*np.sin(PH),Z],-1).reshape(-1,3); W=(gw[:,None]*gq[None]).ravel()
def tab(e):
    f=sp.lambdify(X,[e]+[sp.diff(e,s) for s in X]+[sp.diff(e,s,q) for s in X for q in X],'numpy'); v=f(*U.T); v=[np.broadcast_to(np.asarray(a,float),(len(U),)) for a in v]
    return v[0],np.stack(v[1:4],-1),np.stack(v[4:],-1).reshape(-1,3,3)
T=[tab(e) for _,e in basis]; T0=tab(r); nb=len(T)
for i,(v,g,H) in enumerate(T):
    s=np.abs(np.linalg.eigvalsh(H)).max(); T[i]=(v/s,g/s,H/s)
idx=np.arange(0,len(U),9); sg=np.array([[a,b,c] for a in (1,-1) for b in (1,-1) for c in (1,-1)])
def body(c):
    h=T0[0]+sum(ci*t[0] for ci,t in zip(c,T)); g=T0[1]+sum(ci*t[1] for ci,t in zip(c,T)); H=T0[2]+sum(ci*t[2] for ci,t in zip(c,T)); ev=np.linalg.eigvalsh(H+U[:,:,None]*U[:,None,:])
    return h,g,ev
def F(c,D):
    h,g,ev=body(c); w=h*ev.prod(-1)*W; V=8*w.sum()/3; q=[]
    for m in idx:
        s=(g@(sg*U[m]).T).ravel(); ww=np.repeat(w,8); p=s>0; s=s[p]; ww=ww[p]; lo,hi=0,h[m]
        for _ in range(45):
            t=(lo+hi)/2; o=s>t; a=((1-(t/s[o])**3)*ww[o]).sum()/3
            if a>D*V: lo=t
            else: hi=t
        o=s>t; q.append(((1-(t/s[o])**4)*s[o]*ww[o]).sum()/4/(D*V)/h[m])
    q=np.array(q); return q-q.mean()
rng=np.random.default_rng(5); t0=time.time()
for D in (.5,.25,.08):
    print('D=%.2f, ball residual %.1e'%(D,np.abs(F(np.zeros(nb),D)).max()),flush=True)
    for run in range(3):
        c=rng.normal(size=nb); lo,hi=0,50.
        for _ in range(40):
            m=(lo+hi)/2
            if body(m*c)[2].min()>0: lo=m
            else: hi=m
        c=c*lo*rng.uniform(.5,.95); s0=np.abs(body(c)[0]-1).max(); f=F(c,D)
        for it in range(12):
            J=np.array([(F(c+1e-5*e,D)-f)/1e-5 for e in np.eye(nb)]).T; d=-np.linalg.lstsq(J,f,rcond=None)[0]; s=1.
            while s>1e-3:
                cn=c+s*d
                if body(cn)[2].min()>0:
                    fn=F(cn,D)
                    if np.linalg.norm(fn)<np.linalg.norm(f): break
                s/=2
            if s<=1e-3: break
            c,f=cn,fn
            if np.linalg.norm(f)<2e-5: break
        print('   start max|h-1| %.3f -> residual %.1e, max|h-1| %.1e  (%.0f s)'%(s0,np.linalg.norm(f),np.abs(body(c)[0]-1).max(),time.time()-t0),flush=True)
