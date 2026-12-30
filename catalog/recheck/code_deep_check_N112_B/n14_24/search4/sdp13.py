# Curated by Paata Ivanisvili
# Search SDP, version 13 (floating point, heuristic): as version 9, with scaling adapted to large n (weights 1/(1+f+f^2/F1), degree dependent congruence).  Pointwise vector (1,d,t,[Y],M z-1,..,M f-1,..).  Directional moments T_k=K_k rho^(n+2k) enter only through
# W_k(x) T_k <= sum_j tau_kj(x) (a_j c + b_j z), sum_j tau_kj >= W_k, tau_kj>=0, W_k = w0 + sum_i w_i g_i(x)  (no extra dimension in the matrices).
import sys;
import numpy as np, scipy.sparse as sp, clarabel, time
from geo import *
from sdp6 import tri,multipliers,gegen,lowf,Prob,Cell,box_cell,LS,fgrid
R2=np.sqrt(2.0)
def lamk(n,k,l):
    i=l//2
    if i>k: return 0.0
    p=1.0
    for q in range(i): p*=(2*k-2*q)/(n+2*k+2*q)
    return p
def angles(n,a=(2.3,2.9,3.4,3.9)): return tuple(float(min(.93,q/np.sqrt(n))) for q in a)
def solve13(B,ex=None,dk=(),dlines=None,xz=None,xf=None,G=None,xg=None,px=None,pb=(1,0,-1),mult=('eta','lam','gam','mu','beta','b4'),Yb=True,letw=True,tp=(),near=None,near_w=.1,verbose=False,tol=1e-4,maxit=80,ls=None,s_t=None,s_Y=.7,s_d=None,s_v=.3,s_z=None,extra_x=None,mar=1e-6,mar2=1e-7,F0=None,cum=None,trs=None,par=None,norms=(),zc=True,Tmax=1.0,kp=(),Emax=1.0,allb=True,lin_solver=None,stop=None,bar=None,vb=0.0):
    """xz, xf: cosines of the latitudes for M z and M f"""
    n=B.n; m=n-1; r,R=B.r,B.R; c0,c1=B.c0,B.c1; cs=(c0,c1); nc=2; ex=list(ex or [n-1,n+2,n//2]); ke=len(ex); ex=ex+[n+2*q for q in dk]; k=len(ex); nT=len(dk)
    xz=xz if xz is not None else angles(n,(4.1,)); xf=xf if xf is not None else angles(n); ls=ls or LS; mu=multipliers(n)
    px=px if px is not None else [n-1,n+2,n//2,n//4,1,-1,-2]; gc=(B.lg+B.hg)/2 if B.cov else 1.0; dg=(B.hg-B.lg)/2 if B.cov else None
    lam2=2*n; s_d=s_d or .9/n; s_t=s_t or 3.0; s_z=s_z or .7/n
    s2=gc/((B.lA+B.hA)/2) if B.cov else 1.0; cen=np.array([1.0,gc]+[1.0]*(ke-2)+[1.1*gc*s2**(q-1) for q in dk]); lbig=(n-1)*np.log(R)
    big=max(R**(n-1)-1,1.0); F0=max(1.0,s2**((n-1)/2.0)) if F0 is None else F0; xx_=np.exp(np.linspace(np.log(1/R),np.log(1/r),600)); fx_=xx_**(-(n-1.0)); wx_=1/np.sqrt(1+fx_+fx_**2/F0); sc=np.array([float((np.abs(xx_**(-a*1.0)-c_)*wx_).max()) for a,c_ in zip(ex,cen)]); sg=1.0; P=Prob()
    xg=np.array(xg)
    if near is not None: xg=np.array(sorted([q for q in xg if abs(q-1)>1.5*near]+[1-near,1.0,1+near])); isp=int(np.where(xg==1.0)[0][0])
    G=len(xg)-1; vn=['d','t']+(['Y'] if B.cov else [])+[('z',q) for q in xz]+[('f',q) for q in xf]; p=len(vn); iY=2 if B.cov else None; b0=2+(1 if B.cov else 0)
    vs=np.array([s_d,s_t]+([s_Y] if B.cov else [])+[s_z]*len(xz)+[s_v]*len(xf)); names={}; lbz=[]; nv=0
    def var(name,shape,nonneg=False):
        nonlocal nv
        c_=int(np.prod(shape)) if shape!=() else 1; ix=np.arange(nv,nv+c_).reshape(shape) if shape!=() else nv; nv+=c_; names[name]=ix
        if nonneg: lbz.extend(np.ravel(ix).tolist())
        return ix
    tr=tri(k); trp=tri(p); T0=var('T0',(len(tr),)); kt=k; T1=var('T1',(len(tr),)); QQ=var('QQ',(len(trp),)); SG=var('SG',(k,p)); lin=var('lin',(p+1,nc))
    if B.cov: gYc=var('gYc',(nc,)); om=var('om',(),True); kg=var('kg',(),True)
    lw=var('lw',(3,)) if (letw and B.cov) else None      # p_YY,p_Y1,p_11 (positive semidefinite)
    m3=var('m3',(nc,)); m5=var('m5',(nc,)); k0=var('k0',(nc,)); psi=var('psi',(len(px),)); N=var('N',(),True); bb=var('bb',(len(pb),)); y0=var('y0',(len(pb),))
    WW=var('WW',(max(nT,1),k+1)) if nT else None            # W_k = WW[k,0]+sum_i WW[k,i+1] gh_i
    loc={nm:var(nm,(G+1,),True) for nm in ('Hx',)+tuple(mult)}
    for j in range(len(xz)): loc[('u',j)]=var(('u',j),(G+1,),True); loc[('l',j)]=var(('l',j),(G+1,),True)
    for j in range(len(xf)): loc[('fl',j)]=var(('fl',j),(G+1,),True)
    for i in range(nT):
        for j in range(len(dlines[i])): loc[('T',i,j)]=var(('T',i,j),(G+1,),True)
    if Yb and B.cov:
        loc['yu']=var('yu',(G+1,),True); loc['yl']=var('yl',(G+1,),True); e_=(n-1)/(n+2); b1,b2=B.VP[:,1].min(),B.VP[:,1].max(); t_=.5*(c0+c1)*b2; be=e_*t_**(e_-1); ga=t_**e_-be*t_; g1_,g2_=r**(n+2),R**(n+2); al_=(g2_**e_-g1_**e_)/(g2_-g1_); de=g1_**e_-al_*g1_; h_=(n+2)/2; ybd=(h_*(ga-1),h_*be*b2,h_*(de-1),h_*al_*b1)
    if near is not None: sp1=var('sp1',(2,),True); sps=var('sps',(2,2))
    p4=var('p4',(),True) if cum else None      # cum = upper bound of |Pi_4 rho^(n+4)|^2 (cumulant bound)
    pno=var('pno',(len(norms),),True) if len(norms) else None   # norms=[(l,exponent,kappa)]: |Pi_l rho^exponent|^2<=kappa
    if zc: loc['zc']=var('zc',(G+1,),True)
    qkp=var('qkp',(len(kp),),True) if len(kp) else None   # kp=[(k1,j,al,sg)]: <f,K_k1 sg(D_j-al f)> >=0, sg(D_j-al f)>=0 on [r,R]
    ptr=var('ptr',(),True) if trs else None     # tr=(sB lower bound, k): 0<=2c-2sB+c k d^2-C1 L_*(c0 x) rho^n
    ppa=var('ppa',(len(par),),True) if par else None  # par=[(eps,bs,Vm)]
    q2=var('q2',(len(tp),),True) if len(tp) else None
    eps=var('eps',()); rowsA=[];rowsI=[];rowsJ=[];rhs=[];cones=[];cl_=[];nr=0
    def psd(entries,const,dim,cnt):
        nonlocal nr
        T=tri(dim); pos={ij:q for q,ij in enumerate(T)}; d=len(T); b_=nr+np.arange(cnt)*d
        for (i,j,v,cf) in entries:
            i,j=min(i,j),max(i,j); f_=1.0 if i==j else R2; cf=np.broadcast_to(cf,(cnt,)); v=np.broadcast_to(v,(cnt,)); q=cf!=0
            rowsA.append(-(cf*f_)[q]); rowsI.append((b_+pos[(i,j)])[q]); rowsJ.append(v[q])
        bvec=np.zeros((cnt,d))
        for (i,j),cf in const.items(): bvec[:,pos[(min(i,j),max(i,j))]]+=np.broadcast_to(cf,(cnt,))*(1.0 if i==j else R2)
        rhs.append(bvec.ravel()); nr+=cnt*d; cones.extend([clarabel.PSDTriangleConeT(dim)]*cnt); cl_.extend([(1,dim)]*cnt)
    def lincon(entries,const,cnt):
        nonlocal nr
        for (v,cf) in entries:
            cf=np.broadcast_to(cf,(cnt,)); v=np.broadcast_to(v,(cnt,)); q=cf!=0
            rowsA.append(-cf[q]); rowsI.append((nr+np.arange(cnt))[q]); rowsJ.append(v[q])
        rhs.append(np.broadcast_to(const,(cnt,)).astype(float)); nr+=cnt; cones.append(clarabel.NonnegativeConeT(cnt)); cl_.append((0,cnt))
    seg=np.r_[np.arange(G),G-1]; tt=np.r_[np.zeros(G),1.0]
    if near is not None: q_=(seg!=isp-1)&(seg!=isp); seg,tt=np.r_[seg[q_],isp-2],np.r_[tt[q_],1.0]
    e_=list(extra_x if extra_x is not None else [])+[q for q in (1/r)*(1-np.array([2e-4,1e-3,2.5e-3,5e-3,8.5e-3,1.25e-2])) if q>xg[-2]+7e-4]
    if e_: e=np.array(e_); s_=np.clip(np.searchsorted(xg,e)-1,0,G-1); seg=np.r_[seg,s_]; tt=np.r_[tt,(e-xg[s_])/(xg[s_+1]-xg[s_])]
    x=xg[seg]+(xg[seg+1]-xg[seg])*tt; cnt=len(x); one=np.ones(cnt); F=np.array([x**(-a*1.0) for a in ex]); gh=(F-cen[:,None])/sc[:,None]; dF=np.array([-a*x**(-a-1.0) for a in ex])/sc[:,None]
    f=x**(-m*1.0); X=f-1; g=x**(-(n+2.0)); rn=x**(-n*1.0); S=n-3+2*(R*x)**2; Jx=np.minimum(R,r*r*x+np.sqrt(np.maximum(0,(R*R-r*r)*(1-(r*x)**2)))); bm=c0/Jx; w1=1+f+f*f/F0; wt=1/np.sqrt(w1)
    psc=[float((np.abs(xx_**(-a*1.0)-1)*wx_).max()) for a in px]; ps=np.array([(x**(-a*1.0)-1)/q for a,q in zip(px,psc)]); dps=np.array([-a*x**(-a-1.0)/q for a,q in zip(px,psc)]); pbv=np.array([x**(-a*1.0) for a in pb]); dpb=np.array([-a*x**(-a-1.0) for a in pb])
    def le(nm,w=None): w=w1 if w is None else w; ix=loc[nm]; return [(ix[seg],(1-tt)*w),(ix[seg+1],tt*w)]
    wl=1+f; we=1+x**(-float((n-1)//2))+f/np.sqrt(F0); wY=1/np.sqrt(1+f); omg=[wt,one]+([wY] if B.cov else [])+[one]*(len(xz)+len(xf)); sl=[wt]+[u_*q for u_,q in zip(omg,vs)]; lN=(n+1)/(n+3); hs=B.hs2 if B.cov else 1.0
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
        for j in range(p): add_(0,j+1,lin[j+1,ic],.5*one/vs[j])
        add_(0,0,m3[ic],-rn); add_(0,0,m5[ic],-g); add_(0,0,k0[ic],one)
        if B.cov: add_(3,3,om,-g); add_(0,3,gYc[ic],gh[1]/s_Y); add_(0,0,kg,one*(dg/sc[1])**2)
        if lw is not None:   # -rho^(n+4)(p_YY Y^2+2p_Y1 Y+p_11)/R^5 + lN As^4 (n+8)/(n+2) p_11/R^5
            y4=x**(-(n+4.0))/R**5; add_(3,3,lw[0],-y4/s_Y**2); add_(0,3,lw[1],-y4/s_Y); add_(0,0,lw[2],-y4+lN*(n+8)/(n+2)*hs*g/R**5)
        for q,(i,j,xi) in enumerate(tp):
            li,lj=r**ex[i],r**ex[j]; add_(0,0,q2[q],(1-li)*(F[j]-lj)/sc[j])
        for i in range(len(px)): add_(0,2,psi[i],.5*ps[i])
        add_(1,2,N,-.5*one/(s_d*s_t))
        for i in range(len(pb)): add_(0,0,bb[i],pbv[i]*m*x*(c*x-1)); add_(0,1,bb[i],-pbv[i]*m*x/2); add_(0,0,y0[i],pbv[i]*m*x)
        cx_=c*x
        if 'eta' in loc:
            for (v,cf) in le('eta',we): add_(0,0,v,-cf*(cx_-1)); add_(0,1,v,-cf*(cx_-2)/2); add_(1,1,v,cf)
        for (v,cf) in le('Hx'): add_(0,0,v,cf*(1/r**2-x*x))
        for (v,cf) in (le('lam') if 'lam' in loc else ()): add_(0,0,v,cf*(cx_-1)); add_(0,1,v,-cf/2)
        if 'gam' in loc:
            for (v,cf) in le('gam'): add_(0,0,v,cf*(1-bm)*(cx_-1)); add_(0,1,v,cf*((cx_-1)-(1-bm))/2); add_(1,1,v,-cf)
        for (v,cf) in (le('mu') if 'mu' in loc else ()): add_(0,0,v,cf*(1-c/Jx)); add_(0,1,v,cf/2)
        for (v,cf) in (le('beta',wl) if 'beta' in loc else ()): cf=cf/S; add_(0,0,v,cf*S); add_(0,1,v,cf*S/2); add_(0,2,v,-cf/2)
        if 'b4' in loc:
            for (v,cf) in le('b4',wl): cf=cf/m; add_(0,0,v,cf*m); add_(0,1,v,cf*m); add_(1,1,v,cf*m); add_(0,2,v,-cf/2); add_(1,2,v,-cf/2)
        for j,xi in enumerate(xz):
            jj=1+b0+j
            for (v,cf) in le(('u',j),wl): add_(0,0,v,cf*(cx_/xi-1)); add_(0,jj,v,-cf/2)
            for (v,cf) in le(('l',j),wl): add_(0,0,v,cf*(1-c/R)); add_(0,jj,v,cf/2)
        for j,xi in enumerate(xf):
            jj=1+b0+len(xz)+j; low=lowf(x,r,np.arccos(xi),m)
            for (v,cf) in le(('fl',j),wl): add_(0,0,v,cf*(1-low)); add_(0,jj,v,cf/2)
        if 'yu' in loc:
            for (v,cf) in le('yu',wl): add_(0,0,v,cf*(ybd[0]+ybd[1]*c)); add_(0,3,v,-cf/2)
            for (v,cf) in le('yl',wl): add_(0,0,v,-cf*(ybd[2]+ybd[3]*c)); add_(0,3,v,cf/2)
        for i in range(nT):     # W T <= sum tau (a c+b z), units of cen_D; mean part of W*T: w0 D + cen_D sum_(j>=1) w_j g_j (+ bilinear part in the degree 0 matrix)
            iD=ke+i; cD=cen[iD]
            for j,(a_,b_) in enumerate(dlines[i]):
                for (v,cf) in le(('T',i,j)): add_(0,0,v,cf*(a_*c+b_)/cD); add_(0,1,v,cf*b_/cD/2)
            add_(0,0,WW[i,0],-F[iD]/cD); add_(0,0,WW[i,1],-gh[0]*0)
            for q in range(1,k): add_(0,0,WW[i,q+1],-gh[q])
        E.append((0,0,eps,-one))
        if cum: iD2=ke+list(dk).index(2); k4s=cum/cen[iD2]**2; add_(0,0,p4,one*k4s)
        for q,(l_,a_x,kp_) in enumerate(norms): add_(0,0,pno[q],one*1.0)
        for q,(k1,j,al,sg_,be) in enumerate(kp): iD=ke+list(dk).index(j); add_(0,0,qkp[q],(sg_*(F[iD]-al*f)+be)/cen[iD])
        if zc:      # zeta <= z^2 (R^2 x^2-1)
            for (v,cf) in le('zc'): cf=cf*(R*R*x*x-1); add_(0,0,v,cf); add_(0,1,v,cf); add_(1,1,v,cf)
        if trs:
            sBl,kk_=trs; w_=c0*x; a_=np.clip(w_-1,0,1/kk_); Ls=np.where(w_>1,1-1/(w_*w_*(1-2*a_+kk_*a_*a_)),0.0); add_(0,0,ptr,2*c-2*sBl-B.C1*Ls*rn); add_(1,1,ptr,c*kk_*one)
        if par:
            for q,(ep,bs) in enumerate(par):
                xi_=1/(1+ep); Ps=-np.log(1-xi_)-xi_; pc=n*np.log(c)-np.log(B.hA); add_(2,2,ppa[q],Ps*one); add_(1,2,ppa[q],((n-2)*Ps-1)/2*one); add_(1,1,ppa[q],(4*n+16/bs)*one); add_(0,0,ppa[q],n*ep/(1+ep)*(c*x-1)-bs*pc)
        for j in range(p): E.append((j+1,j+1,eps,-mar*omg[j]**2))
        psd(E,con,p+1,cnt)
        for iz in (0,1):
            z=bm if iz==0 else c*x; E=[]; sl2=[wt,one/s_t]; w=c*x-z
            def ad2(i,j,v,cf): E.append((i,j,v,-cf*sl2[i]*sl2[j]))
            for q,(i,j) in enumerate(tr): ad2(0,0,T1[q],dF[i]*dF[j]*(1 if i==j else 2)/(m*m))
            for i in range(len(pb)): ad2(0,0,bb[i],-(dpb[i]*w+c*pbv[i])); ad2(0,1,bb[i],.5*pbv[i]); ad2(0,0,y0[i],-dpb[i])
            for (v,cf) in le('Hx'): ad2(0,0,v,-cf)
            if 'eta' in loc:
                for (v,cf) in le('eta',we): ad2(0,1,v,.5*c*cf)
            for i in range(len(px)): ad2(0,1,psi[i],.5*dps[i])
            ad2(1,1,N,-one/(s_d*s_t))
            if 'b4' in loc:
                for (v,cf) in le('b4',wl): ad2(1,1,v,2*cf/m)
            if zc:
                for (v,cf) in le('zc'): ad2(1,1,v,-cf)
            E+=[(0,0,eps,-mar2*wt*wt),(1,1,eps,-mar2*one)]; psd(E,{},2,cnt)
    for A_ in (bb,y0): lincon([(A_[i],pbv[i]) for i in range(len(pb))],0.0,cnt)
    for i in range(nT):      # sum tau - W >= 0, scaled by wt
        en=[(WW[i,0],-wt*wt),(WW[i,1],-gh[0]*wt*wt)]+[(WW[i,q+1],-gh[q]*wt*wt) for q in range(1,k)]
        for j in range(len(dlines[i])): en+=[(v,cf*wt*wt) for v,cf in le(('T',i,j))]
        lincon(en,0.0,cnt)
    for l in ls:
        rl,la=mu[l]; tl=-la*rl; dropi=(1 if B.cov else 0); idx=[i for i in range(k) if not (l==2 and i==dropi)]; pos_={i:q for q,i in enumerate(idx)}; E=[]; sca=1/(1+la/200.0); ml=[rl,tl]+([1.0 if l==2 else 0.0] if B.cov else [])+[rl*gegen(n,l,q) for q in xz]+[gegen(n,l,q) for q in xf]
        Vn=min(F0,max(1.0,n**(l/4.0))); ql=[(np.sqrt(Vn/F0) if a>=n-1 else 1.0) for a in ex]; ql=ql[:ke]+[min(ql[ke+i],3*np.sqrt(Vn)*cen[ke+i]/sc[ke+i]) if n>=40 else 1.0 for i in range(nT)]
        def a3(i,j,v,cf):
            if i in pos_ and j in pos_ and cf!=0: E.append((pos_[i],pos_[j],v,cf*sca*ql[i]*ql[j]))
        for q,(i,j) in enumerate(tr): a3(i,j,T0[q],1.0); a3(i,j,T1[q],la/(m*m))
        for i in range(k):
            for j in range(p): a3(0,i,SG[i,j],(2.0 if i==0 else 1.0)*ml[j]/vs[j]*sc[0])
        for q,(i,j) in enumerate(trp): a3(0,0,QQ[q],ml[i]*ml[j]*(1 if i==j else 2)/(vs[i]*vs[j])*sc[0]**2)
        for i in range(nT):
            lk=lamk(n,dk[i],l); iD=ke+i
            if lk>0:
                for q in range(k): a3(q,iD,WW[i,q+1],lk*(.5 if q!=iD else 1.0)*sc[iD]/cen[iD])
        if l==2 and B.cov:
            a3(0,0,om,-B.hg*(n+2)/2*sc[0]**2)
            if lw is not None: a3(0,0,lw[0],-4*lN*hs*B.hg/R**5/s_Y**2*sc[0]**2)
        for q,(l_,a_x,kp_) in enumerate(norms):
            if l_==l: i_=ex.index(a_x); a3(i_,i_,pno[q],sc[i_]**2/kp_)
        for q,(k1,j,al,sg_,be) in enumerate(kp):
            lk=lamk(n,k1,l); iD=ke+list(dk).index(j)
            if lk>0: a3(0,iD,qkp[q],-sg_*lk*.5*sc[0]*sc[iD]/cen[iD]); a3(0,0,qkp[q],sg_*al*lk*sc[0]**2/cen[iD])
        if l==4 and cum: iD2=ke+list(dk).index(2); a3(iD2,iD2,p4,(sc[iD2]/cen[iD2])**2)
        for q,(i,j,xi) in enumerate(tp): a3(i,j,q2[q],-gegen(n,l,xi)/(sc[i]*sc[j])*(1.0 if i==j else .5))
        E+=[(q,q,eps,-mar*sca*ql[i]**2) for i,q in pos_.items()]
        if len(idx): psd(E,{},len(idx),1)
    if k>1:
        E=[(i-1,j-1,T0[q],1.0) for q,(i,j) in enumerate(tr) if i>=1 and j>=1]
        if B.cov: E.append((0,0,kg,1.0))
        for i in range(nT):
            iD=ke+i
            for q in range(1,k): E.append((q-1,iD-1,WW[i,q+1],(.5 if q!=iD else 1.0)*sc[iD]/cen[iD]))
        psd(E,{},k-1,1)
    psd([(i,j,T1[q],1.0) for q,(i,j) in enumerate(tr)]+[(i,i,eps,-mar2) for i in range(k)],{},k,1)
    if lw is not None: psd([(0,0,lw[0],1.0),(0,1,lw[1],1.0),(1,1,lw[2],1.0)],{},2,1)
    if B.cov:
        for (a,b) in B.VP:
            for ic,c in enumerate(cs): lincon([(k0[ic],1.0),(m3[ic],-c*a),(m5[ic],-c*b)],0.0,1)
            lincon([(m3[1],a),(m3[0],-a),(m5[1],b),(m5[0],-b)],0.0,1)
    else:
        for a in (B.a1,B.a2):
            for ic,c in enumerate(cs): lincon([(k0[ic],1.0),(m3[ic],-c*a)],0.0,1)
            lincon([(m3[1],a),(m3[0],-a)],0.0,1)
        for ic in range(nc): lincon([(m5[ic],-1.0)],0.0,1); lincon([(m5[ic],1.0)],0.0,1)
    bv=np.concatenate([np.ravel(T0),np.ravel(T1),np.ravel(QQ),np.ravel(SG)]) if allb else np.ravel(T0); lincon([(bv,1.0)],Tmax,len(bv)); lincon([(bv,-1.0)],Tmax,len(bv)); lincon([(eps,-1.0)],Emax,1); lincon([(np.array(lbz),1.0)],0.0,len(lbz))
    if vb:      # bounds for all variables that are not in the normalization (keeps the multipliers moderate)
        for nm_,ix_ in names.items():
            if nm_ in ('T0','T1','QQ','SG','eps'): continue
            ix_=np.ravel(ix_); bd=vb*(3.0 if nm_ in ('Hx','k0') else 1.0); lincon([(ix_,-1.0)],bd,len(ix_))
            if ix_[0] not in set(lbz): lincon([(ix_,1.0)],bd,len(ix_))
    A=sp.csc_matrix((np.concatenate(rowsA),(np.concatenate(rowsI),np.concatenate([np.atleast_1d(j) for j in rowsJ]))),shape=(nr,nv)); b=np.concatenate(rhs)
    if bar is not None:
        from bsolve import bsolve
        node=-np.ones(nv,int)
        for ix_ in loc.values(): node[ix_]=np.arange(G+1)
        t0=time.process_time(); st,x_,inf_=bsolve(A,b,cl_,node,G+1,eps,**bar); P.status,P.v,P.names,P.time,P.nv,P.nr,P.it,P.xg,P.sc,P.cen,P.ex,P.px,P.psc,P.pb,P.vn,P.vs,P.B,P.xz,P.xf,P.z,P.dk,P.dlines={1:'Solved',2:'Infeasible'}.get(st,'Error %d'%st),x_,names,time.process_time()-t0,nv,nr,int(inf_[0]),xg,sc,cen,ex,px,psc,pb,vn,vs,B,xz,xf,None,tuple(dk),dlines
        P.eps=float(x_[eps]); P.upper=float(x_[eps]+inf_[2]); P.s_t=s_t; P.F0=F0; P.ke=ke; P.hist=[]; return P
    cs_=np.sqrt(np.asarray(A.multiply(A).max(axis=0).todense()).ravel()); cs_=np.where(cs_>0,cs_,1.0); A=A @ sp.diags(1/cs_); A.data[np.abs(A.data)<1e-15]=0; A.eliminate_zeros()
    q=np.zeros(nv); q[eps]=-1.0/cs_[eps]; st=clarabel.DefaultSettings(); st.verbose=verbose; st.tol_gap_abs=tol; st.tol_gap_rel=tol; st.tol_feas=min(tol,1e-6); st.max_iter=maxit; st.max_threads=1
    t0=time.process_time(); st.direct_solve_method=lin_solver if lin_solver else st.direct_solve_method; SO=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),q,sp.csc_matrix(A),b,cones,st); hist=[]; (SO.set_termination_callback(lambda i_: stop(i_,hist)) if stop else None); sol=SO.solve(); T=time.process_time()-t0
    P.status,P.v,P.names,P.time,P.nv,P.nr,P.it,P.xg,P.sc,P.cen,P.ex,P.px,P.psc,P.pb,P.vn,P.vs,P.B,P.xz,P.xf,P.z,P.dk,P.dlines=str(sol.status),np.array(sol.x)/cs_,names,T,nv,nr,sol.iterations,xg,sc,cen,ex,px,psc,pb,vn,vs,B,xz,xf,np.array(sol.z),tuple(dk),dlines
    P.eps=P.v[eps]; P.hist=hist; P.A=A; P.cs=cs_; P.qv=q; P.s_t=s_t; P.F0=F0; P.ke=ke; return P
