# Curated by Paata Ivanisvili
# Search for multipliers (semidefinite programming, floating point; not part of the proof): scaled basis, terms of Lemma 1, free sigma>=0, cutting planes in (rho,D,c,w).
#   sol(n,pw,dom,mode): dom=(c1,c2,v1,v2,w1,w2);  mode 'corner' (c1=1, certificate zero at the ball), 'strip' (one-sided, homogeneous near the ball), 'box'
import sys, os, json, copy, time, warnings
import numpy as np, cvxpy as cp
from math import sqrt
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D_,'..','code_blind_A2')); sys.path.insert(0,D_)
from search import lam, T, qe, gn, rlo, Rhi
from search3 import lmi
import verify3 as V3
warnings.filterwarnings('ignore')
def Hmax(r,R,x): return min(R,(r*r+sqrt(max(0,(x*x-r*r)*(R*R-r*r))))/x)
def pows(n): return [n-1,n+2,-(n-2),int(2.5*n)]
def pairs(n): return [(1,1),(-(n-2),1),(-int(1.6*n),1),(1,2),(-n,2),(1,3)]+([(n,1)] if n>=7 else [])
def ranges(n,dom,mode='box'):
    c1,c2,v1,v2,w1,w2=dom
    if mode=='band': return v1,v2
    if mode=='slab': return rlo(n,c1,v1,w1*v1**3),Rhi(n,c2,v2,w2*v2**3)
    return rlo(n,c1,v2,w1),Rhi(n,c2,v1,w2)
def wbar(dom,mode='slab'):
    if mode=='band': return 1.
    return float(np.sqrt(dom[4]*dom[2]**3*dom[5]*dom[3]**3))
def grid0(n,dom,mode,NR,NH,near=False):
    c1,c2,v1,v2,w1,w2=dom; r,R=ranges(n,dom,mode); xs=np.concatenate([r+(R-r)*np.linspace(0,1,NR)**1.1,r+(R-r)*np.array([.002,.008,.02])])
    if mode in ('corner','strip'): xs=np.concatenate([xs,1-np.array([.1,.06,.03,.015,.008,.005,.003,.0015]),1+np.array([0,.0015,.003,.005,.008,.015,.02,.03,.04,.06,.08,.1])])
    xs=np.unique(xs); xs=xs[(xs>=r)&(xs<=R)]; P=[]
    for x in xs:
        Dm=1-x/Hmax(r,R,x); Ds=Dm*np.linspace(0,1,NH)**1.4
        if mode in ('corner','strip'): Ds=np.unique(np.concatenate([Ds,[z for z in (.001,.003,.007) if z<Dm]]))
        for D in Ds: P.append((x,D))
    P=np.array(P); cs=np.linspace(c1,c2,3) if mode in ('corner','strip') else sorted({c1,c2}); ws=[1.] if mode in ('corner','strip') else sorted({w1,w2}) if mode=='box' else [wbar(dom,mode)]
    return np.concatenate([np.c_[P,np.full(len(P),c),np.full(len(P),w)] for c in cs for w in ws])
def lin(n,pw,s,rho,D,c,w,ts,wt,mode):
    """coefficient arrays of I0, Y, S in the unknowns (scaled basis)"""
    m=len(pw); b=c*(1-D)/rho; iu=[(i,j) for i in range(m) for j in range(i,m)]; g=np.stack([(rho**float(q)-(w if q==n+2 and mode in ('box','slab','band') else 1.))/z for q,z in zip(pw,s)],1); dg=np.stack([q*rho**float(q)/z for q,z in zip(pw,s)],1); two=lambda X:np.stack([X[:,i]*X[:,j]*(1 if i==j else 2) for i,j in iu],1)
    L=np.stack([rho**(n-1.)-1,b-1,rho**(n+2.)-(w if mode in ('box','slab','band') else 1.),rho**float(n)-(0 if mode in ('box','slab','band') else 1.)],1); Dk=lambda k:D**k if k else np.ones(len(D))
    T0=np.stack([(n-1)*rho**(a-1.)*Dk(k) for a,k in wt],1); T1=np.stack([rho**(a-1.)*(a*Dk(k)-k*Dk(k-1)*(1-D)) for a,k in wt],1); T2=np.stack([k*rho**(a-1.)*Dk(k-1)*(1-D) for a,k in wt],1)
    return dict(b=b,g=g,dg=dg,G2=two(g),DG=two(dg),L=L,T0=T0,T1=T1,T2=T2,K0=np.stack([(n-1)*np.maximum(x-rho,0)/rho for x in ts],1),K1=np.stack([(rho<x-1e-12)*1. for x in ts],1),iu=iu)
