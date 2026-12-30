# Curated by Paata Ivanisvili
# Numerical (not rigorous) search of the smallest eigenvalue of the scaled matrix (double precision, own formulas as in own_M.py, gradients in closed form).
import numpy as np
L=[l.split() for l in open('/tmp/mr/run/cert_S_1333_1400.txt').read().split('\n')[1:] if l.strip()]; T=[(l[0],)+tuple(map(int,l[1:])) for l in L[2:]]
D={k:np.array([t[1:] for t in T if t[0]==k],float) for k in 'HABC'}
def f(tab,rho,r,s):
    d=s-1.4; g=(1+r*r)/2; lam=(tab[:,1]+tab[:,2]*d)/1000; mu=(tab[:,3]+tab[:,4]*d)/1000; nu=(tab[:,5]+tab[:,6]*d)/1000; k=tab[:,7]; c=(tab[:,8]+tab[:,9]*(s-1.3665)/.0335)*1e-9
    b=c*rho**lam*r**mu*g**(nu/2); q=r*r-1; v=b*q**k; dq=np.where(k>0,k*q**np.maximum(k-1,0),0)*b*2*r; return v, v*lam/rho, v*(mu/r+nu/2*r/g)+dq        # value, d_rho, d_r
def M(p,s,frame):
    x,y=p; rho=np.hypot(x-1,y); r=np.hypot(x,y); sp,l=2.59,.11; n0=1-(sp-s)/2; N=sp+1; er=np.array([x-1,y])/rho; ep=np.array([x,y])/r; g=lambda a,b:a*er+b*ep
    v,a,b=f(D['H'],rho,r,s); H=v.sum(); gH=g(a.sum(),b.sum()); R,P=rho/r,1/r; v,a,b=f(D['H'],R,P,s); h=v.sum(); ha,hb=a.sum(),b.sum(); e=l-s-1; gH0=e*r**(e-1)*h*ep+r**e*(ha*(er/r-rho/r**2*ep)+hb*(-1/r**2)*ep)
    gh=n0*(l*r**(l-1)*ep*rho**(-s-1)-(s+1)*(r**l-1)*rho**(-s-2)*er)+gH0; chi=(1+rho*rho)**-.5; gc=-rho*chi**3*er; F={}
    for t in 'ABC':
        tab=D[t]; v,a,b=f(tab,rho,r,s); q=tab[:,0]==1; f1,f0=v[q].sum(),v[~q].sum(); G1=g(a[q].sum(),b[q].sum()); G0=g(a[~q].sum(),b[~q].sum()); PP=np.array([x-1,y]); pp=np.array([x,y]); F[t]=(f1*PP+f0*pp,N*(f1+f0)+PP @ G1+pp @ G0)
    # columns: grad W (2), W, c as linear functions of v=(v0,v1,v2,v3) given by frame (4x4)
    B=frame; w=B[:2]; W=B[2]; c=B[3]; U=W+c*chi; gU=w+np.outer(gc,c); dr=er @ gU; sq=dr-n0*(U-c)/rho; S=lambda a,b:np.outer(a,b)/2+np.outer(b,a)/2
    Q=(s+1)*rho**(-s-1)*S(sq,sq)+H*(S(gU[0],gU[0])+S(gU[1],gU[1]))+S(U,gH @ gU)-S(c,gh @ gU)+2*S(W,F['A'][0] @ w)+F['A'][1]*S(W,W)+2*S(c,F['B'][0] @ w)+2*F['B'][1]*S(c,W)+F['C'][1]*S(c,c); return Q,H
def hat(reg,z,om,s):
    C,Sn=np.cos(om),np.sin(om); n0=1-(2.59-s)/2; jd=s-.65; j0=s-.86; m=1.54
    if reg==0: p=(1+z*C,z*Sn); be=[-s-1,-s-.2,-s-2.6,-s-1.4]; fr=np.array([[C,-Sn,n0/z*C,0],[Sn,C,n0/z*Sn,0],[0,0,1,0],[0,0,0,1]])
    else: r=z if reg==1 else 1/z; p=(r*C,r*Sn); be=[-j0,-j0,-j0-2,-2*jd-2+j0] if reg==1 else [m,m,m+2,3.79]; fr=np.array([[C,-Sn,0,0],[Sn,C,0,0],[0,0,1,0],[0,0,0,1]])
    k=z**(-np.array(be)/2); Q,H=M(p,s,fr*k); return Q
if __name__=='__main__':
    from scipy.optimize import minimize
    rng=np.random.default_rng(1)
    for reg,name in ((0,'pole'),(1,'zero'),(2,'infinity')):
        best=(9,)
        for s in np.linspace(1.333,1.4,9):
            Z=np.exp(-1-np.concatenate([rng.random(400)*2,rng.random(400)*12])); O=rng.random(800)*np.pi
            for z,o in zip(Z,O):
                q=hat(reg,z,o,s)
                if z<1e-4 and reg==0: continue        # cancellation in double precision
                e=np.linalg.eigvalsh(q)[0]
                if e<best[0]: best=(e,z,o,s)
        r=minimize(lambda v:np.linalg.eigvalsh(hat(reg,min(np.exp(v[0]),np.exp(-1)),v[1],min(max(v[2],1.333),1.4)))[0],[np.log(best[1]),best[2],best[3]],method='Nelder-Mead',options=dict(maxiter=600)); print(name,'smallest eigenvalue found %.3e at z=%.4g angle %.3f s=%.4f'%(r.fun,min(np.exp(r.x[0]),np.exp(-1)),r.x[1],min(max(r.x[2],1.333),1.4)))
    best=(9,)
    for _ in range(60000):
        a,b,s=rng.uniform(-2.75,2.75),rng.uniform(0,2.75),rng.uniform(1.333,1.4)
        if np.hypot(a,b)<.367 or np.hypot(a-1,b)<.367 or np.hypot(a,b)>2.72: continue
        q,_=M((a,b),s,np.eye(4)); e=np.linalg.eigvalsh(q)[0]
        if e<best[0]: best=(e,a,b,s)
    print('rest: smallest eigenvalue found %.3e at'%best[0],best[1:])
    for s in (1.4,1.401,1.402):
        e=[(np.linalg.eigvalsh(hat(2,z,o,s))[0],z,o) for z in np.exp(-np.linspace(.8,14,120)) for o in np.linspace(0,np.pi,61)]; print('infinity, s=%.3f: min over a grid %.3e at z=%.3g angle %.3f'%((s,)+min(e)))
