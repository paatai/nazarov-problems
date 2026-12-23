# Curated by Paata Ivanisvili
# Search for the multipliers of Section 3 by semidefinite programming (floating point; nothing here is part of the proof).
# A certificate is kept only if the rigorous programs verify.py / verify_near.py accept it.
#   python3 search.py n corner OUT            certificate near the ball
#   python3 search.py n strip c1 c0 wm OUT    one-sided certificate for c1<=c<=c0, 1<=w0<=wm
#   python3 search.py n boxes c1 c2 w1 w2 OUT adaptive covering by boxes in (c,v0,w0)
import sys, json, copy, time, warnings
import numpy as np, cvxpy as cp
from math import pi, gamma, sqrt, gcd
from scipy.optimize import brentq
from scipy.integrate import quad
import verify as V, verify_near as VN
warnings.filterwarnings('ignore')
kap=lambda k:pi**(k/2)/gamma(k/2+1)
def lam(k,n):
    r=(-1.)**(k//2)
    for i in range(k//2): r*=(2*i+1)/(n-1+2*i)
    return r
def T(q,n):
    m=n-1
    if q<=.5: return 1/3,1/3
    b=brentq(lambda b:(1-(1-b)**n)/(n*b)-1/(2*q),1e-9,1); tM=2*q*quad(lambda s:s*s*(1-b*s)**m,0,1)[0]; d=(1-1/(2*q))*n/(n-1)
    return 2*q*((1-d)**3/3+quad(lambda s:s*s*((1-s)/d)**m,1-d,1)[0]),tM
qe=lambda n:kap(n-1)/kap(n)
gn=lambda n:(2+(n-1)*sqrt(n+2))/(2*(n+1))
def rlo(n,c1,v2,w1): return sqrt(w1/((n+2)*v2*T(qe(n)*c1/v2,n)[1]))
def Rhi(n,c2,v1,w2): return sqrt(w2/((n+2)*v1*T(min(qe(n)*c2/v1,gn(n)),n)[0]))
class Box:
    def __init__(s,n,pw=None,NR=24,NH=10,nt=5,kmax=30):
        s.n=n; s.pw=pw or [n-1,n+2,-3,2*n]; s.m=len(s.pw); s.NR,s.NH,s.nt,s.kmax=NR,NH,nt,kmax
        m=s.m; s.iu=[(i,j) for i in range(m) for j in range(i,m)]
    def solve(s,c1,c2,v1,v2,w1,w2,near=False):
        n,m,pw,iu=s.n,s.m,s.pw,s.iu; r=rlo(n,c1,v2,w1); R=Rhi(n,c2,v1,w2)
        if r>=1 or R<=1: return 'empty'
        P=[]
        for x in np.linspace(0,1,s.NR)**1.1:
            rho=r+(R-r)*x; H=min(R,(r*r+sqrt(max(0,(rho*rho-r*r)*(R*R-r*r))))/rho)
            for y in np.linspace(0,1,s.NH)**1.3: P.append((rho,rho+(H-rho)*y))
        P=np.array(P); cs=[c1,c2] if c2>c1 else [c1]; ws=[w1,w2] if w2>w1 else [w1]
        pts=np.concatenate([np.c_[P,np.full(len(P),c),np.full(len(P),w)] for c in cs for w in ws]); rho,h,c,w=pts.T; b=c/h; D=1-rho/h; K=len(rho)
        g=np.stack([rho**q-(w if q==n+2 else 1.) for q in pw],1); dg=np.stack([q*rho**q for q in pw],1)
        A=cp.Variable((m,m),symmetric=True); B=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); ga=cp.Variable(); l=cp.Variable(4); t=cp.Variable(); mv=cp.Variable()
        ts=r+(R-r)*np.linspace(.15,1.0,s.nt); kj=cp.Variable(s.nt,nonneg=True)
        G2=np.stack([g[:,i]*g[:,j]*(1 if i==j else 2) for i,j in iu],1); DG2=np.stack([dg[:,i]*dg[:,j]*(1 if i==j else 2) for i,j in iu],1)
        Av=cp.hstack([A[i,j] for i,j in iu]); Bv=cp.hstack([B[i,j] for i,j in iu]); L=np.stack([rho**(n-1)-1,b-1,rho**(n+2)-w,rho**n],1)
        I0=G2@Av+((b-1)[:,None]*g)@d+be*(b-1)**2+L@l+mv+np.stack([(n-1)*np.maximum(tj-rho,0)/rho for tj in ts],1)@kj
        Y=DG2@Bv-np.stack([(rho<tj-1e-12)*1. for tj in ts],1)@kj; S=(b[:,None]*dg)@e; Zm=-ga*b**2; Ym=rho**2/r**2-1
        sg=cp.Variable(K,nonneg=True); ta=cp.Variable(K,nonneg=True); X=ta-Y; Q=S-sg
        cons=[I0+cp.multiply(ta,Ym)-cp.multiply(sg,D)<=-t,mv>=-l[3]*v1,mv>=-l[3]*v2,ga<=-1e-3,X>=0,cp.SOC(X+Zm,cp.vstack([Q,X-Zm]),axis=0)]
        E1=np.zeros((m,m)); E1[0,0]=1
        def sy(v): return cp.bmat([[(v[j] if i==0 else 0)/2+(v[i] if j==0 else 0)/2 for j in range(m)] for i in range(m)])
        Sd,Se=sy(d),sy(e); ep=2e-4
        for k in list(range(2,s.kmax+1,2)):
            la,Ek=lam(k,n),k*(k+n-2); M=A+Ek*B+la*Sd+Ek*la*Se+(be*la**2+ga*Ek*la**2)*E1
            if k==2: idx=[i for i in range(m) if pw[i]!=n+2]; M=cp.bmat([[M[i,j] for j in idx] for i in idx])
            cons.append(M-ep*np.eye(M.shape[0])>>0)
        cons.append(B-1e-5*np.eye(m)>>0); idx=[i for i in range(m) if pw[i] not in (n-1,n+2)]
        cons.append(cp.bmat([[A[i,j] for j in idx] for i in idx])-1e-5*np.eye(len(idx))>>0)
        cons.append(cp.norm(cp.hstack([Av,d,cp.reshape(be,(1,),order='C'),l]),'inf')<=1)
        pr=cp.Problem(cp.Maximize(t),cons)
        try: pr.solve(solver='CLARABEL')
        except Exception as ex: return None
        if t.value is None: return None
        return dict(t=float(t.value),A=A.value.tolist(),B=B.value.tolist(),d=d.value.tolist(),e=e.value.tolist(),be=float(be.value),ga=float(ga.value),l=l.value.tolist(),k=kj.value.tolist(),ts=ts.tolist(),box=(c1,c2,v1,v2,w1,w2),r=r,R=R,pw=pw,n=n)
def finecheck(x,NR=90,NH=40,nc=3,nw=3):
    """max over a fine grid of the pointwise upper bound (sigma optimised)"""
    n,pw=x['n'],x['pw']; r,R=x['r'],x['R']; c1,c2,v1,v2,w1,w2=x['box']; A=np.array(x['A']);B=np.array(x['B']);d=np.array(x['d']);e=np.array(x['e']);l=np.array(x['l']);k=np.array(x['k']);ts=np.array(x['ts']); be,ga=x['be'],x['ga']; worst=-1e9
    rho=(r+(R-r)*np.linspace(0,1,NR))[:,None]*np.ones((1,NH)); H=np.minimum(R,(r*r+np.sqrt(np.maximum(0,(rho**2-r*r)*(R*R-r*r))))/rho); h=rho+(H-rho)*np.linspace(0,1,NH)[None,:]; D=1-rho/h; Ym=rho**2/r**2-1
    dg=np.stack([q*rho**q for q in pw],-1); Y=np.einsum('...i,ij,...j->...',dg,B,dg)-((rho[...,None]<ts-1e-12)*k).sum(-1); W=5*0+(n-1)*(np.maximum(ts-rho[...,None],0)*k).sum(-1)/rho; mv=max(-l[3]*v1,-l[3]*v2)
    for c in np.linspace(c1,c2,nc):
        b=c/h; S=b*(dg@e); Zm=-ga*b**2
        for w in np.linspace(w1,w2,nw):
            g=np.stack([rho**q-(w if q==n+2 else 1.) for q in pw],-1); I0=np.einsum('...i,ij,...j->...',g,A,g)+(b-1)*(g@d)+be*(b-1)**2+l[0]*(rho**(n-1)-1)+l[1]*(b-1)+l[2]*(rho**(n+2)-w)+l[3]*rho**n+mv+W
            # minimise over sigma>=0:  -sigma D + Ym*max(0,Y+(S-sigma)^2/(4Zm))
            best=np.full(rho.shape,1e9)
            s1=S+2*Zm*D/np.maximum(Ym,1e-12)                         # stationary point of the quadratic branch
            s2=S+np.sqrt(np.maximum(-Y,0)*4*Zm)                       # largest sigma with zero second term
            for sg in (np.maximum(s1,0),np.maximum(s2,0),0*S,np.maximum(S,0)):
                v=-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*Zm)); best=np.minimum(best,v)
            worst=max(worst,float((I0+best).max()))
    return worst
