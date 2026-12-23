# Curated by Paata Ivanisvili
# Rigorous verification of certificates for n>=5, with the terms of Lemma 1 (weights w_j, pairs (a_j,kappa_j)).  Extends code_blind_A2/verify.py and verify_near.py.
#   python3 verify3.py boxes.txt corner.json strips.txt
import sys, json, time, os
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code_blind_A2'))
from ival import I, A, H, iv, powi, dn, up
import verify as V
rlo,Rhi,lam,posdef=V.rlo,V.Rhi,V.lam,V.posdef
EPS=Fr(1,10**9)
def parts(x,rho,D,c,w,on,mv=None):
    """I0, Y, S (coefficient of -s) for the certificate x; w=None: one-sided certificate"""
    n,pw=x['n'],x['pw']; m=len(pw); ir=rho.inv(); b=c*(1.-D)*ir; b1=b-1.; P={}; T=type(rho)
    def p_(q):
        if q==0: return None
        if q not in P: P[q]=rho.powi(q)
        return P[q]
    g=[p_(q)-(w if (w is not None and q==n+2) else 1.) for q in pw]; U=b1.sq()*iv(x['be'])
    for i in range(m):
        row=b1*iv(x['d'][i])
        for j in range(i,m): row=row+g[j]*iv((Fr(x['A'][i][j])/2+Fr(x['A'][j][i])/2)*(1 if i==j else 2))
        U=U+row*g[i]
    l=x['l']; U=U+(p_(n-1)-1.)*iv(l[0])+b1*iv(l[1])+(p_(n+2)-(1. if w is None else w))*iv(l[2])+((p_(n)-1.)*iv(l[3]) if mv is None else p_(n)*iv(l[3])+mv)
    if x.get('mb'):
        for q,z in zip(g[1:],x['mb']): U=U+q*iv(z)
    if x.get('lc'): U=U+(c-1.)*((p_(n-1)-1.)*iv(x['lc'][0])+b1*iv(x['lc'][1]))
    Bm=x['Bx']; Y=None
    for i in range(m):
        for j in range(i,m):
            q=pw[i]+pw[j]; co=iv(Bm[i][j]*pw[i]*pw[j]*(1 if i==j else 2)); t=p_(q)*co if q else T(co); Y=t if Y is None else Y+t
    for tj,kj,o in zip(x['ts'],x['k'],on):
        if kj==0 or o is None: continue
        k_=I(o)*iv(kj); Y=Y-T(k_); U=U+((-rho)+iv(tj))*ir*(k_*float(n-1))
    S=None
    for i in range(m): t=p_(pw[i])*(iv(x['e'][i])*float(pw[i])); S=t if S is None else S+t
    S=b*S; D1=1.-D
    for wj,(a,ka) in zip(x.get('w',[]),x.get('wt',[])):
        if wj==0: continue
        r1=p_(a-1); wv=iv(wj); Dk1=None; Dk=D                      # D^(ka-1), D^ka
        for _ in range(ka-1): Dk1=D if Dk1 is None else Dk1*D; Dk=Dk*D
        f=wv if r1 is None else r1*wv; t0=Dk*f if r1 is None else f*Dk; t1=(D1*f if r1 is None else f*D1); t1=t1 if Dk1 is None else t1*Dk1
        U=U+t0*float(n-1); Y=Y+t0*float(a)-t1*float(ka); S=S-t1*float(ka)
    return U,Y,S,b
def prep(x):
    n,pw=x['n'],x['pw']; m=len(pw); x=dict(x)
    if x.get('C') is not None:           # B=N^T C N exactly, kernel spanned by the exponents
        N=x['N']; C=[[Fr(z) for z in r] for r in x['C']]; C=[[(C[i][j]+C[j][i])/2 for j in range(m-1)] for i in range(m-1)]; x['C']=C
        x['Bx']=[[sum(N[a][i]*C[a][b]*N[b][j] for a in range(m-1) for b in range(m-1)) for j in range(m)] for i in range(m)]; assert all(sum(N[a][i]*pw[i] for i in range(m))==0 for a in range(m-1)); x['Bint']=x['Bx']
    else: x['Bx']=[[(Fr(x['B'][i][j])+Fr(x['B'][j][i]))/2 for j in range(m)] for i in range(m)]
    if x.get('near'):
        l=[Fr(z) for z in x['l']]; l[1]=(n-1)*l[0]+(n+2)*l[2]+n*l[3]; x['l']=l; assert l[2]>=0 and l[3]>=0 and all(t<1 for t in x['ts']); x['ga']=0
    assert all(k>=0 for k in x['k']) and all(z>=0 for z in x.get('w',[])) and x['ga']<=0; return x
