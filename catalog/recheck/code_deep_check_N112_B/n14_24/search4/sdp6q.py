# Curated by Paata Ivanisvili
# sdp6.py with the solver pdip.so instead of the library solver and with the finer sampling of sdp6n.py next to x=1
# Search SDP, version 4 (floating point, heuristic).
# Cell: [c0,c1], r<=min rho, R>=max h, covariance position: (A,E g)=c*(a,b), (a,b) in the convex hull of the points VP; balanced position: A in [c*a1,c*a2].
# pointwise vector (1,d,t,[Y],v_1..): v=M_xi z-1 or M_xi f-1. Smooth global functions psi,b,y0 are sums of powers of x; multipliers are piecewise affine (scaled by powers of 1+f).
import sys;
import numpy as np, scipy.sparse as sp, clarabel, time
from geo import *
from marg2 import lines,llines
R2=np.sqrt(2.0)
def tri(k): return [(i,j) for j in range(k) for i in range(j+1)]
_m={}
def multipliers(n,L=600):
    if (n,L) in _m: return _m[(n,L)]
    out={0:(1.0,0.0)}; r=1.0; l=0
    while l<L: r*=-(l+1)/(l+n-1); l+=2; out[l]=(r,l*(l+n-2))
    _m[(n,L)]=out; return out
_g={}
def gegen(n,l,t):
    key=(n,l,t)
    if key in _g: return _g[key]
    a,b=1.0,t
    if l==0: b=1.0
    else:
        for k in range(1,l): a,b=b,((2*k+n-2)*t*b-k*a)/(k+n-2)
    _g[key]=b; return b
LS=[2,4,6,8,10,12,14,16,18,20,24,28,34,42,54,70,100,160,300,600]
class Cell:
    def __init__(s,n,c0,c1,r,R,VP=None,cov=True,a1=None,a2=None):
        s.n,s.c0,s.c1,s.r,s.R,s.cov=n,c0,c1,r,R,cov
        if cov:
            s.VP=np.array(VP); s.lg=c0*s.VP[:,1].min(); s.hg=c1*s.VP[:,1].max(); s.lA=c0*s.VP[:,0].min(); s.hA=c1*s.VP[:,0].max()
        else: s.a1,s.a2=a1,a2; s.lg=1.0; s.hg=None
def box_cell(n,C1,C2,u,v,c0,c1):
    B=Cell(n,c0,c1,u*L0(C1,n),v*H0(C2,n),VP=[(1/C,s*s/C) for C in (C1,C2) for s in (u,v)]); B.C1,B.C2,B.u,B.v=C1,C2,u,v; return B
def lowf(x,r,th,m):
    rho=1/x; t1=np.arccos(np.minimum(r/rho,1.0)); return (r/np.cos(np.maximum(t1-th,0)))**m
class Prob: pass
def fgrid(B,N=2500):
    a,b=1/B.R,1/B.r; return np.unique(np.r_[np.exp(np.linspace(np.log(a),np.log(b),N)),b*(1-np.logspace(-6,-1.5,60)),a*(1+np.logspace(-6,-2,15))])
def lamk(n,k,l):
    i=l//2
    if i>k: return 0.0
    p=1.0
    for q in range(i): p*=(2*k-2*q)/(n+2*k+2*q)
    return p
