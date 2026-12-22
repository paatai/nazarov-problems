# Curated by Paata Ivanisvili
# Search for multipliers with the additional terms of Lemma 1 (semidefinite programming, floating point; not part of the proof).  Extends code_blind_A2/search.py.
import sys, os, json, copy, time, warnings
import numpy as np, cvxpy as cp
from math import sqrt
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D_,'..','code_blind_A2')); sys.path.insert(0,D_)
from search import lam, T, qe, gn, rlo, Rhi
import verify3 as V3
warnings.filterwarnings('ignore')
WT=[(1,1),(-4,1),(6,1),(1,2),(-4,2),(6,2)]
def sym(v,m): return cp.bmat([[(v[j] if i==0 else 0)/2+(v[i] if j==0 else 0)/2 for j in range(m)] for i in range(m)])
def lmi(n,pw,A,B,d,e,be,ga,near,eps=1e-6,kmax=40,singular=False):
    m=len(pw); E1=np.zeros((m,m)); E1[0,0]=1; Sd,Se=sym(d,m),sym(e,m); c=[]
    for k in range(2,kmax+1,2):
        la,Ek=lam(k,n),k*(k+n-2); M=A+Ek*B+la*Sd+Ek*la*Se+(be*la**2+ga*Ek*la**2)*E1
        if k==2: ix=[i for i in range(m) if pw[i]!=n+2]; M=cp.bmat([[M[i,j] for j in ix] for i in ix])
        c.append(M-eps*np.eye(M.shape[0])>>0)
    K1=kmax+2; Ek=K1*(K1+n-2); l1=abs(lam(K1,n)); ab=cp.Variable(); c+=[ab>=be,ab>=-be]
    if n<6:
        for la in (l1,-l1): N=B+la*Se+ga*la**2*E1; c+=[N-1e-8*np.eye(m)>>0,A+Ek*N+la*Sd-ab*l1**2*E1-eps*np.eye(m)>>0]
    else:
        cm=3. if n==6 else Ek*l1; c.append(B-1e-8*np.eye(m)>>0)
        for s in (1,-1): c.append(A+Ek*B+s*cm*Se+(ga*cm*l1-ab*l1**2)*E1-1.5*eps*np.eye(m)>>0)
    ix=[i for i in range(m) if pw[i]!=n-1 and (near or pw[i]!=n+2)]
    if ix: c.append(cp.bmat([[A[i,j] for j in ix] for i in ix])-1e-6*np.eye(len(ix))>>0)
    return c
def forms(n,pw,rho,h,c,w):
    m=len(pw); b=c/h; D=1-rho/h; iu=[(i,j) for i in range(m) for j in range(i,m)]
    g=np.stack([rho**q-(w if (w is not None and q==n+2) else 1.) for q in pw],1); dg=np.stack([q*rho**q for q in pw],1); two=lambda X:np.stack([X[:,i]*X[:,j]*(1 if i==j else 2) for i,j in iu],1)
    return b,D,g,dg,two(g),two(dg),iu