def matrices(x,K0=40):
    if x['n']>=6 and x.get('near') and x.get('C') is None: x=dict(x); x['near_']=1
    y=dict(x); 
    if x.get('near') and x.get('C') is None and x['n']>=6: y['C']=[[z for z in r] for r in x['Bx']]; y['Bint']=x['Bx']
    return V.matrices(y,K0)
def sigma(x,rho,D,c,w,r):            # numerical choice of sigma (any value >=0 is allowed)
    n=x['n']; pw=np.array(x['pw'],float); b=c*(1-D)/rho; dg=np.stack([q*rho**q for q in pw],-1); S=b*(dg@np.array(x['e'],float)); Bm=np.array([[float(z) for z in r_] for r_ in x['Bx']]); Y=np.einsum('...i,ij,...j->...',dg,Bm,dg)-((rho[:,None]<np.array(x['ts']))*np.array(x['k'])).sum(-1)
    for wj,(a,ka) in zip(x.get('w',[]),x.get('wt',[])): t=wj*rho**(a-1.); Y=Y+t*(a*D**ka-ka*D**(ka-1)*(1-D)); S=S-t*ka*D**(ka-1)*(1-D)
    Zm=-x['ga']*b**2; Ym=np.maximum(rho**2/float(r)**2-1,1e-12); best=np.full(rho.shape,1e99); arg=0*rho
    for sg in (S+2*Zm*D/np.maximum(Ym,.003),S+np.sqrt(np.maximum(-Y,0)*4*Zm),0*S,S):
        sg=np.clip(sg,0,x.get('smax',np.inf)); v=-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*Zm)); k=v<best; best=np.where(k,v,best); arg=np.where(k,sg,arg)
    return arg
TH=400.
def sigth(x,rho,D,c,w,r,R):          # numerical choice of sigma, theta2 (any values >=0 are allowed)
    n=x['n']; pw=np.array(x['pw'],float); b=c*(1-D)/rho; dg=np.stack([q*rho**q for q in pw],-1); S=b*(dg@np.array(x['e'],float)); Bm=np.array([[float(z) for z in r_] for r_ in x['Bx']]); Y=np.einsum('...i,ij,...j->...',dg,Bm,dg)-((rho[:,None]<np.array(x['ts']))*np.array(x['k'])).sum(-1)
    for wj,(a,ka) in zip(x.get('w',[]),x.get('wt',[])): t=wj*rho**(a-1.); Y=Y+t*(a*D**ka-ka*D**(ka-1)*(1-D)); S=S-t*ka*D**(ka-1)*(1-D)
    Zm=-float(x['ga'])*b**2; Ym=np.maximum(rho**2/float(r)**2-1,1e-12); B2=np.maximum((float(R)*(1-D)/rho)**2-1,1e-9); best=np.full(rho.shape,1e99); as_=0*rho; at=0*rho; N=np.maximum(-Y,0); sm=x.get('smax',np.inf); tm=x.get('TH',TH)
    sc=np.clip(S,0,sm); Yf=np.maximum(Ym,.003)
    for f in (1.,.9,.7):
        for th in (0*Zm,D**2*N*f/B2**2-Zm,np.abs(S-sc)*np.sqrt(Ym/B2)/2-Zm,(S-sc)**2/(4*np.maximum(N*f,1e-12))-Zm):
            t=np.clip(th,0,tm); z=Zm+t
            for sg in (S+2*z*D/Yf,S+2*np.sqrt(N*f*z)):
                sg=np.clip(sg,0,sm); u=t*B2-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*z)); k=u<best; best=np.where(k,u,best); as_=np.where(k,sg,as_); at=np.where(k,t,at)
    return as_,at
def split(Z,a):
    m_=(Z[:,2*a]+Z[:,2*a+1])/2; P_,Q_=Z.copy(),Z.copy(); P_[:,2*a+1]=m_; Q_[:,2*a]=m_; return np.concatenate([P_,Q_])
def grid(r,R,ts,nr,nD,extra=(),extraD=()):
    rf,Rf=float(dn(float(r))),float(up(float(R))); br=np.unique(np.concatenate([np.linspace(rf,Rf,nr+1),rf+(Rf-rf)*2.**-np.arange(5,24),[t for t in ts if rf<t<Rf],list(extra)])); bD=np.unique(np.concatenate([np.linspace(0,float(up(1-rf/Rf)),nD+1),list(extraD)]))
    a,b=np.meshgrid(np.arange(len(br)-1),np.arange(len(bD)-1),indexing='ij'); a,b=a.ravel(),b.ravel(); return np.stack([br[a],br[a+1],bD[b],bD[b+1]],1),rf,Rf