def sol(n,dom,mode,pw=None,pts=None,W=(.5,.5,.3,1.),NR=24,NH=8,wt=None,ts=None,mm=1e-3,nbx=(.0031,.0011),a0=3e-3,kap=.15,tcap=None,gmin=1e-3,eps=1e-6,smax=1.,th2=False,TH=None):
    TH=TH or V3.TH
    pw=pw or pows(n); wt=wt or pairs(n); m=len(pw); c1,c2,v1,v2,w1,w2=dom; r,R=ranges(n,dom,mode)
    if r>=1 or R<=1: return 'empty',None
    if pts is None: pts=grid0(n,dom,mode,NR,NH)
    rho,D,c,w=pts.T; h=rho/(1-D); near=mode in ('corner','strip'); slab=mode in ('slab','band'); band=mode=='band'; cor=mode=='corner'
    if near:
        Wt=W[0]*(rho-1)**2+W[1]*(h-1)**2+W[2]*D+W[3]*((c-1)**2 if cor else (c-1)*(c2-1)); k=Wt>1e-9; rho,D,c,w,Wt=[z[k] for z in (rho,D,c,w,Wt)]
    else: Wt=np.ones(len(rho))
    if ts is None: ts=[z for z in np.linspace(r+.15*(min(1,R)-r),.96,5)] if near else list(r+(R-r)*np.linspace(.15,1,5))
    ts=np.array(ts); s=np.ones(m); g=[np.abs(rho**float(q)-1).max() for q in pw]; i0=pw.index(n-1); s=np.array([z/g[i0] for z in g])
    F=lin(n,pw,s,rho,D,c,w,ts,wt,mode); K=len(rho); iu=F['iu']; b=F['b']
    A=cp.Variable((m,m),symmetric=True); B=cp.Variable((m,m),symmetric=True); d=cp.Variable(m); e=cp.Variable(m); be=cp.Variable(); ga=cp.Variable(); l=cp.Variable(4); lc=cp.Variable(2); mw=cp.Variable(); mb=cp.Variable(m-1); m0=cp.Variable(); t=cp.Variable(); kj=cp.Variable(len(ts),nonneg=True); wj=cp.Variable(len(wt),nonneg=True); tau=cp.Variable(K,nonneg=True); sg=cp.Variable(K,nonneg=True); s0=cp.Variable(nonneg=True); mv=cp.Variable(); q=1/Wt; Ym=rho**2/r**2-1; Lsc=np.array([1,1,max(1,R**(n+2.)/10),max(1,R**float(n)/10)])
    Av=cp.hstack([A[i,j] for i,j in iu]); Bv=cp.hstack([B[i,j] for i,j in iu]); Q=lambda M:M*q[:,None]
    B2=np.maximum(R*R*(1-D)**2/rho**2-1,0); t2=cp.Variable(K,nonneg=True)
    U=Q(F['G2'])@Av+Q((b-1)[:,None]*F['g'])@d+be*((b-1)**2*q)+Q(F['L']/Lsc)@l+Q(F['K0'])@kj+Q(F['T0'])@wj-cp.multiply(D*q,sg)+cp.multiply(Ym,tau)+(cp.multiply(B2*q,t2) if th2 else 0)
    if near: U=U+Q(F['L'][:,:2]*(c-1)[:,None])@lc
    else: U=U+mv+mw
    if slab: U=U+Q(F['L'][:,:2]*(c-1)[:,None])@lc
    if band: U=U+F['g'][:,1:]@mb+m0
    nb=((np.abs(rho-1)<nbx[0])&(D<nbx[1])) if cor else np.zeros(K,bool)
    Y=F['DG']@Bv-F['K1']@kj+F['T1']@wj; S=(b[:,None]*F['dg'])@e-F['T2']@wj; Zm=-ga*b**2+(t2 if th2 else 0); X=cp.multiply(Wt,tau)-Y-mm*nb
    cons=[U<=-t,X>=0,cp.SOC(X+Zm,cp.vstack([S-sg,X-Zm]),axis=0),ga<=-gmin,sg<=smax]+([t2<=TH] if th2 else [])
    if tcap: cons.append(t<=tcap)
    if near: cons+=[l[2]>=0,l[3]>=0]
    elif band: cons+=[l[2]>=0,l[3]>=0,mv==-l[3]/Lsc[3],mw==l[2]/Lsc[2]*(1-w1),cp.bmat([[A[1:,1:],cp.reshape(mb/2,(m-1,1),order='C')],[cp.reshape(mb/2,(1,m-1),order='C'),cp.reshape(m0,(1,1),order='C')]])-1e-7*np.eye(m)>>0,cp.norm(mb,'inf')<=1]
    else: cons+=[mv>=-l[3]/Lsc[3]*v1,mv>=-l[3]/Lsc[3]*v2]+([lc==0,mw==0] if not slab else [mw>=l[2]/Lsc[2]*(wbar(dom)-z) for z in (w1*v1**3,w2*v2**3)])
    if near and not cor: cons+=[l[1]==(n-1)*l[0]+(n+2)*l[2]/Lsc[2]+n*l[3]/Lsc[3]]
    if cor:
        ii=np.where(nb)[0]; cons+=[l[1]==(n-1)*l[0]+(n+2)*l[2]/Lsc[2]+n*l[3]/Lsc[3],sg[ii]==s0,tau[ii]==0,l[1]<=0,(n-1)*sum(wj[i] for i,(a,ka) in enumerate(wt) if ka==1)-l[1]-s0<=-a0]
        de=1e-3; xx=np.array([1+de,1-de,1.,1.,1.,1+de,1-de]); cc=np.array([1.,1.,1+de,1-de,1.,1+de,1-de]); f=lin(n,pw,s,xx,0*xx,cc,None,ts,wt,mode); v=(f['G2']@Av+((f['b']-1)[:,None]*f['g'])@d+be*(f['b']-1)**2+(f['L']/Lsc)@l+(f['L'][:,:2]*(cc-1)[:,None])@lc)/de**2
        Fxx=(v[0]+v[1]-2*v[4])/2; Fcc=(v[2]+v[3]-2*v[4])/2; Fxc=(v[5]+v[6]-2*v[4])/2-Fxx-Fcc; cons.append(cp.bmat([[Fxx,Fxc/2],[Fxc/2,Fcc]])+kap*np.eye(2)<<0)
    cons+=lmi(n,pw,A,B,d,e,be,ga,near or slab,eps=eps); cons+=[cp.norm(cp.hstack([Av,d,cp.reshape(be,(1,),order='C'),l]),'inf')<=1,cp.norm(lc,'inf')<=8]
    pr=cp.Problem(cp.Maximize(t),cons)
    try: pr.solve(solver='CLARABEL')
    except Exception: return None,pts
    if t.value is None: return None,pts
    lv=l.value/Lsc; S2=np.outer(s,s)
    x=dict(n=n,pw=pw,t=float(t.value),A=(A.value/S2).tolist(),B=(B.value/S2).tolist(),d=(d.value/s).tolist(),e=(e.value/s).tolist(),be=float(be.value),ga=float(ga.value),l=lv.tolist(),k=np.maximum(kj.value,0).tolist(),ts=ts.tolist(),w=np.where(wj.value<1e-10,0,wj.value).tolist(),wt=[list(z) for z in wt],smax=smax,th2=th2,TH=TH)
    if near:
        x.update(near=True,gam=x['ga'],ga=0,lc=lc.value.tolist(),c0=c2,wm=w2,w1=w1); x['l'][2]=max(0.,x['l'][2]); x['l'][3]=max(0.,x['l'][3])
        if cor: x['sig0']=float(s0.value)
        else: x['c1']=c1
    elif band: x.update(band=list(dom[:4]),wl=w1,near=True,gam=x['ga'],ga=0,lc=lc.value.tolist(),mb=(mb.value/s[1:]).tolist(),m0=float(m0.value)); x['l'][2]=max(0.,x['l'][2]); x['l'][3]=max(0.,x['l'][3])
    elif slab: x.update(slab=list(dom),wbar=wbar(dom),near=True,gam=x['ga'],ga=0,lc=lc.value.tolist())
    else: x['box']=list(dom)
    return x,pts