def near(n,pw,c0,wm,c1=None,W=(1,1,.3,1.),NR=46,NH=11,tj=(.84,.88,.92),wt=WT,solver='CLARABEL'):
    m=len(pw); v2=min(c0**n,wm**(1/3)); r=rlo(n,1.,v2,1.); R=Rhi(n,c0,1.,wm); P=[]
    xs=np.unique(np.concatenate([np.linspace(r,R,NR),1-np.array([.1,.06,.03,.015,.007,.003,.001]),1+np.linspace(0,.06,25),[1.08,1.1]])); xs=xs[(xs>=r)&(xs<=R)]
    for x in xs:
        Hm=min(R,(r*r+sqrt(max(0,(x*x-r*r)*(R*R-r*r))))/x)
        for y in np.unique(np.concatenate([np.linspace(0,1,NH)**1.5,[.001,.003,.01]])): P.append((x,x+(Hm-x)*y))
    P=np.array(P); cs=[1,(1+c0)/2,c0] if c1 is None else list(np.linspace(c1,c0,5)); pts=np.concatenate([np.c_[P,np.full(len(P),c)] for c in cs]); rho,h,c=pts.T; Dd=1-rho/h; Wt=W[0]*(rho-1)**2+W[1]*(h-1)**2+W[2]*Dd+W[3]*(c-1); k=Wt>1e-9; rho,h,c,Wt=[z[k] for z in (rho,h,c,Wt)]; K=len(rho)
    b,D,g,dg,G2,DG,iu=forms(n,pw,rho,h,c,None); ts=np.array([z for z in tj if z>r]); A=cp.Variable((m,m),symmetric=True); B=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); l=cp.Variable(4); t=cp.Variable(); kj=cp.Variable(len(ts),nonneg=True); wj=cp.Variable(len(wt),nonneg=True); tau=cp.Variable(K,nonneg=True); q=1/Wt; Ym=rho**2/r**2-1
    Av=cp.hstack([A[i,j] for i,j in iu]); Bv=cp.hstack([B[i,j] for i,j in iu]); L=np.stack([rho**(n-1)-1,b-1,rho**(n+2)-1,rho**n-1],1)
    T0=np.stack([(n-1)*rho**(a-1.)*D**ka for a,ka in wt],1); T1=np.stack([rho**(a-1.)*(a*D**ka-ka*D**(ka-1)*(1-D)) for a,ka in wt],1); T2=np.stack([ka*rho**(a-1.)*D**(ka-1)*(1-D) for a,ka in wt],1)
    Q=lambda M:M*q[:,None]
    U=Q(G2)@Av+Q((b-1)[:,None]*g)@d+be*((b-1)**2*q)+Q(L)@l+Q(np.stack([(n-1)*np.maximum(x-rho,0)/rho for x in ts],1))@kj+Q(T0)@wj-Q((b*D)[:,None]*dg)@e+Q(T2*D[:,None])@wj+cp.multiply(Ym,tau)
    cons=[U<=-t,tau>=Q(DG)@Bv-Q(np.stack([(rho<x-1e-12)*1. for x in ts],1))@kj+Q(T1)@wj,l[2]>=0,l[3]>=0,t<=1,l[1]==(n-1)*l[0]+(n+2)*l[2]+n*l[3]]
    rr=np.linspace(r-.002,R+.002,240); cons.append(np.stack([z*rr**z for z in pw],1)@e-np.stack([ka*rr**float(a)*np.maximum(1-rr/R,0)**(ka-1) for a,ka in wt],1)@wj>=4e-3); cons.append(sum(p_*x for p_,x in zip(DGone(pw,iu),Bv))-sum(ka*wj[i] for i,(a,ka) in enumerate(wt) if ka==1)<=-1e-4)
    cons+=lmi(n,pw,A,B,d,e,be,0.,True); cons.append(cp.norm(cp.hstack([Av,d,cp.reshape(be,(1,),order='C'),l]),'inf')<=1); pr=cp.Problem(cp.Maximize(t),cons)
    try: pr.solve(solver=solver)
    except Exception: return None
    if t.value is None: return None
    x=dict(n=n,pw=pw,near=True,t=float(t.value),A=A.value.tolist(),B=B.value.tolist(),d=d.value.tolist(),e=e.value.tolist(),be=float(be.value),ga=0.,l=l.value.tolist(),k=np.maximum(kj.value,0).tolist(),ts=ts.tolist(),w=np.where(wj.value<1e-9,0,wj.value).tolist(),wt=[list(z) for z in wt],c0=c0,wm=wm)
    x['l'][2]=max(0.,x['l'][2]); x['l'][3]=max(0.,x['l'][3])
    if c1 is not None: x['c1']=c1
    return x