def outside(X,r2,RR,Rf):
    p1,p2,D1=I(X[:,0]),I(X[:,1]),I(X[:,2]); h1=p1/(1.-D1); z=h1*p1-r2; q=(p2.sq()-r2)*RR; return (h1.lo>Rf)|((z.lo>0)&(z.sq().lo>q.hi))
def refine(X,c_,bad): k0,k1=c_[0][bad]>.5*c_[1][bad],c_[1][bad]>.5*c_[0][bad]; X=X[bad]; return np.concatenate([split(X[k0&~k1],0),split(X[k1&~k0],1),split(split(X[k0&k1],0),1),split(X[~k0&~k1],0)])
mg=lambda G,k,n:up(np.maximum(np.abs(G.d[k].lo),np.abs(G.d[k].hi))) if k in G.d else np.zeros(n)
def cells(x,c1,c2,v1,v2,w1,w2,maxcells=60000,stat=None,slab=None):
    n=x['n']; r,R=slab[:2] if slab else (rlo(n,c1,v2,w1),Rhi(n,c2,v1,w2))
    if r>=1: return True
    l3=Fr(x['l'][3]); mv=iv(max(-l3*v1,-l3*v2)+(slab[2] if slab else 0)); ts=x['ts']; X,rf,Rf=grid(r,R,ts,28,12); r2=iv(r*r); RR=iv(R*R)-r2; ym=iv(1/(r*r)); tot=0
    cI,wI=I(iv(c1).lo,iv(c2).hi),I(iv(w1).lo,iv(w2).hi); cm,wm=float(c1+c2)/2,float(w1+w2)/2; cr,wr=float(up(max(cm-cI.lo,cI.hi-cm))),float(up(max(wm-wI.lo,wI.hi-wm))); fac=iv(-4*Fr(x['ga']))
    t2=bool(x.get('th2')); R2=iv(R*R)
    def U(rho,D,c,w,sg,on):
        i0,Y,S,b=parts(x,rho,D,c,w,on,mv)
        if t2:       # theta2>=0: |gamma|b^2 is replaced by |gamma|b^2+theta2 and theta2(R^2/h^2-1) is added, because |grad log h|^2<=R^2/h^2-1
            sg,th=sg; q=S-I(sg); Y=Y+q.sq()*((b.sq()*fac+I(4*th)).inv()); return i0-D*I(sg)+(((1.-D)*rho.inv()).sq()*R2-1.)*I(th)+(rho.sq()*ym-1.)*Y.pos()
        q=S-I(sg); Y=Y+q.sq()*((b.sq()*fac).inv()); return i0-D*I(sg)+(rho.sq()*ym-1.)*Y.pos()
    for dep in range(32):
        X=X[~outside(X,r2,RR,Rf)]
        if len(X)==0: break
        N=len(X); tot+=N; one=np.ones(N); m0,m1=(X[:,0]+X[:,1])/2,(X[:,2]+X[:,3])/2; rad=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),up(np.maximum(m1-X[:,2],X[:,3]-m1))]; sg=sigth(x,m0,m1,cm,wm,r,R) if t2 else sigma(x,m0,m1,cm,wm,r); on=[(X[:,1]<=t)*1. for t in ts]
        val=U(A(I(m0)),A(I(m1)),A(I(cm*one)),A(I(wm*one)),sg,on).v; G=U(A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),A(wI,{3:iv(1.)}),sg,on)
        c_=[up(mg(G,0,N)*rad[0]),up(mg(G,1,N)*rad[1]),up(mg(G,2,N)*cr),up(mg(G,3,N)*wr)]; bound=np.minimum(up(up(up(up(val.hi+c_[0])+c_[1])+c_[2])+c_[3]),G.v.hi); bad=~(bound<0)
        if not bad.any(): X=X[:0]; break
        X=refine(X,c_,bad)
        if len(X)>maxcells: return False
    if stat is not None: stat.append(tot)
    return len(X)==0
def verify_box(x,depth=4,stat=None):
    x=prep(x); ok,msg=matrices(x)
    if not ok: return False,msg
    c1,c2,v1,v2,w1,w2=[Fr(z) for z in x['box']]; todo=[(c1-EPS,c2+EPS,w1-EPS,w2+EPS,0)]; v1-=EPS; v2+=EPS
    while todo:
        a,b,s,t,k=todo.pop()
        if cells(x,a,b,v1,v2,s,t,stat=stat,maxcells=60000 if k<depth else 400000): continue
        if k>=depth: return False,'U at c in [%.5f,%.5f], w in [%.5f,%.5f]'%(a,b,s,t)
        if k%2==0: m=(a+b)/2; todo+=[(a,m,s,t,k+1),(m,b,s,t,k+1)]
        else: m=(s+t)/2; todo+=[(a,b,s,m,k+1),(a,b,m,t,k+1)]
    return True,'ok'