def solve(B,ex=None,dk=(),dlines=None,muc=True,linbox=False,s_z=.03,s_T=.2,lowT=False,llin=None,near=None,G=16,vz=(.5,),vf=(.75,.95),tp=(),px=None,pb=(1,0,-1),cx=True,T1on=True,mult=('eta','lam','gam','mu','beta','beta2','beta3'),verbose=False,tol=1e-6,maxit=80,ls=LS,near_w=1.0,s_t=3.0,s_Y=0.7,s_d=0.04,s_v=0.3,mid=True,xg=None,extra_x=None,J=True):
    n=B.n; m=n-1; ex=list(ex or [n-1,n+2,n//2]); ke=len(ex); ex=ex+[n+2*q for q in dk]; k=len(ex); r,R=B.r,B.R; c0,c1=B.c0,B.c1; cs=(c0,c1) if c1>c0 else (c0,); nc=len(cs)
    px=px if px is not None else [n-1,n+2,n//2,n//4,1,-1,-2]
    gc=(B.lg+B.hg)/2 if B.cov else 1.0; dg=(B.hg-B.lg)/2 if B.cov else None
    P=Prob(); cen=np.array([1.0,gc]+[1.0]*(ke-2)+[1.15*gc*(gc/((B.lA+B.hA)/2))**(q-1) for q in dk]); big=abs(R**(n-1)-1)
    sc=np.array([1.0]+[max(1.0,abs(R**a-c_),abs(r**a-c_))/max(1.0,big) if a>0 else max(1.0,abs(r**a-c_)) for a,c_ in zip(ex[1:],cen[1:])])
    if xg is None: xg=np.exp(np.linspace(np.log(1/R),np.log(1/r),G+1))
    xg=np.array(xg)
    if near is not None:   # nodes 1-near,1,1+near; the two segments at x=1 are special
        xg=np.array(sorted([q for q in xg if abs(q-1)>1.5*near]+[1-near,1.0,1+near])); isp=int(np.where(xg==1.0)[0][0]); cen_one=True
    G=len(xg)-1
    vn=['d','t']+(['Y'] if B.cov else [])+[('z',th) for th in vz]+[('f',th) for th in vf]+[('T',q) for q in dk]; p=len(vn); nT=len(dk); jT=p-nT; base=[0]*jT+[ke+i for i in range(nT)];
    if nT and dlines is None: dlines=[lines(n,B.C1,B.C2,B.u,B.v,q) for q in dk]
    if nT and lowT and llin is None: llin=[llines(n,B.C1,B.C2,B.u,B.v,q) for q in dk]
    iY=2 if B.cov else None
    vs=np.array([s_d,s_t]+([s_Y] if B.cov else [])+[s_z or s_d]*len(vz)+[s_v]*len(vf)+[s_T*cen[ke+i]/sc[ke+i] for i in range(nT)])
    names={}; lbz=[]; nv=0
    def var(name,shape,nonneg=False):
        nonlocal nv
        c_=int(np.prod(shape)) if shape!=() else 1; ix=np.arange(nv,nv+c_).reshape(shape) if shape!=() else nv; nv+=c_; names[name]=ix
        if nonneg: lbz.extend(np.ravel(ix).tolist())
        return ix
    tr=tri(k); trp=tri(p)
    T0=var('T0',(len(tr),)); T1=var('T1',(len(tr),)) if T1on else None; QQ=var('QQ',(len(trp),)); SG=var('SG',(k,p)); lin=var('lin',(p+1,nc))
    if B.cov: gYc=var('gYc',(nc,)); om=var('om',(),True); kg=var('kg',(),True)
    m3=var('m3',(nc,)); m5=var('m5',(nc,)); k0=var('k0',(nc,)); q2=var('q2',(len(tp),),True) if len(tp) else None
    psi=var('psi',(len(px),)); N=var('N',(),True)
    if cx: bb=var('bb',(len(pb),)); y0=var('y0',(len(pb),))
    loc={nm:var(nm,(G+1,),True) for nm in ('Hx',)+tuple(mult)}
    for j in range(len(vz)): loc[('u',j)]=var(('u',j),(G+1,),True); loc[('l',j)]=var(('l',j),(G+1,),True)
    for j in range(len(vf)): loc[('fl',j)]=var(('fl',j),(G+1,),True)
    for i in range(nT):
        for j in range(len(dlines[i])): loc[('T',i,j)]=var(('T',i,j),(G+1,),True)
        for j in range(len(llin[i]) if lowT else 0): loc[('S',i,j)]=var(('S',i,j),(G+1,),True)
    if near is not None: sp1=var('sp1',(2,),True); sps=var('sps',(2,2))   # eta(1),lam(1); slopes [eta,lam]x[left,right]
    eps=var('eps',())
    rowsA=[];rowsI=[];rowsJ=[];rhs=[];cones=[];cl_=[];nr=0
    def psd(entries,const,dim,cnt):
        nonlocal nr
        T=tri(dim); pos={ij:q for q,ij in enumerate(T)}; d=len(T); base=nr+np.arange(cnt)*d
        for (i,j,v,cf) in entries:
            i,j=min(i,j),max(i,j); f_=1.0 if i==j else R2; cf=np.broadcast_to(cf,(cnt,)); v=np.broadcast_to(v,(cnt,)); q=cf!=0
            rowsA.append(-(cf*f_)[q]); rowsI.append((base+pos[(i,j)])[q]); rowsJ.append(v[q])
        bvec=np.zeros((cnt,d))
        for (i,j),cf in const.items(): bvec[:,pos[(min(i,j),max(i,j))]]+=np.broadcast_to(cf,(cnt,))*(1.0 if i==j else R2)
        rhs.append(bvec.ravel()); nr+=cnt*d; cones.extend([clarabel.PSDTriangleConeT(dim)]*cnt); cl_.extend([(1,dim)]*cnt)
    def lincon(entries,const,cnt):
        nonlocal nr
        for (v,cf) in entries:
            cf=np.broadcast_to(cf,(cnt,)); v=np.broadcast_to(v,(cnt,)); q=cf!=0
            rowsA.append(-cf[q]); rowsI.append((nr+np.arange(cnt))[q]); rowsJ.append(v[q])
        rhs.append(np.broadcast_to(const,(cnt,)).astype(float)); nr+=cnt; cones.append(clarabel.NonnegativeConeT(cnt)); cl_.append((0,cnt))
    if mid: seg=np.r_[np.arange(G),np.arange(G),G-1]; tt=np.r_[np.zeros(G),.5*np.ones(G),1.0]
    else: seg=np.r_[np.arange(G),G-1]; tt=np.r_[np.zeros(G),1.0]
    if near is not None: q_=(seg!=isp-1)&(seg!=isp); seg,tt=seg[q_],tt[q_]; q_=np.array([True]*len(seg)); seg=np.r_[seg,isp-2,]; tt=np.r_[tt,1.0]
    if J: extra_x=list(extra_x if extra_x is not None else [])+[q for q in (1/r)*(1-np.array([2e-4,1e-3,2.5e-3,5e-3,8.5e-3,1.25e-2])) if q>xg[-2]+7e-4 and (near is None or q>1+near)]
    if extra_x is not None and len(extra_x):
        e=np.array(extra_x); s_=np.clip(np.searchsorted(xg,e)-1,0,G-1); seg=np.r_[seg,s_]; tt=np.r_[tt,(e-xg[s_])/(xg[s_+1]-xg[s_])]
    xa,xb=xg[seg],xg[seg+1]; x=xa+(xb-xa)*tt; cnt=len(x); one=np.ones(cnt)
    F=np.array([x**(-a) for a in ex]); gh=(F-cen[:,None])/sc[:,None]; dF=np.array([-a*x**(-a-1.0) for a in ex])/sc[:,None]
    f=x**(-m); X=f-1; g=x**(-(n+2)); rn=x**(-n); S=n-3+2*(R*x)**2
    Jx=np.minimum(R,r*r*x+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*x)**2)))) if J else R*one
    bm=c0/Jx; wt=1/(1+f); w1=1+f
    ps=np.array([(x**(-a)-1)/max(1,abs(R**a-1),abs(r**a-1))*(1 if a<=1 else 1) for a in px]) if True else None
    psc=[max(1,abs(R**a-1),abs(r**a-1))/max(1.0,big)**min(1,max(a,0)/(n-1)) for a in px]; ps=np.array([(x**(-a)-1)/q for a,q in zip(px,psc)]); dps=np.array([-a*x**(-a-1.0)/q for a,q in zip(px,psc)])
    pbv=np.array([x**(-a*1.0) for a in pb]); dpb=np.array([-a*x**(-a-1.0) for a in pb])
    def le(nm,w=None):
        w=w1 if w is None else w; ix=loc[nm]; return [(ix[seg],(1-tt)*w),(ix[seg+1],tt*w)]
    sl=[wt]+list(vs)
    for ic,c in enumerate(cs):
        E=[]; con={}
        def add_(i,j,v,cf): E.append((i,j,v,-cf*sl[i]*sl[j]))
        for q,(i,j) in enumerate(tr): add_(0,0,T0[q],gh[i]*gh[j]*(1 if i==j else 2))
        for q,(i,j) in enumerate(trp): add_(i+1,j+1,QQ[q],one/(vs[i]*vs[j]))
        for i in range(k):
            for j in range(p):
                if j==iY and i==1: continue
                add_(0,j+1,SG[i,j],gh[i]/vs[j])
        add_(0,0,lin[0,ic],X)
        for j in range(p): add_(0,j+1,lin[j+1,ic],.5*one)
        add_(0,0,m3[ic],-rn); add_(0,0,m5[ic],-g/ sc[1]); add_(0,0,k0[ic],one)
        if B.cov: add_(3,3,om,-g); add_(0,3,gYc[ic],gh[1]); add_(0,0,kg,one*(dg/sc[1])**2)
        for q,(i,j,th) in enumerate(tp):
            li,lj=r**ex[i],r**ex[j]
            if i==0: add_(0,0,q2[q],(1-li)*(F[j]-lj)/sc[j])
            else: add_(0,0,q2[q],(dg**2+2*(gc-li)*(g-gc)+(gc-li)**2)/sc[1]**2)
        for i in range(len(px)): add_(0,2,psi[i],.5*ps[i])
        add_(1,2,N,-.5*one)
        if cx:
            for i in range(len(pb)): add_(0,0,bb[i],pbv[i]*m*x*(c*x-1)); add_(0,1,bb[i],-pbv[i]*m*x/2); add_(0,0,y0[i],pbv[i]*m*x)
        cx_=c*x
        if 'eta' in loc:
            for (v,cf) in le('eta'): add_(0,0,v,-cf*(cx_-1)); add_(0,1,v,-cf*(cx_-2)/2); add_(1,1,v,cf)
        for (v,cf) in le('Hx',w1*w1): add_(0,0,v,cf*(1/r**2-x*x))
        for (v,cf) in le('lam'): add_(0,0,v,cf*(cx_-1)); add_(0,1,v,-cf/2)
        for (v,cf) in le('gam'): add_(0,0,v,cf*(1-bm)*(cx_-1)); add_(0,1,v,cf*((cx_-1)-(1-bm))/2); add_(1,1,v,-cf)
        for (v,cf) in le('mu'): add_(0,0,v,cf*(1-(c/Jx if muc else bm))); add_(0,1,v,cf/2)
        if 'beta' in loc:
            for (v,cf) in le('beta'): cf=cf/S; add_(0,0,v,cf*S); add_(0,1,v,cf*S/2); add_(0,2,v,-cf/2)
        if 'beta2' in loc:
            for (v,cf) in le('beta2'): cf=cf/S; add_(0,0,v,cf*S*(cx_-1)); add_(0,1,v,cf*(S*(cx_-1)-S)/2); add_(1,1,v,-cf*S); add_(0,2,v,-cf*(cx_-1)/2); add_(1,2,v,cf/2)
        if 'beta3' in loc:
            for (v,cf) in le('beta3'): cf=cf/S; add_(0,0,v,cf*S*(1-bm)); add_(0,1,v,cf*(S*(1-bm)+S)/2); add_(1,1,v,cf*S); add_(0,2,v,-cf*(1-bm)/2); add_(1,2,v,-cf/2)
        b0=len(vn)-len(vz)-len(vf)-nT
        for j,th in enumerate(vz):
            xi=np.cos(th); jj=1+b0+j
            for (v,cf) in le(('u',j)): add_(0,0,v,cf*(cx_/xi-1)); add_(0,jj,v,-cf/2)
            for (v,cf) in le(('l',j)): add_(0,0,v,cf*(1-(c if muc else c0)/R)); add_(0,jj,v,cf/2)
        for j,th in enumerate(vf):
            jj=1+b0+len(vz)+j; low=lowf(x,r,th,m)
            for (v,cf) in le(('fl',j)): add_(0,0,v,cf*(1-low)); add_(0,jj,v,cf/2)
        for i in range(nT):
            jj=1+jT+i; iD=ke+i; add_(0,0,lin[jj,ic],-gh[iD])       # mean of lin_T*(T-cen) is lin_T*mean(g_D)
            for j,(a_,b_) in enumerate(dlines[i]):
                for (v,cf) in le(('T',i,j)): add_(0,0,v,cf*(a_*c+b_-cen[iD])/sc[iD]); add_(0,1,v,cf*b_/sc[iD]/2); add_(0,jj,v,-cf/2)
            for j,(a_,b_) in enumerate(llin[i] if lowT else ()):
                for (v,cf) in le(('S',i,j)): add_(0,0,v,-cf*(a_*c+b_-cen[iD])/sc[iD]); add_(0,1,v,-cf*b_/sc[iD]/2); add_(0,jj,v,cf/2)
        E.append((0,0,eps,-one))
        for j in range(p): con[(j+1,j+1)]=-1e-6
        psd(E,con,p+1,cnt)
        for iz in (0,1):
            z=bm if iz==0 else c*x
            if iz==1 and not cx: continue
            E=[]; sl2=[wt,one]
            def ad2(i,j,v,cf): E.append((i,j,v,-cf*sl2[i]*sl2[j]))
            if T1on:
                for q,(i,j) in enumerate(tr): ad2(0,0,T1[q],dF[i]*dF[j]*(1 if i==j else 2)/(m*m))
            if cx:
                w=c*x-z
                for i in range(len(pb)): ad2(0,0,bb[i],-(dpb[i]*w+c*pbv[i])); ad2(0,1,bb[i],.5*pbv[i]); ad2(0,0,y0[i],-dpb[i])
            for (v,cf) in le('Hx',w1*w1): ad2(0,0,v,-cf)
            if 'eta' in loc:
                for (v,cf) in le('eta'): ad2(0,1,v,.5*c*cf)
            for i in range(len(px)): ad2(0,1,psi[i],.5*dps[i])
            ad2(1,1,N,-one); psd(E,{(0,0):-1e-7,(1,1):-1e-7},2,cnt)
    if near is not None:
        dd_=np.array(sorted(set([near*q for q in (1,.85,.7,.55,.4,.3,.22,.16,.12,.085,.06,.04,.02)]+[(B.c1-1)*q for q in (.1,.2,.3,.42,.55,.7,.85,1,1.2,1.5,1.9,2.4,3.2,4.5,7,11) if (B.c1-1)*q<near]),reverse=True)); xs=np.r_[1-dd_,1.0,1.0,1+dd_[::-1]]; cs_=len(xs); u=xs-1; on=np.ones(cs_); side=np.r_[np.zeros(cs_//2,int),np.ones(cs_//2,int)]
        def dq(a,x): # (x^-a-1)/(x-1)
            return -sum(x**(-j*1.0) for j in range(1,a+1)) if a>0 else (sum(x**(j*1.0) for j in range(0,-a)) if a<0 else 0*x)
        def dq2(a,x): return sum((a+1-i)*x**(-i*1.0) for i in range(1,a+1))   # (x^-a-1+a(x-1))/(x-1)^2, a>0
        gq=np.array([dq(a,xs) for a in ex])/sc[:,None]; psq=np.array([dq(a,xs)/q for a,q in zip(px,psc)]); fs=xs**(-m); gs=np.array([xs**(-a*1.0)-1 for a in ex])/sc[:,None]; pbs=np.array([xs**(-a*1.0) for a in pb]); dpbs=np.array([-a*xs**(-a-1.0) for a in pb]); xbq=np.array([dq(a-1,xs) for a in pb]) # (x*x^-a-1)/u
        Ss=n-3+2*(R*xs)**2; dFs=np.array([-a*xs**(-a-1.0) for a in ex])/sc[:,None]; dpss=np.array([-a*xs**(-a-1.0)/q for a,q in zip(px,psc)]); psv=np.array([(xs**(-a*1.0)-1)/q for a,q in zip(px,psc)])
        # c=1, first row divided by u.  lin[0]: m lin0 = lin_d + n m3 ; lin_d = m b(1)-eta1+lam1 ; other lin = 0 at endpoint 0 ; k0=m3<=0
        E=[]; con={}; sl=[1.0]+list(vs)
        def ad(i,j,v,cf): E.append((i,j,v,-np.broadcast_to(cf,(cs_,))*sl[i]*sl[j]))
        for q,(i,j) in enumerate(tr): ad(0,0,T0[q],gq[i]*gq[j]*(1 if i==j else 2))
        for q,(i,j) in enumerate(trp): ad(i+1,j+1,QQ[q],1/(vs[i]*vs[j]))
        for i in range(k):
            for j in range(p): ad(0,j+1,SG[i,j],gq[i]/vs[j])
        ad(0,0,lin[0,0],dq2(m,xs)); ad(0,0,m3[0],-dq2(n,xs))
        for i in range(len(pb)): ad(0,0,bb[i],m*xbq[i]); ad(0,1,bb[i],-m*xbq[i]/2)
        for sd_ in (0,1):
            q_=(side==sd_)*1.0; ad(0,0,sps[0,sd_],-q_); ad(0,0,sps[1,sd_],q_); ad(0,1,sps[0,sd_],q_*(1-u)/2); ad(0,1,sps[1,sd_],-q_/2); ad(1,1,sps[0,sd_],q_*u)
        ad(0,1,sp1[0],-on/2); ad(1,1,sp1[0],on)
        for i in range(len(px)): ad(0,2,psi[i],.5*psq[i])
        ad(1,2,N,-.5*on); E.append((0,0,eps,-on*near_w))
        for j in range(p): con[(j+1,j+1)]=-1e-6
        psd(E,con,p+1,cs_)
        # equalities at endpoint 0
        def eqz(ent):
            nonlocal nr
            rowsA.append(np.array([c_ for _,c_ in ent],float)); rowsI.append(np.full(len(ent),nr)); rowsJ.append(np.array([v_ for v_,_ in ent])); rhs.append(np.zeros(1)); nr+=1; cones.append(clarabel.ZeroConeT(1)); cl_.append((2,1))
        eqz([(lin[1,0],1.0)]+[(bb[i],-float(m)) for i in range(len(pb))]+[(sp1[0],1.0),(sp1[1],-1.0)])
        eqz([(lin[0,0],float(m)),(lin[1,0],-1.0),(m3[0],-float(n))])
        for j in range(1,p): eqz([(lin[j+1,0],1.0)])
        eqz([(k0[0],1.0),(m3[0],-1.0)]); lincon([(m3[0],-1.0)],0.0,1)
        for i in range(len(pb)): eqz([(y0[i],1.0)])
        # endpoint c1, regular form
        c=c1; E=[]; con={}; w0=c*xs-1; wts=1/(1+fs); sl=[wts]+list(vs)
        def ad(i,j,v,cf): E.append((i,j,v,-np.broadcast_to(cf,(cs_,))*sl[i]*sl[j]))
        for q,(i,j) in enumerate(tr): ad(0,0,T0[q],gs[i]*gs[j]*(1 if i==j else 2))
        for q,(i,j) in enumerate(trp): ad(i+1,j+1,QQ[q],1/(vs[i]*vs[j]))
        for i in range(k):
            for j in range(p): ad(0,j+1,SG[i,j],gs[i]/vs[j])
        ad(0,0,lin[0,1],fs-1)
        for j in range(p): ad(0,j+1,lin[j+1,1],.5)
        ad(0,0,m3[1],-xs**(-n*1.0)); ad(0,0,k0[1],on)
        for i in range(len(pb)): ad(0,0,bb[i],pbs[i]*m*xs*w0); ad(0,1,bb[i],-pbs[i]*m*xs/2)
        for i in range(len(px)): ad(0,2,psi[i],.5*psv[i])
        ad(1,2,N,-.5*on)
        for (v0,sg) in ((0,'e'),(1,'l')):
            ent=[(sp1[v0],on)]+[(sps[v0,sd_],(side==sd_)*u) for sd_ in (0,1)]
            for (v,cf) in ent:
                if sg=='e': ad(0,0,v,-cf*w0); ad(0,1,v,-cf*(c*xs-2)/2); ad(1,1,v,cf)
                else: ad(0,0,v,cf*w0); ad(0,1,v,-cf/2)
            lincon(ent,0.0,cs_)
        E.append((0,0,eps,-on*near_w*(c1-1)))
        for j in range(p): con[(j+1,j+1)]=-1e-6
        psd(E,con,p+1,cs_)
        # gradient blocks with H_x=0
        Js=np.minimum(R,r*r*xs+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*xs)**2)))); bms=c0/Js
        for c in cs:
            for z in (bms,c*xs):
                E=[]; w=c*xs-z
                def a2(i,j,v,cf): E.append((i,j,v,-np.broadcast_to(cf,(cs_,))))
                if T1on:
                    for q,(i,j) in enumerate(tr): a2(0,0,T1[q],dFs[i]*dFs[j]*(1 if i==j else 2)/(m*m))
                for i in range(len(pb)): a2(0,0,bb[i],-(dpbs[i]*w+c*pbs[i])); a2(0,1,bb[i],.5*pbs[i])
                for (v,cf) in [(sp1[0],on)]+[(sps[0,sd_],(side==sd_)*u) for sd_ in (0,1)]: a2(0,1,v,.5*c*cf)
                for i in range(len(px)): a2(0,1,psi[i],.5*dpss[i])
                a2(1,1,N,-1.0); psd(E,{(0,0):-3e-4,(1,1):-1e-7},2,cs_)
    if cx:
        for A_ in (bb,y0): lincon([(A_[i],pbv[i]) for i in range(len(pb))],0.0,cnt)
    mu=multipliers(n)
    for l in ls:
        rl,la=mu[l]; tl=-la*rl; dropi=(1 if B.cov else 0); idx=[i for i in range(k) if not (l==2 and i==dropi)]; pos_={i:q for q,i in enumerate(idx)}; E=[]; sca=1/(1+la/200.0) if T1on else 1.0
        ml=[rl,tl]+([1.0 if l==2 else 0.0] if B.cov else [])+[rl*gegen(n,l,np.cos(th)) for th in vz]+[gegen(n,l,np.cos(th)) for th in vf]+[lamk(n,q,l) for q in dk]
        def a3(i,j,v,cf):
            if i in pos_ and j in pos_ and cf!=0: E.append((pos_[i],pos_[j],v,cf*sca))
        for q,(i,j) in enumerate(tr):
            a3(i,j,T0[q],1.0)
            if T1on: a3(i,j,T1[q],la/(m*m))
        for i in range(k):
            for j in range(p): a3(base[j],i,SG[i,j],(2.0 if i==base[j] else 1.0)*ml[j]/vs[j])
        for q,(i,j) in enumerate(trp): a3(base[i],base[j],QQ[q],ml[i]*ml[j]*(1 if i==j else (2 if base[i]==base[j] else 1))/(vs[i]*vs[j]))
        if l==2 and B.cov: a3(0,0,om,-B.hg*(n+2)/2)
        for q,(i,j,th) in enumerate(tp): a3(i,j,q2[q],-gegen(n,l,np.cos(th))/(sc[i]*sc[j])*(1.0 if i==j else .5))
        if len(idx): psd(E,{(i,i):-1e-6 for i in range(len(idx))},len(idx),1)
    if k>1:
        E=[(i-1,j-1,T0[q],1.0) for q,(i,j) in enumerate(tr) if i>=1 and j>=1]
        if B.cov: E.append((0,0,kg,1.0))
        for j in range(jT,p):      # T-variables have the mean of g_D
            for i in range(1,k): E.append((base[j]-1,i-1,SG[i,j],(2.0 if i==base[j] else 1.0)/vs[j]))
            for j2 in range(jT,j+1): E.append((base[j]-1,base[j2]-1,QQ[trp.index((j2,j))],1.0/(vs[j]*vs[j2])))
        psd(E,{},k-1,1)
    if T1on: psd([(i,j,T1[q],1.0) for q,(i,j) in enumerate(tr)],{(i,i):-1e-7 for i in range(k)},k,1)
    # moment information
    if B.cov:
        for (a,b) in B.VP:
            for ic,c in enumerate(cs): lincon([(k0[ic],1.0),(m3[ic],-c*a),(m5[ic],-c*b/sc[1])],0.0,1)
            if nc==2: lincon([(m3[1],a),(m3[0],-a),(m5[1],b/sc[1]),(m5[0],-b/sc[1])],0.0,1)
    else:
        for a in (B.a1,B.a2):
            for ic,c in enumerate(cs):
                if near is not None: 
                    if ic==1: lincon([(k0[1],1.0),(m3[1],-(1.0 if a==B.a1 else c1*a))],0.0,1)
                else: lincon([(k0[ic],1.0),(m3[ic],-c*a)],0.0,1)
            if nc==2 and near is None: lincon([(m3[1],a),(m3[0],-a)],0.0,1)
        for ic in range(nc): rowsA.append(np.ones(1)); rowsI.append(np.full(1,nr)); rowsJ.append(np.array([m5[ic]])); rhs.append(np.zeros(1)); nr+=1; cl_.append((2,1))
    # normalization
    bv=np.concatenate([np.ravel(T0),np.ravel(QQ),np.ravel(SG)]+([np.ravel(T1)] if T1on else [])+([np.ravel(lin[1:])] if linbox else [])); lincon([(bv,1.0)],1.0,len(bv)); lincon([(bv,-1.0)],1.0,len(bv)); lincon([(eps,-1.0)],.01,1)
    lincon([(np.array(lbz),1.0)],0.0,len(lbz))
    A=sp.csc_matrix((np.concatenate(rowsA),(np.concatenate(rowsI),np.concatenate([np.atleast_1d(j) for j in rowsJ]))),shape=(nr,nv)); b=np.concatenate(rhs)
    import sys as _s; _s.path.insert(0,'/tmp/work112B/n14/v4'); from bsolve import bsolve_eq
    node=-np.ones(nv,int)
    for ix_ in loc.values(): node[ix_]=np.arange(G+1)
    t0=time.process_time(); st_,x_,inf_=bsolve_eq(A,b,cl_,node,G+1,eps,lo=max(2e-5,1e-7),frac=.5,inf=1e-6); T=time.process_time()-t0
    P.status,P.v,P.names,P.time,P.nv,P.nr,P.it,P.xg,P.sc,P.cen,P.ex,P.px,P.psc,P.pb,P.vn,P.vs,P.B,P.vz,P.vf,P.tp,P.z={1:'Solved',2:'Infeasible'}.get(st_,'Error %d'%st_),x_,names,T,nv,nr,int(inf_[0]),xg,sc,cen,ex,px,psc,pb,vn,vs,B,vz,vf,tp,None
    P.eps=P.v[eps]; P.cx,P.T1on=cx,T1on; P.near=near; P.dk=tuple(dk); P.dlines=dlines; P.lowT=lowT; P.llin=llin; P.base=base; P.isp=isp if near is not None else -1; return P
