# Curated by Paata Ivanisvili
# Search for certificates (floating point, heuristic; nothing in the proof depends on this file).
# Usage: compile verify.cpp first (./verify is called), then  python3 search.py n seconds ; writes certs_n<n>.txt and a state file (restart with the same command).
# ATTENTION: it overwrites certs_n<n>.txt; run it in a copy of this directory.
import warnings; warnings.filterwarnings('ignore')
import numpy as np, sys, os, time, pickle, subprocess, cvxpy as cp
from math import gamma,pi,sqrt
from scipy.optimize import brentq
kap=lambda n: pi**(n/2)/gamma(n/2+1)
gx,gw=np.polynomial.legendre.leggauss(60); T=(gx+1)/2; W=gw/2
def Vlin(I,n):
    if I<=1/n: c=1.0
    elif I>=1: c=0.0
    else: c=brentq(lambda c:(1-(1-c)**n)/(n*c)-I,1e-9,1.0)
    f=(1-c*T)**(n-1); return (W*T*T*f).sum()/(W*f).sum()
def Vflat(I,n):
    a=max(0,(I-1/n)/(1-1/n)); J=a**3/3+(1-a)*(a*a/n+2*a*(1-a)/(n*(n+1))+2*(1-a)**2/(n*(n+1)*(n+2))); return J/I
def nu_lam(n,L=60):
    out=[]; nu=1.0
    for l in range(2,L+1,2):
        nu*=-(l-1)/(n-3+l); out.append((l,nu,l*(l+n-2)))
    return [t for t in out if t[0]>=4]