def slabdata(x):
    """slab: c1<=c<=c2, v1<=v0<=v2, o1<=w0/v0^3<=o2.  r increases in c,v0,w0/v0^3, and so does R"""
    n=x['n']; c1,c2,v1,v2,o1,o2=[Fr(z) for z in x['slab']]; c1-=EPS; c2+=EPS; v1-=EPS; v2+=EPS; o1-=EPS; o2+=EPS; wl,wu,wb=o1*v1**3,o2*v2**3,Fr(x['wbar']); l2=Fr(x['l'][2]); assert 2*V.qstar(n)[0]*c1>=v2       # q>=1/2 in the whole slab
    return c1,c2,v1,v2,rlo(n,c1,v1,wl),Rhi(n,c2,v2,wu),max(l2*(wb-wl),l2*(wb-wu)),wb
def verify_slab(x,depth=3,stat=None):
    x=prep_slab(x); ok,msg=matrices(x)
    if not ok: return False,msg
    x['ga']=x['gam']; c1,c2,v1,v2,r,R,cw,wb=slabdata(x); todo=[(c1,c2,0)]
    while todo:
        a,b,k=todo.pop()
        if cells(x,a,b,v1,v2,wb,wb,stat=stat,maxcells=60000 if k<depth else 400000,slab=(r,R,cw)): continue
        if k>=depth: return False,'U at c in [%.5f,%.5f]'%(a,b)
        m=(a+b)/2; todo+=[(a,m,k+1),(m,b,k+1)]
    return True,'ok'
def prep_slab(x):
    n,m=x['n'],len(x['pw']); x=dict(x); x['Bx']=[[(Fr(x['B'][i][j])+Fr(x['B'][j][i]))/2 for j in range(m)] for i in range(m)]; assert all(k>=0 for k in x['k']) and all(z>=0 for z in x.get('w',[])) and x['gam']<0; x['ga']=x['gam']; return x
def cells_ad(x,c1,c2,v1,v2,slab,maxtot=600000,stat=None):
    """as cells() for bands (theta2 allowed), but the interval of c is halved only for those cells whose bound is dominated by the variation in c"""
    r,R=slab[:2]
    if r>=1: return True
    l3=Fr(x['l'][3]); mv=iv(max(-l3*v1,-l3*v2)+slab[2]); ts=x['ts']; X,rf,Rf=grid(r,R,ts,28,12); r2=iv(r*r); RR=iv(R*R)-r2; ym=iv(1/(r*r)); R2=iv(R*R); fac=iv(-4*Fr(x['ga'])); w0=iv(1.); tot=0; todo=[(c1,c2,X,0)]
    def U(rho,D,c,sg,th,on):
        i0,Y,S,b=parts(x,rho,D,c,w0,on,mv); q=S-I(sg); Y=Y+q.sq()*((b.sq()*fac+I(4*th)).inv()); return i0-D*I(sg)+(((1.-D)*rho.inv()).sq()*R2-1.)*I(th)+(rho.sq()*ym-1.)*Y.pos()
    while todo:
        ca,cb,X,k=todo.pop(); cI=I(iv(ca).lo,iv(cb).hi); cm=float(ca+cb)/2; cr=float(up(max(cm-cI.lo,cI.hi-cm))); late_=[]
        for dep in range(40):
            X=X[~outside(X,r2,RR,Rf)]; N=len(X)
            if N==0: break
            tot+=N
            if tot>maxtot: return False
            m0,m1=(X[:,0]+X[:,1])/2,(X[:,2]+X[:,3])/2; rad=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),up(np.maximum(m1-X[:,2],X[:,3]-m1))]; sg,th=sigth(x,m0,m1,cm,1.,r,R); assert np.all(sg>=0) and np.all(th>=0); on=[(X[:,1]<=t)*1. for t in ts]
            val=U(A(I(m0)),A(I(m1)),A(I(cm*np.ones(N))),sg,th,on).v; G=U(A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),sg,th,on)
            c_=[up(mg(G,0,N)*rad[0]),up(mg(G,1,N)*rad[1]),up(mg(G,2,N)*cr)]; bound=np.minimum(up(up(up(val.hi+c_[0])+c_[1])+c_[2]),G.v.hi); bad=~(bound<0); late=bad&(c_[2]>.6*(c_[0]+c_[1]+c_[2]))
            if late.any(): late_.append(X[late])
            rest_=bad&~late
            if not rest_.any(): X=X[:0]; break
            X=refine(X,c_,rest_)
        if len(X): return False
        if late_:
            if k>=16: return False
            m=(ca+cb)/2; Q=np.concatenate(late_); todo+=[(ca,m,Q,k+1),(m,cb,Q,k+1)]
    if stat is not None: stat.append(tot)
    return True