def run(c0,c1,w0,w1,out,n=6,tmin=5e-4,tmax_time=600,bases=([5,8,-4],[5,8,-3,12],[5,8,-8,14]),scale=(.02,.06,.02),maxw=2.):
    X=[Box(n,b,NR=30,NH=12) for b in bases]; t0=time.time(); todo=[(c0,c1,1.,3.,w0,w1)]; nd=0; ns=0; q0,G=qe(n),gn(n)
    while todo:
        c1_,c2_,v1,v2,w1_,w2_=todo.pop(); v1=max(v1,1.,q0*c1_/G); v2=min(v2,c2_**n,w2_**(1/3)); w1_=max(w1_,v1**3)
        if v1>v2 or w1_>w2_ or rlo(n,c1_,v2,w1_)>=1: continue
        ok=None; wid=((c2_-c1_)/scale[0],(w2_-w1_)/scale[1],(v2-v1)/scale[2])
        if max(wid)<=maxw:
            for Xb in X:
                x=Xb.solve(c1_,c2_,v1,v2,w1_,w2_)
                if x=='empty': ok='empty'; break
                if x and x['t']>tmin:
                    f=finecheck(x)
                    if f<-tmin/4:
                        x['fine']=f; r=V.verify_box(x,depth=2)
                        if r[0]: ok=x; break
        if ok=='empty': continue
        if ok: nd+=1; open(out,'a').write(json.dumps(ok)+'\n')
        else:
            j=int(np.argmax(wid)); ns+=1
            if j==0: m=(c1_+c2_)/2; todo+=[(c1_,m,v1,v2,w1_,w2_),(m,c2_,v1,v2,w1_,w2_)]
            elif j==1: m=(w1_+w2_)/2; todo+=[(c1_,c2_,v1,v2,w1_,m),(c1_,c2_,v1,v2,m,w2_)]
            else: m=(v1+v2)/2; todo+=[(c1_,c2_,v1,m,w1_,w2_),(c1_,c2_,m,v2,w1_,w2_)]
        if time.time()-t0>tmax_time: print('TIMEOUT open',len(todo),todo[-4:]); break
    print('range',c0,c1,w0,w1,'certificates',nd,'splits',ns,'open',len(todo),'time',round(time.time()-t0),flush=True)