def nus(n,L): return {l:(nu,la) for l,nu,la in nu_lam(n,L)}
class Prob:
    def __init__(s,n,c1,c2,r,R,pw=None,K=None,near=False,tau=2e-6,J=(.88,.94,1.0,1.05,1.12),DF=None,hatD=0,Ku=6,sl=(1e-4,2e-3),rs=True):
        if pw is None: pw=(-(n-2),(5*n)//2) if n<10 else (n//2,(5*n)//3)
        if K is None: K=16 if n<8 else 22
        if DF is None: DF=((1,1),(-(n-2),1),(-round(1.6*n),1),(1,2),(-n,2),(1,3))+(((n,1),) if n>6 else ())
        if n>=9: DF=((1,1),(n,1))
        s.n,s.c1,s.c2,s.r,s.R,s.pw,s.near,s.tau,s.Ku,s.sl,s.rs=n,c1,c2,r,R,pw,near,tau,Ku,sl,rs
        m0=min(R,1.06*c2); s.t=np.array([r+(m0-r)*(j+.7)/K for j in range(K)]+[m0+(R-m0)*(j+.6)/s.Ku for j in range(s.Ku) if R>m0+.02])
        if near: s.t=np.r_[s.t[s.t<.985],.99]
        s.DF=list(DF); s.tD=np.array([r+(R-r)*(j+.8)/hatD for j in range(hatD)])
        s.om=[((n-1)/(n+2)*x0**-3,3/(n+2)*x0**(n-1)) for x0 in ((1.0,) if near else J)]
        s.a=[n-1,n+2]+list(pw); s.sc=[1.0]+[max(abs(R**a-1),abs(r**a-1)) for a in s.a[1:]]; s.k=len(s.a)
        k=s.k; s.iu=[(i,j) for i in range(k) for j in range(i,k)]; m=len(s.iu); I=dict(T0=0,T1=m,s2=2*m,s3=2*m+k); o=2*m+2*k
        for nm in ('eta','ze','m1','m2','m1b','m2b'): I[nm]=o; o+=1
        I['om']=o; o+=len(s.om); I['G']=o; o+=len(s.t); I['F']=o; o+=len(s.DF); I['H']=o; o+=len(s.tD); I['V']=o; o+=1; s.ix=I; s.N=o
    def parts(s,x,h,c):
        n,k=s.n,s.k; b=c/h; D=1-x/h; p=x**(n-1); W=x**(n+2); g=[(x**a-1)/q for a,q in zip(s.a,s.sc)]; dg=[a*x**a/q for a,q in zip(s.a,s.sc)]
        C=np.zeros((len(x),s.N)); Y=np.zeros_like(C); S=np.zeros_like(C); Z=np.zeros_like(C); I=s.ix
        for q,(i,j) in enumerate(s.iu):
            w=1 if i==j else 2; C[:,I['T0']+q]=w*g[i]*g[j]; Y[:,I['T1']+q]=w*dg[i]*dg[j]
        for i in range(k): C[:,I['s2']+i]=2*(b-1)*g[i]; S[:,I['s3']+i]=-2*b*dg[i]
        C[:,I['eta']]=(b-1)**2; Z[:,I['ze']]=b*b; f=0.0 if s.near else 1.0
        C[:,I['m1']]=-(p-1)*f; C[:,I['m2']]=-(b-1)-(0 if not s.near else (p-1)/(n-1)); C[:,I['V']]=1+c**n-b**n-x**n; C[:,I['m1b']]=-(p-1)*(c-1); C[:,I['m2b']]=-(b-1)*(c-1)
        for j,(a,kk) in enumerate(s.om): C[:,I['om']+j]=(p-a*W-kk)**2
        for j,t in enumerate(s.t): C[:,I['G']+j]=(n-1)*np.maximum(t-x,0)/x; Y[:,I['G']+j]=-1.0*(x<t)
        def addF(col,u,xdu,kk):
            Dk=D**kk; D1=kk*D**(kk-1)*(1-D) if kk>1 else (1-D); C[:,col]=(n-1)*u*Dk/x; Y[:,col]=(xdu*Dk-u*D1)/x; S[:,col]=u*D1/x
        for j,(a,kk) in enumerate(s.DF): addF(I['F']+j,x**a,a*x**a,kk)
        for j,t in enumerate(s.tD): addF(I['H']+j,x*np.maximum(t-x,0),(x*(t-x)-x*x)*(x<t),1)
        rw=1/(1+p*p) if s.rs else np.ones_like(x); q=np.minimum((p-1)**2+n*(b-1)**2+(50*n if s.near else n)*(c-1)**2+(.3*D if s.near else 0),1)
        if s.rs:
            for A_ in (C,Y,S,Z): A_*=rw[:,None]
        return C,Y,S,Z,q
    def geo(s,x,h): return np.maximum(x*x/s.r**2-1,0),np.maximum(s.R**2/h**2-1,0),1-x/h
    def Hmax(s,x): return np.minimum(s.R,s.r**2/x+np.sqrt(np.maximum(0,(1-s.r**2/x**2)*(s.R**2-s.r**2))))
    def value(s,v,x,h,c):
        # maximum over y in [lo,A2], z in [D^2/y,B2], s in [D,sqrt(yz)]
        C,Y,S,Z,q=s.parts(x,h,c); A2,B2,D=s.geo(x,h); K0,Ky,Ks,Kz=C@v,Y@v,S@v,Z@v; kz=np.maximum(-Kz,1e-300); pos=Ks>0; best=None
        lo=np.minimum(D*D/np.maximum(B2,1e-12),A2); ym=np.where(Ky<0,D*np.sqrt(kz/np.maximum(-Ky,1e-300)),A2); y1=np.clip(ym,lo,A2); y1=np.where((D<=1e-12)&(Ky+np.where(pos,Ks**2/(4*kz),0)<=0),0,y1)
        yb=np.where(pos&(Ky<0),np.clip(Ks**2*B2/(4*np.maximum(Ky*Ky,1e-300)),lo,A2),A2); yc=np.where(pos,np.clip(B2*(2*kz/np.maximum(Ks,1e-300))**2,lo,A2),A2)
        for y in (y1,A2,lo,yb,yc):
            z0=np.where(y>0,D*D/np.maximum(y,1e-300),0); z=np.where(pos,np.maximum(z0,np.minimum((Ks/(2*kz))**2*y,np.maximum(B2,z0))),z0); sv=np.where(pos,np.sqrt(y*z),D); u=Ky*y+Ks*sv-kz*z
            if best is None: best=u;Yb,Zb,Sb=y,z,sv
            else: w=u>best; best=np.where(w,u,best);Yb=np.where(w,y,Yb);Zb=np.where(w,z,Zb);Sb=np.where(w,sv,Sb)
        return K0+best,q,(Yb,Zb,Sb)
    def rows(s,x,h,c,y,z,sv):
        C,Y,S,Z,q=s.parts(x,h,c); return C+Y*y[:,None]+S*sv[:,None]+Z*z[:,None],q
    def grid(s,NR,NH,cs,cl=1.5):
        X=[];Hh=[];Cc=[]
        xs=np.unique(np.r_[np.linspace(s.r,s.R,NR),s.t-1e-9,s.t+1e-9,1.0]); g=s.c2-1
        if s.c1<1.03: xs=np.unique(np.r_[xs,1+np.linspace(-.02,.02,9),1+np.linspace(-.004,.004,5)])
        if s.c1<1.003: e=np.sqrt(max(g,1e-9)); xs=np.unique(np.r_[xs,1+e*np.array([-2,-1.4,-1,-.7,-.4,-.2,.2,.4,.7,1,1.4,2]),1+g*np.array([-2,-1,-.5,.5,1,2])])
        xs=xs[(xs>=s.r)&(xs<=s.R)]
        for x in xs:
            H=s.Hmax(x)
            for u in np.r_[np.linspace(0,1,NH)**cl,([1e-4,1e-3,5e-3,.02] if s.c1<1.03 else [])]:
                for c in cs: X.append(x);Hh.append(x+max(H-x,0)*u);Cc.append(c)
        return np.array(X),np.array(Hh),np.array(Cc)
    def solve(s,NR=20,NH=5,rounds=12,ls=None,verbose=False,fine=(120,24),stop=.4,add=250):
        n,k=s.n,s.k; cs=(s.c1,s.c2) if (not s.near) else (1.0,1+(s.c2-1)*.15,1+(s.c2-1)*.5,s.c2)
        X,H,C=s.grid(NR,NH,cs); A2,B2,D=s.geo(X,H); R=[];Q=[]
        for t in (1.0,.35,.1):
            y=A2*t; ok=(D*D<=B2*y+1e-12)|(t==1.0); z=np.where(y>0,D*D/np.maximum(y,1e-300),0); a,q=s.rows(X[ok],H[ok],C[ok],y[ok],z[ok],D[ok]); R.append(a);Q.append(q)
            if t==1.0:
                for zz in (.003,.05,1.):
                    z2=np.minimum(y*zz,B2); w=z2>z; a,q=s.rows(X[w],H[w],C[w],y[w],z2[w],np.sqrt(y*z2)[w]); R.append(a);Q.append(q)
        z0=np.zeros_like(X); w=D<=1e-12; a,q=s.rows(X[w],H[w],C[w],z0[w],z0[w],z0[w]); R.append(a);Q.append(q)
        R=np.vstack(R);Q=np.concatenate(Q); XF,HF,CF=s.grid(fine[0],fine[1],cs,1.3); CC,YY,SS,ZZ,_=s.parts(XF,HF,CF); A2,B2,D=s.geo(XF,HF)
        scal=np.maximum(np.abs(CC).max(axis=0)+np.abs(YY*A2[:,None]).max(axis=0)+np.abs(SS*np.maximum(D,A2*.1)[:,None]).max(axis=0)+np.abs(ZZ).max(axis=0)*.3,1e-9); s.scal=scal
        ls=ls or [4,6,8,10,12,14,16,18,20,22,26,30,36,44,54,66,80,100,130,170,230,320,500,1000]; al=nus(n,max(ls)+4)
        def sym(x,o):
            M=[[None]*k for _ in range(k)]
            for q,(i,j) in enumerate(s.iu): M[i][j]=M[j][i]=x[o+q]
            return M
        s.nr=[]
        for it in range(rounds):
            x=cp.Variable(s.N); eps=cp.Variable(); u=cp.multiply(x,1/scal); I=s.ix; T0,T1=sym(u,I['T0']),sym(u,I['T1'])
            def M(nu,la,add=0,drop=False):
                idx=[i for i in range(k) if not(drop and i==1)]
                return cp.bmat([[T0[i][j]+la*T1[i][j]+(nu*u[I['s2']+j]+la*nu*u[I['s3']+j] if i==0 else 0)+(nu*u[I['s2']+i]+la*nu*u[I['s3']+i] if j==0 else 0)+((u[I['eta']]*nu*nu+u[I['ze']]*la*nu*nu+add) if i==j==0 else 0) for j in idx] for i in idx])
            lin=(R/scal)@x+cp.multiply(Q,eps)<=0
            cons=[lin,cp.norm1(x)<=1,x[I['om']:]>=0,x[I['ze']]<=-1e-4]
            for l in ls: nu,la=al[l]; cons.append(M(nu,la)/max(1,la/60)>>1e-6*np.eye(k))
            cons.append(M(-1/(n-1),2*n,add=cp.sum(u[I['om']:I['om']+len(s.om)]),drop=True)>>1e-7*np.eye(k-1))
            cons.append(cp.bmat([[T0[i][j] for j in range(1,k)] for i in range(1,k)])>>1e-7*np.eye(k-1)); cons.append(cp.bmat(T1)>>s.tau*np.eye(k))
            cons.append(x[I['V']]==0)
            if s.near:
                th=cp.Variable(nonneg=True); xx=np.array([1.0]); C1,Y1,S1,Z1,_=s.parts(xx,xx,np.array([1.0])); dl=1e-6; C2,_,_,_,_=s.parts(xx,xx/(1-dl),np.array([1.0])); dC=(C2[0]-C1[0])/dl
                cons+=[cp.quad_over_lin((S1[0]/scal)@x+th,4*(-(Z1[0]/scal)@x))<=-(Y1[0]/scal)@x-s.sl[0],(dC/scal)@x-th<=-s.sl[1]]
                cons+=[x[I['m2']]==0]
            pr=cp.Problem(cp.Maximize(eps),cons)
            try: pr.solve(solver=cp.CLARABEL)
            except Exception as ex: return -9,None
            if x.value is None: return -9,None
            v=x.value/scal; val,q,(y,z,sv)=s.value(v,XF,HF,CF); m=-(val/np.maximum(q,1e-9)); m[q<1e-7]=9; s.nr.append(len(R))
            if verbose: print("   round %d rows %d eps %.6f (%s); fine-grid margin %.6f"%(it,len(R),eps.value,pr.status,m.min()),flush=True)
            s.v=v; s.eps=float(eps.value); s.fm=float(m.min())
            if m.min()>stop*eps.value and eps.value>0 or it==rounds-1 or eps.value<-1e-5 and s.eps<0 and it>1: break
            oo=np.argsort(m); bad=oo[:add//2]; bx=np.round((XF-s.r)/(s.R-s.r)*50).astype(int)*100+np.round((CF-s.c1)/max(s.c2-s.c1,1e-9)*10).astype(int); _,fi=np.unique(bx[oo],return_index=True); bad=np.unique(np.r_[bad,oo[fi],oo[np.minimum(fi+1,len(oo)-1)]]); bad=bad[m[bad]<eps.value*.9]
            keep=np.array(lin.dual_value).ravel(); sl=-((R/scal)@x.value+Q*eps.value); kp=(sl<np.quantile(sl,.6))|(keep>1e-7*keep.max()); R=R[kp];Q=Q[kp]
            a,q2=s.rows(XF[bad],HF[bad],CF[bad],y[bad],z[bad],sv[bad]); R=np.vstack([R,a]);Q=np.r_[Q,q2]
        return s.fm,s.v
    def desc(s):
        I=s.ix; w=s.v*s.scal; return "F %s hats %.3f hD %.3f om %.3f Z %.4f V %.3f m2 %.4f T1 %.4f tau %.4f"%(np.round(w[I['F']:I['F']+len(s.DF)],4),w[I['G']:I['G']+len(s.t)].sum(),w[I['H']:].sum(),w[I['om']:I['G']].sum(),-w[I['ze']],w[I['V']],w[I['m2']],np.abs(w[I['T1']:I['s2']]).sum(),np.abs(w[I['s3']:I['eta']]).sum())

def certtext(P,v,c1=None,c2=None,r=None,R=None):
    k=P.k; I=P.ix; sc=np.array(P.sc); T0=np.zeros((k,k));T1=np.zeros((k,k))
    for q,(i,j) in enumerate(P.iu): T0[i,j]=T0[j,i]=v[I['T0']+q]/(sc[i]*sc[j]); T1[i,j]=T1[j,i]=v[I['T1']+q]/(sc[i]*sc[j])
    s2=v[I['s2']:I['s2']+k]/sc; s3=v[I['s3']:I['s3']+k]/sc; f=lambda a:' '.join(repr(float(x)) for x in np.ravel(a))
    om=[(a,0.0 if P.near else 1-a-kk,max(v[I['om']+j],0.0)) for j,(a,kk) in enumerate(P.om)]; om=[o for o in om if o[2]*P.scal[I['om']]>1e-9]
    ha=[(t,max(v[I['G']+j],0.0)) for j,t in enumerate(P.t)]; ha=[h for h in ha if h[1]*P.scal[I['G']]>1e-9]; fa=[(a,kk,max(v[I['F']+j],0.0)) for j,(a,kk) in enumerate(P.DF)]; fa=[h for h in fa if h[2]*P.scal[I['F']]>1e-9]
    c1=P.c1 if c1 is None else c1; c2=P.c2 if c2 is None else c2; r=P.r if r is None else r; R=P.R if R is None else R
    s="%d %d %d %d %d %d\n"%(P.n,k,int(bool(P.near)),len(om),len(ha),len(fa)); s+=f([c1,c2,r,R])+"\n"+' '.join(str(a) for a in P.a)+"\n"+f(T0)+"\n"+f(T1)+"\n"+f(s2)+"\n"+f(s3)+"\n"
    z=P.near; s+=f([v[I['eta']],-v[I['ze']],0.0 if z else v[I['m1']],0.0 if z else v[I['m2']],v[I['m1b']],v[I['m2b']]])+"\n"+''.join(f(o)+"\n" for o in om)+''.join(f(h)+"\n" for h in ha)+''.join("%d %d %r\n"%(a,kk,float(w)) for a,kk,w in fa)
    return s
def run(texts,maxc=200000,timeout=600):
    p=subprocess.run(['./verify',str(maxc)],input='\n'.join(texts),capture_output=True,text=True,timeout=timeout); return p.stdout
SAFE=1e-9
def vlin(I,n):  return 1/3 if I>=1 else Vlin(I,n)
def Lmax_vec(n,v0,R):
    xi=np.linspace(.35,.995,90); a,b,d=n-1,n,n+2     # scaled by R: x=R*t
    M=np.zeros((len(xi),3,3)); M[:,0]=np.c_[np.ones_like(xi),xi**a,xi**b]; M[:,1]=np.c_[0*xi,a*xi**(a-1),b*xi**(b-1)]; M[:,2]=[1,1,1]
    s=np.linalg.solve(M,np.c_[xi**d,d*xi**(d-1),0*xi+1][...,None])[...,0]     # A,B,C for R=1 ; for R: A R^d, B R^(d-a), C R^(d-b)
    return lambda v0,R: (s[:,0]*R**d+s[:,1]*R**(d-a)+s[:,2]*R**(d-b)*v0).min()
def cells(n,c1,c2,dv=.003,dw=.003):
    chiB=kap(n-1)/kap(n); LM=Lmax_vec(n,1,1); out=[]; v=1.0
    while v<c2**n and v*np.sqrt(3/(n+2))<=1:
        v2=min(v+dv,c2**n); Imax=v2/(2*chiB*c1); Imin=v/(2*chiB*c2)
        if Imax>=1/n and Imin<=1:
            Vl=vlin(Imax*(1+1e-12),n)*(1+SAFE); Vf=Vflat(max(Imin*(1-1e-12),1/n),n)*(1-SAFE); w=0.0
            while True:
                w2=w+dw; r=np.sqrt((1+w)*v*v/(n+2)/Vl); R=np.sqrt((1+w2)*v2*v2/(n+2)/Vf)
                if r>1+SAFE: break
                if R>=c1-SAFE and (1+w)*v**3<=LM(v2,R)*(1+3e-4): out.append((r,R,v,w))
                w=w2
        v=v2
    return np.array(out).reshape(-1,4)
NODES=[1.004,1.010,1.017,1.026,1.037,1.049,1.062,1.076,1.09,1.105,1.12,1.14,1.16,1.18,1.2,1.225,1.25,1.28,1.31,1.34,1.38,1.42,1.46,1.5,1.55,1.6,1.65,1.7,1.76,1.82,1.88,1.94,2.0,2.06,2.12,2.18,2.24,2.3,2.4]
def ratio_max(n):
    I=np.linspace(1/n,1,4001); return max(np.sqrt(vlin(i,n)/Vflat(i,n)) for i in I)
class Cover:
    def __init__(s,n,tag,tmax=250,**kw):
        s.n,s.tag,s.kw=n,tag,kw; s.fn='state_%s.pkl'%tag; s.t0=time.time(); s.tmax=tmax; s.cend=ratio_max(n)+1e-3
        if os.path.exists(s.fn): s.__dict__.update(pickle.load(open(s.fn,'rb')))
        else: s.done=[]; s.pool=[]; s.c=1.0; s.queue=[]; s.fail=[]; s.nsdp=0; s.nver=0
    def save(s): pickle.dump({k:getattr(s,k) for k in ('done','pool','c','queue','fail','nsdp','nver')},open(s.fn,'wb'))
    def tryv(s,c1,c2,r,R,cand):
        near=c1==1.0
        for (P,v) in cand:
            tx=certtext(P,v,c1,c2,r,R); o=run([tx],maxc=4000000 if near else 60000); s.nver+=1
            if ': VERIFIED' in o: return tx
        return None
    def item(s,c1,c2,C,depth=0):
        r,R=C[:,0].min()-1e-12,C[:,1].max()+1e-12; near=(c1==1.0)
        cand=[q for q in s.pool if bool(q[0].near)==near and q[0].r<=r+.004 and q[0].R>=R-.004 and q[0].c1<=c1+1e-9 and q[0].c2>=c1-.03]
        cand=sorted(cand,key=lambda q:abs(q[0].r-r)+abs(q[0].R-R)+abs(q[0].c1-c1))[:(2 if near else 4)]
        a=s.tryv(c1,c2,r,R,cand)
        if a is None:
            P=Prob(s.n,c1,c2,r-.001,R+.001,near=near,**s.kw); m,v=P.solve(); s.nsdp+=1
            if v is not None and m>0:
                a=s.tryv(c1,c2,r,R,[(P,v)])
                if a: s.pool.append((P,v))
        if a: s.done.append((c1,c2,r,R,a)); return True
        rr=C[:,0].max()-C[:,0].min()
        if rr>.004 and depth<4:
            md=(C[:,0].max()+C[:,0].min())/2; A,B=C[C[:,0]<=md],C[C[:,0]>md]; return all([s.item(c1,c2,q,depth+1) for q in (A,B) if len(q)])
        if c2-c1>.002 and depth<7:
            cm=(c1+c2)/2; ok=True
            for a1,a2 in ((c1,cm),(cm,c2)):
                Q=cells(s.n,a1,a2); Q=Q[(Q[:,0]>=r-1e-9)&(Q[:,0]<=C[:,0].max()+.004)] if len(Q) else Q
                if len(Q): ok=s.item(a1,a2,Q,depth+3) and ok
            s.split=getattr(s,'split',[])+[(c1,cm,c2)]
            if ok: return True
        s.fail.append((c1,c2,float(r),float(R))); print("   FAILED",(c1,c2,float(r),float(R)),flush=True); return False
    def work(s):
        n=s.n
        if s.fail: s.queue=[(a,b,np.array([[r+1e-12,R-1e-12,0,0]])) for a,b,r,R in s.fail]+s.queue; s.fail=[]
        while True:
            if not s.queue:
                if s.c>=s.cend: print("END reached c=%.4f"%s.c); break
                c1=s.c; c2=[a for a in NODES if a>c1+1e-9][0]; C=cells(n,c1,c2); s.c=c2
                if len(C)==0: s.done.append((c1,c2,None,None,None)); continue
                dr=(.012 if c1<1.03 else .025)*(1.6 if n>=10 else 1); lo=C[:,0].min(); k=np.floor((C[:,0]-lo)/dr).astype(int); s.queue=[(c1,c2,C[k==i]) for i in np.unique(k)]; s.save()
            q=s.queue.pop(0); s.item(*q); s.save()
            if time.time()-s.t0>s.tmax: break
        print("n=%d: covered up to c=%.4f (queue %d), certificates %d, sdp solves %d, verifications %d, failures %d, %.0fs"%(n,s.c,len(s.queue),len(s.done),s.nsdp,s.nver,len(s.fail),time.time()-s.t0),flush=True)
        T=[q[4] for q in s.done if q[4]]; open('certs_%s.txt'%s.tag,'w').write('# Curated by Paata Ivanisvili\n'+''.join(T))
if __name__=="__main__":
    n=int(sys.argv[1]); kw=eval(sys.argv[3]) if len(sys.argv)>3 else {}
    Cover(n,'n%d'%n,tmax=float(sys.argv[2]),**kw).work()