def val(x,dom,rho,D,c,w,mode):
    """U (with the best sigma) at points"""
    n=x['n']; pw=x['pw']; F=lin(n,pw,np.ones(len(pw)),rho,D,c,w,np.array(x['ts']),x['wt'],mode); r,R=ranges(n,dom,mode); Av=np.array([(x['A'][i][j]+x['A'][j][i])/2 for i,j in F['iu']]); Bv=np.array([(x['B'][i][j]+x['B'][j][i])/2 for i,j in F['iu']]); b=F['b']; ga=x['gam'] if mode!='box' else x['ga']; kj=np.array(x['k']); wj=np.array(x['w'])
    I0=F['G2']@Av+(b-1)*(F['g']@np.array(x['d']))+x['be']*(b-1)**2+F['L']@np.array(x['l'])+F['K0']@kj+F['T0']@wj+(max(-x['l'][3]*dom[2],-x['l'][3]*dom[3]) if mode in ('box','slab') else 0)+(F['g'][:,1:]@np.array(x['mb'])+x['m0']-x['l'][3]+x['l'][2]*(1-x['wl']) if mode=='band' else 0)+((F['L'][:,:2]*(c-1)[:,None])@np.array(x['lc']) if mode!='box' else 0)+(max(x['l'][2]*(x['wbar']-z) for z in (dom[4]*dom[2]**3,dom[5]*dom[3]**3)) if mode=='slab' else 0); Y=F['DG']@Bv-F['K1']@kj+F['T1']@wj; S=b*(F['dg']@np.array(x['e']))-F['T2']@wj; Z=-ga*b**2; Ym=np.maximum(rho**2/r**2-1,1e-12); best=np.full(len(rho),1e99)
    if x.get('th2'):
        B2=np.maximum((R*(1-D)/rho)**2-1,1e-9); N=np.maximum(-Y,0); sc=np.clip(S,0,x['smax'])
        for th in (0*Z,D**2*N/B2**2-Z,np.abs(S-sc)*np.sqrt(Ym/B2)/2-Z,(S-sc)**2/(4*np.maximum(N,1e-12))-Z):
            th=np.clip(th,0,x.get('TH',V3.TH)); z=Z+th
            for sg in (S+2*z*D/Ym,S+2*np.sqrt(N*z)): sg=np.clip(sg,0,x['smax']); best=np.minimum(best,I0+th*B2-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*z)))
    for sg in (S+2*Z*D/Ym,S+np.sqrt(np.maximum(-Y,0)*4*Z),0*S,S):
        sg=np.clip(sg,0,x['smax']); best=np.minimum(best,I0-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*Z)))
    return best
