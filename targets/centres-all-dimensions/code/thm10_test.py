# Curated by Paata Ivanisvili
"""Numerical test (not part of the proof) of (9.1), (11.1), (11.2), Lemma 11.2 and (11.4) on random polytopes in R^d with o=0, R=1.
b, |K|, |bd K|, e_p, pbar, z, T' are computed exactly from the facets, M and the means in Lemma 11.2 by Monte Carlo."""
import numpy as np, sys, ctypes
from math import gamma,sqrt,pi,factorial
from scipy.spatial import ConvexHull
from scipy.optimize import linprog,minimize
rng=np.random.default_rng(int(sys.argv[1])); L=ctypes.CDLL('./libev.so')   # g++ -O2 -march=native -shared -fPIC -o libev.so thm10_eval.cpp
D=ctypes.c_double; L.evalb.argtypes=[ctypes.c_int]+[D]*6+[ctypes.POINTER(D)]
def body(d,kind):
    if kind==0: m=int(rng.integers(d+1,2*d)); P=rng.normal(size=(m,d))
    elif kind==1: e=np.eye(d)[1]; P=np.vstack([e,-e]); 
    else: m=int(rng.integers(3,6)); B=np.linalg.qr(rng.normal(size=(d,d)))[0][:, :max(2,m-1)]; P=rng.normal(size=(m,B.shape[1])) @ B.T
    P/=np.linalg.norm(P,axis=1)[:,None]; s=linprog(rng.random(len(P)),A_eq=np.vstack([P.T,np.ones(len(P))]),b_eq=np.r_[np.zeros(d),1],bounds=[(0,None)]*len(P))
    if s.status!=0: return None
    lam=s.x; J=lam>1e-9; k=int(rng.integers(d+1,3*d)); c=rng.normal(size=d); c/=np.linalg.norm(c); a=rng.uniform(.0,.95); X=a*c+rng.normal(size=(k,d))*rng.uniform(.05,.5)*rng.random((k,1)); n=np.linalg.norm(X,axis=1); X/=np.maximum(1,n/.999)[:,None]; return P,P[J],lam[J],np.vstack([P,X])
def run(d,kind,NM=60000):
    r=body(d,kind)
    if r is None: return None
    P0,P,lam,V=r; n=d-1
    try: H=ConvexHull(V)
    except Exception: return None
    F=V[H.simplices]; E=F[:,1:]-F[:,:1]; ar=np.sqrt(np.maximum(0,np.linalg.det(np.einsum('fik,fjk->fij',E,E))))/factorial(d-1); nu=H.equations[:,:-1]; h=-H.equations[:,-1]; S=ar.sum(); w=ar/S; cen=F.mean(1); b=w @ cen; mu=(w*h).sum(); a=(w*h) @ nu; A=np.einsum('f,fi,fj->ij',w,nu,nu)
    g=P @ (d*b-a); Q=P @ A @ P.T; res=minimize(lambda x:(x @ g+.5*x @ Q @ x,g+Q @ x),np.full(len(P),1/len(P)),jac=True,bounds=[(0,None)]*len(P),constraints=dict(type='eq',fun=lambda x:x.sum()-1,jac=lambda x:np.ones(len(P))),method='SLSQP',options=dict(ftol=1e-14,maxiter=500)); al=np.maximum(res.x,0); al/=al.sum(); pb=al @ P; ep=a-A @ pb; z=d*b-ep; nz=np.linalg.norm(z); v=z/nz; ze=nz/(d-2); tau=P @ v; t=-tau.min(); c=((d-2)*ze+t)/n; q=(z-pb)/n
    if t<0 or abs(-pb @ v-t)>1e-5: return None
    B2=b @ b; o1=1-mu**2-2/(d+1)*(1-mu+(d-2)/d*ze*t)-B2; b0=(d-2)*ze/d; l=sqrt(1+b0*b0+2*b0*t); K0=(1+1/d)*l-(1+b0*t)/l; Cs=sqrt(1+K0*K0)+.25/d; o2=1-(d-2)/d*mu**2-2/(d+1)*(1+(d-2)/d*ze*t-Cs*mu)-l*l/d**2-B2
    th=lam @ tau**2; y=min(1,th/t) if t>1e-9 else 0.; Pp=P-tau[:,None]*v; m1=(lam*tau) @ Pp; mm=t*sqrt(max(0,1-y*y)); hh=min(1,np.linalg.norm(m1)/mm) if mm>1e-9 else 0.; Tp=np.einsum('j,ji,jk->ik',lam,Pp,Pp); ew,ev=np.linalg.eigh(Tp); f=ev[:,-1]
    G=rng.normal(size=(NM,d)); hG=np.maximum((G @ V.T).max(1),0); hm=np.maximum((-G @ V.T).max(1),0); x=.5*(hG+hm)*sqrt(pi/2); M=x.mean(); sd=x.std()/sqrt(NM); out=(D*3)(); L.evalb(d,min(1,c),t,y,hh,mu,float(b @ v),out)
    # Lemma 11.2 for E=Rv and E=span(v,f)
    gaps=[]
    for Eb in (v[:,None],np.c_[v,f]):
        wv=Eb @ rng.normal(size=Eb.shape[1])*rng.uniform(0,1.5); rr=rng.uniform(.3,2.5); X=rng.normal(size=(20000,d)); X-=(X @ Eb) @ Eb.T; X/=np.linalg.norm(X,axis=1)[:,None]; hh2=((wv+rr*X) @ V.T).max(1); gaps.append(hh2.mean()-b @ wv-rr*(d-Eb.shape[1])/d*mu)
    qi=(H.equations[:,:-1] @ q+H.equations[:,-1]).max(); return dict(o1=o1,o2=o2,q=-qi,T1=gaps[0],T2=gaps[1],MJ=M-out[0]+4*sd,MC=M-out[1]+4*sd,rho=d/(d-2)*sqrt(B2),M=M,mu=mu,t=t,sup=c)
if __name__=="__main__":
    for d in map(int,sys.argv[3].split(',')):
        mn={}; cnt=0
        for it in range(int(sys.argv[2])):
            r=run(d,it%3)
            if r is None: continue
            cnt+=1
            for k in ('o1','o2','q','T1','T2','MJ','MC'):
                if r[k]<mn.get(k,(9,))[0]: mn[k]=(r[k],round(r['rho'],3),round(r['M'],3),round(r['mu'],3),round(r['t'],3))
        print('d=%d: %d bodies. Smallest differences (right side minus left side; all should be >= 0, up to 1e-9):'%(d,cnt))
        for k,s in (('q','q in K'),('o1','(11.1)'),('o2','(11.2)'),('T1','(11.3), dim E=1'),('T2','(11.3), dim E=2'),('MJ','M-(Jk+max(AT,D)) (+4 std)'),('MC','M-(two cases) (+4 std)')): print('   %-28s %.5f   at rho=%.3f M=%.3f mu=%.3f t=%.3f'%((s,)+mn[k]),flush=True)