def near3(n,pw,c0,wm,c1=None,w1=1.,W=(.5,.5,.3,.5),NR=36,NH=10,tj=(.84,.88,.92,.95),wt=None,mm=3e-4,nbx=(.0031,.0011),a0=2e-3,bmax=1.,nc=3,kap=.15):
    """one-sided certificate with gamma<0, a free sigma>=0 (constant near the ball) and multipliers l1(c)=l1+l1'(c-1), l2(c)=l2+l2'(c-1)"""
    wt=wt or [(1,1),(-(n-2),1),(-int(1.6*n),1),(1,2),(-n,2),(1,3)]
    m=len(pw); v2=min(c0**n,wm**(1/3)); r=rlo(n,1.,v2,w1); R=Rhi(n,c0,1.,wm); P=[]; cor=c1 is None; ca=1. if cor else c1
    xs=np.unique(np.concatenate([np.linspace(r,R,NR),1-np.array([.1,.06,.03,.015,.008,.005,.003,.0015]),1+np.array([0,.0015,.003,.005,.008,.015,.02,.03,.04,.06,.08,.1])])); xs=xs[(xs>=r)&(xs<=R)]
    for x in xs:
        Hm=min(R,(r*r+sqrt(max(0,(x*x-r*r)*(R*R-r*r))))/x); Dm=1-x/Hm
        for D in np.unique(np.concatenate([Dm*np.linspace(0,1,NH)**1.5,[z for z in (.001,.003,.007) if z<Dm]])): P.append((x,x/(1-D)))
    P=np.array(P); cs=np.linspace(ca,c0,nc); pts=np.concatenate([np.c_[P,np.full(len(P),c)] for c in cs]); rho,h,c=pts.T; Dd=1-rho/h; Wt=W[0]*(rho-1)**2+W[1]*(h-1)**2+W[2]*Dd+W[3]*((c-1)**2 if cor else (c-1)*(c0-1)); k=Wt>1e-9; rho,h,c,Wt=[z[k] for z in (rho,h,c,Wt)]; K=len(rho)
    b,D,g,dg,G2,DG,iu=forms(n,pw,rho,h,c,None); ts=np.array([z for z in tj if z>r]); A=cp.Variable((m,m),symmetric=True); B=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); ga=cp.Variable(); l=cp.Variable(4); lc=cp.Variable(2); t=cp.Variable(); kj=cp.Variable(len(ts),nonneg=True); wj=cp.Variable(len(wt),nonneg=True); tau=cp.Variable(K,nonneg=True); sg=cp.Variable(K,nonneg=True); s0=cp.Variable(nonneg=True); q=1/Wt; Ym=rho**2/r**2-1
    Av=cp.hstack([A[i,j] for i,j in iu]); Bv=cp.hstack([B[i,j] for i,j in iu]); L=np.stack([rho**(n-1)-1,b-1,rho**(n+2)-1,rho**n-1],1)
    T0=np.stack([(n-1)*rho**(a-1.)*D**ka for a,ka in wt],1); T1=np.stack([rho**(a-1.)*(a*D**ka-ka*D**(ka-1)*(1-D)) for a,ka in wt],1); T2=np.stack([ka*rho**(a-1.)*D**(ka-1)*(1-D) for a,ka in wt],1); Kt=np.stack([(n-1)*np.maximum(x-rho,0)/rho for x in ts],1); Lc=L[:,:2]*(c-1)[:,None]; Q=lambda M:M*q[:,None]
    U=Q(G2)@Av+Q((b-1)[:,None]*g)@d+be*((b-1)**2*q)+Q(L)@l+Q(Lc)@lc+Q(Kt)@kj+Q(T0)@wj-cp.multiply(D*q,sg)+cp.multiply(Ym,tau)
    nb=((np.abs(rho-1)<nbx[0])&(D<nbx[1])) if cor else np.zeros(K,bool)
    Y=DG@Bv-np.stack([(rho<x-1e-12)*1. for x in ts],1)@kj+T1@wj; S=(b[:,None]*dg)@e-T2@wj; Zm=-ga*b**2; X=cp.multiply(Wt,tau)-Y-mm*nb
    cons=[U<=-t,X>=0,cp.SOC(X+Zm,cp.vstack([S-sg,X-Zm]),axis=0),ga<=-1e-3,l[2]>=0,l[3]>=0,t<=1,l[1]==(n-1)*l[0]+(n+2)*l[2]+n*l[3]]
    if cor:
        ii=np.where(nb)[0]; cons+=[sg[ii]==s0,tau[ii]==0,l[1]<=0]
        cons.append((n-1)*sum(wj[i] for i,(a,ka) in enumerate(wt) if ka==1)-l[1]-s0<=-a0)     # derivative in D at the ball
        de=1e-3; xx=np.array([1+de,1-de,1.,1.,1.,1+de,1-de]); cc=np.array([1.,1.,1+de,1-de,1.,1+de,1-de]); b_,D_,g_,dg_,G_,DG_,_=forms(n,pw,xx,xx,cc,None); L_=np.stack([xx**(n-1)-1,b_-1,xx**(n+2)-1,xx**n-1],1)
        v=(G_@Av+((b_-1)[:,None]*g_)@d+be*(b_-1)**2+L_@l+(L_[:,:2]*(cc-1)[:,None])@lc)/de**2      # second differences in (rho,c) at the ball, D=0
        Fxx=(v[0]+v[1]-2*v[4])/2; Fcc=(v[2]+v[3]-2*v[4])/2; Fxc=(v[5]+v[6]-2*v[4])/2-Fxx-Fcc; F=cp.bmat([[Fxx,Fxc/2],[Fxc/2,Fcc]]); cons.append(F+kap*np.eye(2)<<0)
    cons+=lmi(n,pw,A,B,d,e,be,ga,True); cons+=[cp.norm(cp.hstack([Av,d,l,lc/4]),'inf')<=1,cp.abs(be)<=bmax]; pr=cp.Problem(cp.Maximize(t),cons)
    try: pr.solve(solver='CLARABEL')
    except Exception: return None
    if t.value is None: return None
    x=dict(n=n,pw=pw,near=True,t=float(t.value),A=A.value.tolist(),B=B.value.tolist(),d=d.value.tolist(),e=e.value.tolist(),be=float(be.value),gam=float(ga.value),ga=0,l=l.value.tolist(),lc=lc.value.tolist(),k=np.maximum(kj.value,0).tolist(),ts=ts.tolist(),w=np.where(wj.value<1e-9,0,wj.value).tolist(),wt=[list(z) for z in wt],c0=c0,wm=wm,w1=w1)
    x['l'][2]=max(0.,x['l'][2]); x['l'][3]=max(0.,x['l'][3])
    if cor: x['sig0']=float(s0.value)
    else: x['c1']=c1
    return x