def basis(pw):
    out=[]
    for i in range(1,len(pw)):
        g=gcd(abs(pw[0]),abs(pw[i])); v=[0]*len(pw); v[0]=pw[i]//g; v[i]=-pw[0]//g; out.append(v)
    return out
def solve4(n,pw,c0,wm,wt=(1,1,.3,.3),NR=70,NH=18,eps=2e-4,cl=(0,.5,1.),tj=(.84,.88,.92),c1=None):
    B_=Box(n,pw); m=B_.m; iu=B_.iu; v2=min(c0**n,wm**(1/3)); r=rlo(n,1.,v2,1.); R=Rhi(n,c0,1.,wm); P=[]
    xs=np.unique(np.concatenate([np.linspace(r,R,NR),1+np.concatenate([-np.array([.1,.06,.03,.015,.007,.003,.001]),np.linspace(0,.06,31),[.08,.1]])])); xs=xs[(xs>=r)&(xs<=R)]
    for rho in xs:
        H=min(R,(r*r+sqrt(max(0,(rho*rho-r*r)*(R*R-r*r))))/rho)
        for y in np.unique(np.concatenate([np.linspace(0,1,NH)**1.5,[.001,.003,.01]])): P.append((rho,rho+(H-rho)*y))
    P=np.array(P); cs=[1+(c0-1)*z for z in cl] if c1 is None else list(np.linspace(c1,c0,6)); pts=np.concatenate([np.c_[P,np.full(len(P),c)] for c in cs]); rho,h,c=pts.T; b=c/h; D=1-rho/h
    W=wt[0]*(rho-1)**2+wt[1]*(h-1)**2+wt[2]*D+wt[3]*(c-1); keep=W>1e-9; rho,h,c,b,D,W=[z[keep] for z in (rho,h,c,b,D,W)]; K=len(rho)
    g=np.stack([rho**q-1 for q in pw],1); dg=np.stack([q*rho**q for q in pw],1); ts=np.array([z for z in tj if z>r]); nt=len(ts)
    A=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); l=cp.Variable(4); t=cp.Variable(); kj=cp.Variable(nt,nonneg=True)
    N=basis(pw); Nn=np.array(N,float); sc=np.linalg.norm(Nn,axis=1); C=cp.Variable((m-1,m-1),symmetric=True); Ns=Nn/sc[:,None]; B=Ns.T@C@Ns; dn_=dg@Ns.T; iv_=[(i,j) for i in range(m-1) for j in range(i,m-1)]
    G2=np.stack([g[:,i]*g[:,j]*(1 if i==j else 2) for i,j in iu],1); Av=cp.hstack([A[i,j] for i,j in iu]); L=np.stack([rho**(n-1)-1,b-1,rho**(n+2)-1,rho**n-1],1)
    DN=np.stack([dn_[:,i]*dn_[:,j]*(1 if i==j else 2) for i,j in iv_],1); Cv=cp.hstack([C[i,j] for i,j in iv_]); w=1/W; Ym=rho**2/r**2-1; tau=cp.Variable(K,nonneg=True)
    cons=[((G2*w[:,None])@Av+(((b-1)*w)[:,None]*g)@d+be*((b-1)**2*w)+(L*w[:,None])@l-((b*D*w)[:,None]*dg)@e)+(np.stack([(n-1)*np.maximum(x-rho,0)/rho for x in ts],1)*w[:,None])@kj+cp.multiply(Ym,tau)<=-t,
          tau>=(DN*w[:,None])@Cv-(np.stack([(rho<x-1e-12)*1. for x in ts],1)*w[:,None])@kj,l[2]>=0,l[3]>=0,t<=1,l[1]==(n-1)*l[0]+(n+2)*l[2]+n*l[3]]
    rr_=np.linspace(r-.002,R+.002,240); cons.append(np.stack([q*rr_**q for q in pw],1)@e>=4e-3)
    E1=np.zeros((m,m)); E1[0,0]=1
    def sy(v): return cp.bmat([[(v[j] if i==0 else 0)/2+(v[i] if j==0 else 0)/2 for j in range(m)] for i in range(m)])
    Sd,Se=sy(d),sy(e)
    for k in range(2,41,2):
        la,Ek=lam(k,n),k*(k+n-2); M=A+Ek*B+la*Sd+Ek*la*Se+be*la**2*E1
        if k==2: idx=[i for i in range(m) if pw[i]!=n+2]; M=cp.bmat([[M[i,j] for j in idx] for i in idx])
        cons.append(M-eps*np.eye(M.shape[0])>>0)
    cons.append(C-1e-7*np.eye(m-1)>>0); K1=42; cm=3. if n==6 else K1*(K1+n-2)*abs(lam(K1,n))
    for sg_ in (1,-1): cons.append(A+K1*(K1+n-2)*B+cm*sg_*Se-eps*np.eye(m)>>0)
    idx=[i for i in range(m) if pw[i]!=n-1]; cons.append(cp.bmat([[A[i,j] for j in idx] for i in idx])-1e-5*np.eye(len(idx))>>0)
    cons.append(cp.norm(cp.hstack([Av,d,cp.reshape(be,(1,),order='C'),l]),'inf')<=1)
    pr=cp.Problem(cp.Maximize(t),cons)
    try: pr.solve(solver='CLARABEL')
    except Exception as ex: return None
    if t.value is None: return None
    return dict(n=n,pw=pw,near=True,t=float(t.value),A=A.value.tolist(),d=d.value.tolist(),e=e.value.tolist(),be=float(be.value),ga=0.,l=l.value.tolist(),k=np.maximum(kj.value,0).tolist(),ts=ts.tolist(),N=N,C=(C.value/np.outer(sc,sc)).tolist(),c0=c0,wm=wm,B=B.value.tolist())