def verify_band(x,depth=3,stat=None,big=400000):
    """band: c1<=c<=c2 and all v0>=1, w0>=wl for which r(c,v0,w0)>=r and R(c,v0,w0)<=R.  g_i=rho^q_i-1; extra terms mb.g+m0 (indices 2..m) with the bordered matrix [A',mb/2;mb/2,m0]>0 for k=0; l3,l4>=0"""
    n,m=x['n'],len(x['pw']); x=prep_slab(x); assert x['pw'][0]==n-1 and x['l'][2]>=0 and x['l'][3]>=0 and x['wl']>=1; ok,msg=matrices(x)
    if not ok: return False,msg
    Am=[[(Fr(x['A'][i][j])+Fr(x['A'][j][i]))/2 for j in range(1,m)] for i in range(1,m)]; mb=[Fr(z) for z in x['mb']]; m0=Fr(x['m0'])
    if not posdef([Am[i]+[mb[i]/2] for i in range(m-1)]+[[z/2 for z in mb]+[m0]]): return False,'bordered matrix'
    x['ga']=x['gam']; c1,c2,r,R=[Fr(z) for z in x['band']]; c1-=EPS; c2+=EPS; cw=m0+Fr(x['l'][2])*(1-Fr(x['wl']))      # l3(rho^(n+2)-wl)=l3(rho^(n+2)-1)+l3(1-wl); l4(rho^n-1): v1=v2=1
    return (True,'ok') if cells_ad(x,c1,c2,Fr(1),Fr(1),(r,R,cw),maxtot=big,stat=stat) else (False,'U')
# ---- one-sided certificates
def Un(x,rho,D,c,on,ym,smooth=0):       # U=I0-S D+Ym*(Y)_+ ;  smooth=1: Y>=0 is known, smooth=-1: Y<0 is known
    i0,Y,S,b=parts(x,rho,D,c,None,on); u=i0-S*D
    if smooth!=-1: u=u+(rho.sq()*ym-1.)*(Y if smooth==1 else Y.pos())
    return u,S,Y
def rest(x,r,R,ca,cb,x0,D0,maxcells=600000):
    ts=x['ts']; cI=I(ca,cb); X,rf,Rf=grid(r,R,ts,60,30,[1-x0,1+x0] if x0>0 else [1.],[D0] if D0>0 else []); r2=iv(r*r); RR=iv(R*R)-r2; ym=iv(1/(r*r)); tot=0
    for dep in range(32):
        out=outside(X,r2,RR,Rf)
        if x0>0: out=out|((X[:,0]>=1-x0)&(X[:,1]<=1+x0)&(X[:,3]<=D0))
        X=X[~out]; N=len(X)
        if N==0: break
        tot+=N; on=[(X[:,1]<=t)*1. for t in ts]; G,S,_=Un(x,A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),on,ym); z0=np.zeros(N)
        md=(G.d[1].hi+z0)<0; mc=(G.d[2].hi+z0)<0; m0=(X[:,0]+X[:,1])/2; m1=np.where(md,X[:,2],(X[:,2]+X[:,3])/2); m2=np.where(mc,ca,(ca+cb)/2)
        rad=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),np.where(md,0,up(np.maximum(m1-X[:,2],X[:,3]-m1))),np.where(mc,0,up(np.maximum(m2-cI.lo,cI.hi-m2)))]; val=Un(x,A(I(m0)),A(I(m1)),A(I(m2)),on,ym)[0].v.hi
        c_=[up(mg(G,k,N)*rad[k]) for k in range(3)]; bound=np.minimum(up(up(up(val+c_[0])+c_[1])+c_[2]),G.v.hi); bad=~(bound<0)
        if not bad.any(): X=X[:0]; break
        X=refine(X,c_,bad)
        if len(X)>maxcells: return False,'too many cells, e.g. '+str(X[0])
    return len(X)==0,('cells %d'%tot if len(X)==0 else 'open cells %d, e.g. %s'%(len(X),X[0]))