def DGone(pw,iu): return [pw[i]*pw[j]*(1 if i==j else 2) for i,j in iu]
def box(n,pw,bx,NR=28,NH=11,nt=5,wt=WT):
    c1,c2,v1,v2,w1,w2=bx; m=len(pw); r=rlo(n,c1,v2,w1); R=Rhi(n,c2,v1,w2)
    if r>=1 or R<=1: return 'empty'
    P=[]
    for z in np.linspace(0,1,NR)**1.1:
        x=r+(R-r)*z; Hm=min(R,(r*r+sqrt(max(0,(x*x-r*r)*(R*R-r*r))))/x)
        for y in np.linspace(0,1,NH)**1.3: P.append((x,x+(Hm-x)*y))
    P=np.array(P); pts=np.concatenate([np.c_[P,np.full(len(P),c),np.full(len(P),w)] for c in sorted({c1,c2}) for w in sorted({w1,w2})]); rho,h,c,w=pts.T; K=len(rho); b,D,g,dg,G2,DG,iu=forms(n,pw,rho,h,c,w); ts=r+(R-r)*np.linspace(.15,1,nt)
    A=cp.Variable((m,m),symmetric=True); B=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); ga=cp.Variable(); l=cp.Variable(4); t=cp.Variable(); mv=cp.Variable(); kj=cp.Variable(nt,nonneg=True); wj=cp.Variable(len(wt),nonneg=True)
    Av=cp.hstack([A[i,j] for i,j in iu]); Bv=cp.hstack([B[i,j] for i,j in iu]); L=np.stack([rho**(n-1)-1,b-1,rho**(n+2)-w,rho**n],1)
    T0=np.stack([(n-1)*rho**(a-1.)*D**ka for a,ka in wt],1); T1=np.stack([rho**(a-1.)*(a*D**ka-ka*D**(ka-1)*(1-D)) for a,ka in wt],1); T2=np.stack([ka*rho**(a-1.)*D**(ka-1)*(1-D) for a,ka in wt],1)
    I0=G2@Av+((b-1)[:,None]*g)@d+be*(b-1)**2+L@l+mv+np.stack([(n-1)*np.maximum(x-rho,0)/rho for x in ts],1)@kj+T0@wj; Y=DG@Bv-np.stack([(rho<x-1e-12)*1. for x in ts],1)@kj+T1@wj; S=(b[:,None]*dg)@e-T2@wj; Zm=-ga*b**2; Ym=rho**2/r**2-1; sg=cp.Variable(K,nonneg=True); ta=cp.Variable(K,nonneg=True); X=ta-Y
    cons=[I0+cp.multiply(ta,Ym)-cp.multiply(sg,D)<=-t,mv>=-l[3]*v1,mv>=-l[3]*v2,ga<=-1e-3,X>=0,cp.SOC(X+Zm,cp.vstack([S-sg,X-Zm]),axis=0)]+lmi(n,pw,A,B,d,e,be,ga,False); cons.append(cp.norm(cp.hstack([Av,d,cp.reshape(be,(1,),order='C'),l]),'inf')<=1); pr=cp.Problem(cp.Maximize(t),cons)
    try: pr.solve(solver='CLARABEL')
    except Exception: return None
    if t.value is None: return None
    return dict(n=n,pw=pw,t=float(t.value),A=A.value.tolist(),B=B.value.tolist(),d=d.value.tolist(),e=e.value.tolist(),be=float(be.value),ga=float(ga.value),l=l.value.tolist(),k=np.maximum(kj.value,0).tolist(),ts=ts.tolist(),w=np.where(wj.value<1e-9,0,wj.value).tolist(),wt=[list(z) for z in wt],box=list(bx))