wt=(1,1,.3,1.)
def strip(c1,c0,wm,n=6,bases=None,log=True):
    for pw in bases or ([n-1,n+2,-8,14],[n-1,n+2,-6,2*n],[n-1,n+2,-3,2*n]):
        x=solve4(n,pw,c0,wm,wt=wt,c1=c1,NR=50,NH=12)
        if x is None or x['t']<=0: 
            if log: print(c1,c0,wm,pw,None if x is None else 't=%.5f'%x['t'],flush=True)
            continue
        t0=time.time(); r=VN.verify_strip(copy.deepcopy(x),c1); 
        if log: print(c1,c0,wm,pw,'t=%.5f'%x['t'],r,'%.0f s'%(time.time()-t0),flush=True)
        if r[0]: x['c1']=c1; return x
    return None
def corner(n,cw=((1.0025,1.03),(1.002,1.03),(1.002,1.012))):
    for c0,wm in cw:
        for pw in ([n-1,n+2,-8,2*n+2],[n-1,n+2,-6,2*n]):
            x=solve4(n,pw,c0,wm,wt=(.3,.3,.2,3.))
            if x is None: continue
            for x0,D0 in ((.008,.0015),(.005,.001),(.003,.0006)):
                r=VN.verify_near(copy.deepcopy(x),x0,D0); print(pw,c0,wm,'t=%.5f'%x['t'],x0,D0,r,flush=True)
                if r[0]: x['x0'],x['D0']=x0,D0; return x
if __name__=='__main__':
    n,mode,out=int(sys.argv[1]),sys.argv[2],sys.argv[-1]
    if mode=='boxes': a=[float(z) for z in sys.argv[3:7]]; run(*a,out,n=n,bases=([n-1,n+2,-4],[n-1,n+2,-8,2*n+2],[n-1,n+2,-3,2*n]),tmax_time=3600)
    else:
        x=corner(n) if mode=='corner' else strip(*[float(z) for z in sys.argv[3:6]],n=n)
        if x: open(out,'w' if mode=='corner' else 'a').write(json.dumps(x)+'\n')