def spos(x,r,R):
    """S>0 on the domain: S=(1-D)(c P(rho)/rho-sum w_j ka_j rho^(a_j-1) D^(ka_j-1)), P=sum e_i q_i rho^q_i, c>=1, 0<=D<=1-rho/R"""
    e=np.linspace(float(dn(float(r))),float(up(float(R))),6001); rh=I(e[:-1],e[1:]); s=None
    for q,z in zip(x['pw'],x['e']): t=powi(rh,q)*iv(z)*float(q); s=t if s is None else s+t
    for wj,(a,ka) in zip(x.get('w',[]),x.get('wt',[])):
        if wj==0: continue
        t=(powi(rh,a) if a else I(np.ones(6000)))*iv(wj)*float(ka); d=(1.-rh/iv(R)).pos()
        for _ in range(ka-1): t=t*I(0*d.hi,d.hi)
        s=s-t
    return bool(np.all(s.lo>0))
def dims(x):
    n=x['n']; c0,wm=Fr(x['c0'])+EPS,Fr(x['wm'])+EPS; v2=min(c0**n,Fr(float(up(float(wm)**(1/3))))+EPS); assert v2**3>=wm or v2==c0**n; w1=Fr(x.get('w1',1)); w1=w1-EPS if w1>1 else w1; cl=Fr(x['c1'])-EPS if 'c1' in x else Fr(1); return rlo(n,cl,v2,w1),Rhi(n,c0,Fr(1),wm),float(up(float(c0)))      # r increases in c
def verify_strip(x,frac=.02):
    x=prep(x); ok,msg=matrices(x)
    if not ok: return False,msg
    r,R,end=dims(x)
    if not spos(x,r,R): return False,'S'
    a=float(Fr(x['c1'])-EPS); k=tot=0
    while a<end:
        st=frac*(a-1)
        while True:
            b=min(end,a+st); ok,msg=rest(x,r,R,a,b,0,0,maxcells=60000)
            if ok: break
            st/=2
            if st<1e-4*(a-1): return False,'c near %.6f: %s'%(a,msg)
        a=b; k+=1; tot+=int(msg.split()[1])
    return True,'c-intervals %d, cells %d'%(k,tot)
def verify_corner(x,x0,D0):
    x=prep(x); ok,msg=matrices(x)
    if not ok: return False,msg
    r,R,ce=dims(x)
    if not spos(x,r,R): return False,'S'
    ts=x['ts']; ym=iv(1/(r*r)); smooth=1 if x.get('C') is not None else -1; assert not(smooth==1 and any(x.get('w',[]))) and max(list(ts)+[0])<1-x0
    n0=(1200,6,3); er,eD,ec=np.linspace(1-x0,1+x0,n0[0]+1),np.linspace(0,D0,n0[1]+1),np.linspace(1.,ce,n0[2]+1); ia,ib,ic=[z.ravel() for z in np.meshgrid(*[np.arange(k) for k in n0],indexing='ij')]; on=[None]*len(ts)
    G,S,Y=Un(x,H(I(er[ia],er[ia+1]),{0:iv(1.)}),H(I(eD[ib],eD[ib+1]),{1:iv(1.)}),H(I(ec[ic],ec[ic+1]),{2:iv(1.)}),on,ym,smooth); g0=Un(x,H(I(1.),{0:iv(1.)}),H(I(0.),{1:iv(1.)}),H(I(1.),{2:iv(1.)}),on,ym,smooth)[0]
    if smooth==-1 and not np.all(Y.v.hi<0): return False,'Y near the ball %.2e'%Y.v.hi.max()
    # U(1,0,1)=0 and U_rho(1,0,1)=0 hold exactly: all terms are at least quadratic except l and the terms with D (l2 was chosen in prep)
    assert g0.v.lo<=0<=g0.v.hi and g0.g[0].lo<=0<=g0.g[0].hi
    ab=lambda k:float(np.max(np.maximum(np.abs(G.h[k].lo),np.abs(G.h[k].hi)))) if k in G.h else 0.; Hxx=float(np.max(G.h[(0,0)].hi)); a=-float(g0.g[1].hi); l2=float(g0.g[2].hi); eta=float(up(ce-1)); S1,S2,S3,S4,S5=ab((0,2)),ab((0,1)),ab((1,1)),ab((1,2)),max(0.,float(np.max(G.h[(2,2)].hi)))
    if not(Hxx<0 and a>0 and l2<0): return False,'signs Hxx %.3f a %.4f l2 %.4f'%(Hxx,a,l2)
    good=False
    for f in np.linspace(.05,.94,60):
        th1,th2=-Hxx*f,-Hxx*(.99-f); q1=l2+(S1*S1*eta/th1+S5*eta+S4*D0)/2; q2=-a+(S2*S2*D0/th2+S3*D0+S4*eta)/2
        if q1<-1e-6 and q2<-1e-6: good=True; break
    if not good: return False,'Taylor: Hxx %.3f a %.4f l2 %.4f S %s'%(Hxx,a,l2,np.round([S1,S2,S3,S4,S5],2))
    ok,msg=rest(x,r,R,1.,ce,x0,D0); return ok,msg+', r %.4f R %.4f'%(float(r),float(R))