def fine(n,dom,mode,NR=110,NH=40):
    c1,c2,v1,v2,w1,w2=dom; r,R=ranges(n,dom,mode); xs=np.unique(np.concatenate([np.linspace(r,R,NR),r+(R-r)*np.geomspace(1e-5,.03,14)]))
    if mode in ('corner','strip'): z=np.geomspace(3e-4,.15,34); xs=np.unique(np.concatenate([xs,1-z,1+z,[1.]])); xs=xs[(xs>=r)&(xs<=R)]
    P=[]
    for x in xs:
        Dm=1-x/Hmax(r,R,x); Ds=Dm*np.linspace(0,1,NH)
        if mode in ('corner','strip'): Ds=np.unique(np.concatenate([Ds,[z for z in np.geomspace(1e-5,.2,30) if z<Dm]]))
        P+=[(x,D) for D in Ds]
    P=np.array(P); cs=np.linspace(c1,c2,4) if mode in ('corner','strip') else sorted({c1,(c1+c2)/2,c2}); ws=[1.] if mode in ('corner','strip') else sorted({w1,w2}) if mode=='box' else [wbar(dom,mode)]; return np.concatenate([np.c_[P,np.full(len(P),c),np.full(len(P),w)] for c in cs for w in ws])
def cut(n,dom,mode,rounds=4,W=(.5,.5,.3,1.),log=False,want=.4,**kw):
    """solve, evaluate on a fine grid, add the worst points, repeat; returns the certificate and max U/W on the fine grid"""
    x,pts=sol(n,dom,mode,W=W,**kw)
    if not isinstance(x,dict): return x,None
    if x['t']<=0: return x,None
    P=fine(n,dom,mode); rho,D,c,w=P.T; h=rho/(1-D); Wt=np.ones(len(P)) if mode in ('box','slab','band') else W[0]*(rho-1)**2+W[1]*(h-1)**2+W[2]*D+W[3]*((c-1)**2 if mode=='corner' else (c-1)*(dom[1]-1)); k=Wt>1e-12; P=P[k]; Wt=Wt[k]; rho,D,c,w=P.T; best=None
    for it in range(rounds):
        u=val(x,dom,rho,D,c,w,mode)/Wt; m=u.max()
        if log: print('   round',it,'t %.6f'%x['t'],'max U/W %.6f'%m,'at',P[u.argmax()],'points',len(pts),flush=True)
        if best is None or m<best[1]: best=(x,m)
        if m<-want*x['t'] or it==rounds-1: break
        i=np.where(u>-.7*x['t'])[0]; i=i[np.argsort(-u[i])]; new=[]
        for j in i:
            z=P[j]
            if all(abs(z[0]-y[0])>.004+.15*abs(z[0]-1)*(mode in ('corner','strip')) or abs(z[1]-y[1])>.004+.2*z[1] or abs(z[2]-y[2])>1e-9 or z[3]!=y[3] for y in new): new.append(z)
            if len(new)>=60: break
        pts=np.concatenate([pts,new]); x2,pts=sol(n,dom,mode,pts=pts,W=W,**kw)
        if not isinstance(x2,dict) or x2['t']<=0: 
            if log: print('   after cuts t=',None if not isinstance(x2,dict) else x2['t'])
            break
        x=x2
    return best