# ---- one-sided certificates with gamma<0 (sigma>=0 is free; no sign condition on S)
def Ug(x,rho,D,c,sg,on,ym,fac):
    i0,Y,S,b=parts(x,rho,D,c,None,on); q=S-I(sg); Y=Y+q.sq()*((b.sq()*fac).inv()); return i0-D*I(sg)+(rho.sq()*ym-1.)*Y.pos()
def restg(x,r,R,ca,cb,x0,D0,maxcells=600000):
    ts=x['ts']; cI=I(ca,cb); X,rf,Rf=grid(r,R,ts,60,30,[1-x0,1+x0] if x0>0 else [1.],[D0] if D0>0 else []); r2=iv(r*r); RR=iv(R*R)-r2; ym=iv(1/(r*r)); fac=iv(-4*x['gaF']); tot=0
    for dep in range(32):
        out=outside(X,r2,RR,Rf)
        if x0>0: out=out|((X[:,0]>=1-x0)&(X[:,1]<=1+x0)&(X[:,3]<=D0))
        X=X[~out]; N=len(X)
        if N==0: break
        tot+=N; on=[(X[:,1]<=t)*1. for t in ts]; sg=sigma(x,(X[:,0]+X[:,1])/2,(X[:,2]+X[:,3])/2,(ca+cb)/2,1.,r); G=Ug(x,A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),sg,on,ym,fac); z0=np.zeros(N)
        md=(G.d[1].hi+z0)<0; mc=(G.d[2].hi+z0)<0; m0=(X[:,0]+X[:,1])/2; m1=np.where(md,X[:,2],(X[:,2]+X[:,3])/2); m2=np.where(mc,ca,(ca+cb)/2)
        rad=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),np.where(md,0,up(np.maximum(m1-X[:,2],X[:,3]-m1))),np.where(mc,0,up(np.maximum(m2-cI.lo,cI.hi-m2)))]; val=Ug(x,A(I(m0)),A(I(m1)),A(I(m2)),sg,on,ym,fac).v.hi
        c_=[up(mg(G,k,N)*rad[k]) for k in range(3)]; bound=np.minimum(up(up(up(val+c_[0])+c_[1])+c_[2]),G.v.hi); bad=~(bound<0)
        if not bad.any(): X=X[:0]; break
        hw=[up(np.maximum(m0-X[:,0],X[:,1]-m0)),up((X[:,3]-X[:,2])/2)]; X=refine(X,[mg(G,k,N)*hw[k] for k in range(2)],bad)       # split without the monotonicity
        if len(X)>maxcells: return False,'too many cells, e.g. '+str(X[0])
    return len(X)==0,('cells %d'%tot if len(X)==0 else 'open cells %d, e.g. %s'%(len(X),X[0]))
def prepg(x):
    x=prep(x); x['ga']=x['gam']; x['gaF']=Fr(x['gam']); assert x['gaF']<0; ok,msg=matrices(x); return x,ok,msg
def verify_stripg(x,frac=.05):
    x,ok,msg=prepg(x)
    if not ok: return False,msg
    r,R,end=dims(x); a=float(Fr(x['c1'])-EPS); k=tot=0
    while a<end:
        st=frac*(a-1)
        while True:
            b=min(end,a+st); ok,msg=restg(x,r,R,a,b,0,0,maxcells=60000)
            if ok: break
            st/=2
            if st<1e-3*(a-1): return False,'c near %.6f: %s'%(a,msg)
        a=b; k+=1; tot+=int(msg.split()[1])
    return True,'c-intervals %d, cells %d'%(k,tot)
def verify_cornerg(x,x0,D0,s0,n0=(800,4,4)):
    """box N={|rho-1|<=x0, D<=D0, 1<=c<=c0}: sigma=s0 is constant and Y+(S-s0)^2/(4|gamma|b^2)<0, hence U=I0-s0 D there; U and U_rho vanish at (1,0,1), U_D=-a<0, U_c<=0,
    and H-diag(0,2a/D0,0) is negative definite for every matrix H of the interval Hessian of every cell; so U<=-aD+(a/D0)D^2<=0 with equality only at (1,0,1). Outside of N: U<0 by restg."""
    x,ok,msg=prepg(x)
    if not ok: return False,msg
    r,R,ce=dims(x); ts=x['ts']; ym=iv(1/(r*r)); fac=iv(-4*x['gaF']); assert max(list(ts)+[0])<1-x0 and s0>=0
    er,eD,ec=np.linspace(1-x0,1+x0,n0[0]+1),np.linspace(0,D0,n0[1]+1),np.linspace(1.,ce,n0[2]+1); ia,ib,ic=[z.ravel() for z in np.meshgrid(*[np.arange(k) for k in n0],indexing='ij')]; on=[None]*len(ts)
    def f(p,D,c): i0,Y,S,b=parts(x,p,D,c,None,on); q=S-iv(s0); return i0-D*iv(s0),Y+q.sq()*((b.sq()*fac).inv())
    G,Y=f(H(I(er[ia],er[ia+1]),{0:iv(1.)}),H(I(eD[ib],eD[ib+1]),{1:iv(1.)}),H(I(ec[ic],ec[ic+1]),{2:iv(1.)})); g0=f(H(I(1.),{0:iv(1.)}),H(I(0.),{1:iv(1.)}),H(I(1.),{2:iv(1.)}))[0]
    md=[(er[ia]+er[ia+1])/2,(eD[ib]+eD[ib+1])/2,(ec[ic]+ec[ic+1])/2]; hw=[np.diff(er).max(),np.diff(eD).max(),np.diff(ec).max()]; Ym=f(A(I(md[0])),A(I(md[1])),A(I(md[2])))[1].v.hi     # mean value form
    for k in range(3): Ym=up(Ym+up(up(np.maximum(np.abs(Y.g[k].lo),np.abs(Y.g[k].hi)))*float(up(.51*hw[k]))))
    if not np.all(np.minimum(Ym,Y.v.hi)<0): return False,'Y near the ball %.2e'%Ym.max()
    # U(1,0,1)=0 and U_rho(1,0,1)=0 hold exactly (all terms are at least quadratic except l and the terms with D; l2 was chosen in prep); U_c(1,0,1)=l2<=0
    assert g0.v.lo<=0<=g0.v.hi and g0.g[0].lo<=0<=g0.g[0].hi
    a=-float(g0.g[1].hi)
    if not(a>0 and x['l'][1]<=0): return False,'signs a %.5f l2 %.5f'%(a,float(x['l'][1]))
    N=len(ia); h=lambda k:-(I(G.h[k].lo+np.zeros(N),G.h[k].hi+np.zeros(N)) if k in G.h else I(np.zeros(N))); m00,m11,m22,m01,m02,m12=h((0,0)),h((1,1))+iv(2*Fr(a)/Fr(D0)),h((2,2)),h((0,1)),h((0,2)),h((1,2))
    d2=m00*m22-m02.sq(); d3=m11*d2-(m01*(m01*m22-m02*m12)+m12*(m00*m12-m01*m02))       # leading minors in the order rho, c, D
    if not(np.all(m00.lo>0) and np.all(d2.lo>0) and np.all(d3.lo>0)): return False,'Hessian: %.3f %.3f %.3f a %.5f, H %s'%(m00.lo.min(),d2.lo.min(),d3.lo.min(),a,[round(float(z.lo.min()),2) for z in (m00,m22,m02,m01,m12)])
    p,k,tot,st=1.,0,0,max(1e-4,(ce-1)/12)
    while p<ce:
        while True:
            q=min(ce,p+st); ok,msg=restg(x,r,R,p,q,x0,D0,maxcells=60000)
            if ok: break
            st/=2
            if st<2e-6: return False,'c near %.6f: %s'%(p,msg)
        p=q; k+=1; tot+=int(msg.split()[1]); st*=1.5
    return True,'c-intervals %d, cells %d, r %.4f R %.4f'%(k,tot,float(r),float(R))
def _one(x): s=[]; r=verify_box(x,stat=s); return r[0],r[1],sum(s)
if __name__=='__main__':
    from multiprocessing import Pool
    t0=time.time(); x=json.loads(open(sys.argv[2]).read()); print('n =',x['n'],'corner 1<=c<=%s, w0<=%s:'%(x['c0'],x['wm']),verify_corner(x,x['x0'],x['D0']),flush=True)
    for z in open(sys.argv[3]): x=json.loads(z); print('strip %s<=c<=%s, w0<=%s:'%(x['c1'],x['c0'],x['wm']),verify_strip(x),flush=True)
    L=[json.loads(z) for z in open(sys.argv[1])]
    with Pool(2) as p: res=p.map(_one,L,chunksize=1)
    print('boxes',len(L),'verified',sum(r[0] for r in res),'cells',sum(r[2] for r in res),'time %.0f s'%(time.time()-t0)); print('failures',[(L[i]['box'],r[1]) for i,r in enumerate(res) if not r[0]][:10])
