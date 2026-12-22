# Curated by Paata Ivanisvili
# Search for certificates (floating point, heuristic; nothing in the proof depends on this file). Format: constructor_A2.md, Section 5.
# Usage: compile verify.cpp first (./verify is called), then  python3 search.py n seconds
import warnings; warnings.filterwarnings('ignore')
import numpy as np, sys, time, os, pickle, subprocess, cvxpy as cp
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
    def __init__(s,n,c1,c2,r,R,pw=(-3,12),K=16,near=False,useH=False,tau=1e-5,J=(.88,.94,1.0,1.05,1.12)):
        s.n,s.c1,s.c2,s.r,s.R,s.pw,s.K,s.near,s.useH,s.tau=n,c1,c2,r,R,pw,K,near,useH,tau
        s.t=np.array([r+(R-r)*(j+.5)/K for j in range(K)])
        if near: s.t=np.sort(np.r_[s.t[s.t<.985],np.linspace(.99,1.0,1)])     # hats must vanish for rho>=1
        s.om=[((n-1)/(n+2)*x0**-3,3/(n+2)*x0**(n-1)) for x0 in ((1.0,) if near else J)]
        # g_0=p-1, g_1=W-1, g_i=rho^a-1 ; scaled
        s.a=[n-1,n+2]+list(pw); s.sc=[1.0]+[max(abs(R**a-1),abs(r**a-1)) for a in s.a[1:]]; s.k=len(s.a)
        k=s.k; s.iu=[(i,j) for i in range(k) for j in range(i,k)]; m=len(s.iu)
        s.ix=dict(T0=0,T1=m,s2=2*m,s3=2*m+k,eta=2*m+2*k,ze=2*m+2*k+1,m1=2*m+2*k+2,m2=2*m+2*k+3,m1b=2*m+2*k+4,m2b=2*m+2*k+5,om=2*m+2*k+6); s.ix['G']=s.ix['om']+len(s.om); s.ix['H']=s.ix['G']+len(s.t); s.N=s.ix['H']+(len(s.t) if useH else 0)
    def parts(s,x,h,c):
        """columns of constant part, y-part, s-part, z-part"""
        n,k=s.n,s.k; b=c/h; p=x**(n-1); W=x**(n+2); g=[(x**a-1)/q for a,q in zip(s.a,s.sc)]; dg=[a*x**a/q for a,q in zip(s.a,s.sc)]
        C=np.zeros((len(x),s.N)); Y=np.zeros_like(C); S=np.zeros_like(C); Z=np.zeros_like(C); I=s.ix
        for q,(i,j) in enumerate(s.iu):
            w=1 if i==j else 2; C[:,I['T0']+q]=w*g[i]*g[j]; Y[:,I['T1']+q]=w*dg[i]*dg[j]
        for i in range(k): C[:,I['s2']+i]=2*(b-1)*g[i]; S[:,I['s3']+i]=-2*b*dg[i]
        C[:,I['eta']]=(b-1)**2; Z[:,I['ze']]=b*b; f=0.0 if s.near else 1.0
        C[:,I['m1']]=-(p-1)*f; C[:,I['m2']]=-(b-1)*f; C[:,I['m1b']]=-(p-1)*(c-1); C[:,I['m2b']]=-(b-1)*(c-1)
        for j,(a,kk) in enumerate(s.om): C[:,I['om']+j]=(p-a*W-kk)**2
        for j,t in enumerate(s.t):
            C[:,I['G']+j]=(n-1)*np.maximum(t-x,0)/x; Y[:,I['G']+j]=-1.0*(x<t)
            if s.useH: C[:,I['H']+j]=(n-1)*np.maximum(t-h,0)/x; S[:,I['H']+j]=-(h/x)*(h<t)
        q=np.minimum((p-1)**2+n*(b-1)**2+n*(c-1)**2,1)
        return C,Y,S,Z,q
    def geo(s,x,h): return np.maximum(x*x/s.r**2-1,0),np.maximum(s.R**2/h**2-1,0),1-x/h
    def Hmax(s,x): return np.minimum(s.R,s.r**2/x+np.sqrt(np.maximum(0,(1-s.r**2/x**2)*(s.R**2-s.r**2))))
    def value(s,v,x,h,c):
        C,Y,S,Z,q=s.parts(x,h,c); A2,B2,D=s.geo(x,h); K0,Ky,Ks,Kz=C@v,Y@v,S@v,Z@v; kz=np.maximum(-Kz,1e-300)
        # U = min_{th>=0} A2*[Ky+(Ks+th)^2/(4kz)]_+ - th*D
        th1=2*kz*D/np.maximum(A2,1e-12)-Ks; th2=np.where(Ky<0,2*np.sqrt(np.maximum(-Ky,0)*kz),0)-Ks
        best=None
        for th in (th1,th2,-Ks,0*Ks):
            th=np.maximum(th,0); u=A2*np.maximum(Ky+(Ks+th)**2/(4*kz),0)-th*D
            best=u if best is None else np.minimum(best,u)
        # maximizer (y,z,s)
        ys=np.where(Ky<0,D*np.sqrt(kz/np.maximum(-Ky,1e-300)),A2); y=np.clip(ys,D*D/np.maximum(B2,1e-12),A2); pos=(Ks>0)
        y=np.where((D<=1e-12)&(Ky+np.where(pos,Ks**2/(4*kz),0)<=0),0,y); y=np.where((D<=1e-12)&(Ky+np.where(pos,Ks**2/(4*kz),0)>0),A2,y)
        z=np.where(y>0,D*D/np.maximum(y,1e-300),0); zs=(Ks/(2*kz))**2*y; z=np.where(pos&(zs>z),zs,z); sv=np.where(pos,np.sqrt(y*z),D)
        return K0+best,q,(y,z,sv)
    def rows(s,x,h,c,y,z,sv):
        C,Y,S,Z,q=s.parts(x,h,c); return C+Y*y[:,None]+S*sv[:,None]+Z*z[:,None],q
    def grid(s,NR,NH,cs,cl=1.5):
        X=[];Hh=[];Cc=[]
        xs=np.unique(np.r_[np.linspace(s.r,s.R,NR),s.t-1e-9,s.t+1e-9,1.0]) ; xs=xs[(xs>=s.r)&(xs<=s.R)]
        if s.c1<1.08: xs=np.unique(np.r_[xs,1+np.linspace(-.02,.02,9),1+np.linspace(-.004,.004,5)] if s.c1<1.03 else np.r_[xs,1+np.linspace(-.03,.05,9)])
        for x in xs:
            H=s.Hmax(x)
            for u in np.linspace(0,1,NH)**cl:
                for c in cs: X.append(x);Hh.append(x+max(H-x,0)*u);Cc.append(c)
        return np.array(X),np.array(Hh),np.array(Cc)
    def solve(s,NR=30,NH=8,rounds=3,ls=None,verbose=False,seed=None,fine=(160,40)):
        n,k=s.n,s.k; cs=(s.c1,s.c2) if (not s.near) else (1.0,1+(s.c2-1)*.1,1+(s.c2-1)*.4,s.c2)
        X,H,C=s.grid(NR,NH,cs); A2,B2,D=s.geo(X,H); R=[];Q=[]
        for t in (1.0,.6,.35,.2,.1,.04):
            y=A2*t; ok=(D*D<=B2*y+1e-12)|(t==1.0); z=np.where(y>0,D*D/np.maximum(y,1e-300),0); a,q=s.rows(X[ok],H[ok],C[ok],y[ok],z[ok],D[ok]); R.append(a);Q.append(q)
            if t in (1.0,.35):
                for zz in (.004,.03,.15,.6):
                    z2=y*zz; w=z2>z; a,q=s.rows(X[w],H[w],C[w],y[w],z2[w],np.sqrt(y*z2)[w]); R.append(a);Q.append(q)
        z0=np.zeros_like(X); w=D<=1e-12; a,q=s.rows(X[w],H[w],C[w],z0[w],z0[w],z0[w]); R.append(a);Q.append(q)
        R=np.vstack(R);Q=np.concatenate(Q); scal=np.maximum(np.abs(R).max(axis=0),1e-9); s.scal=scal
        ls=ls or [4,6,8,10,12,14,16,18,20,24,28,34,42,60,100,400]+([402] if s.near else []); al=nus(n,max(ls)+4)
        def sym(x,o):
            M=[[None]*k for _ in range(k)]
            for q,(i,j) in enumerate(s.iu): M[i][j]=M[j][i]=x[o+q]
            return M
        XF,HF,CF=s.grid(fine[0],fine[1],cs,1.3)
        for it in range(rounds):
            x=cp.Variable(s.N); eps=cp.Variable(); u=cp.multiply(x,1/scal); I=s.ix
            T0,T1=sym(u,I['T0']),sym(u,I['T1'])
            def M(nu,la,add=0,drop=False):
                idx=[i for i in range(k) if not(drop and i==1)]
                B=[[T0[i][j]+la*T1[i][j]+(nu*u[I['s2']+j]+la*nu*u[I['s3']+j] if i==0 else 0)+(nu*u[I['s2']+i]+la*nu*u[I['s3']+i] if j==0 else 0)+((u[I['eta']]*nu*nu+u[I['ze']]*la*nu*nu+add) if i==j==0 else 0) for j in idx] for i in idx]
                return cp.bmat(B)
            cons=[(R/scal)@x+cp.multiply(Q,eps)<=0,cp.norm1(x)<=1,x[I['om']:]>=0,x[I['ze']]<=-1e-4]
            for l in ls: nu,la=al[l]; cons.append(M(nu,la)/max(1,la/60)>>(3e-6 if s.near else 1e-7)*np.eye(k))
            cons.append(M(-1/(n-1),2*n,add=cp.sum(u[I['om']:I['om']+len(s.om)]),drop=True)>>1e-7*np.eye(k-1))
            cons.append(cp.bmat([[T0[i][j] for j in range(1,k)] for i in range(1,k)])>>1e-7*np.eye(k-1))
            if s.near: cons+=[x[I['T1']:I['T1']+len(s.iu)]==0]+[sum(u[I['s3']+i]*s.a[i]*q0**s.a[i]/s.sc[i] for i in range(k))>=1e-3 for q0 in (.985,.99,.995,1.0,1.005,1.01,1.015)]
            else: cons.append(cp.bmat(T1)>>s.tau*np.eye(k))
            pr=cp.Problem(cp.Maximize(eps),cons); pr.solve(solver=cp.CLARABEL)
            if x.value is None: return -9,None
            v=x.value/scal; val,q,(y,z,sv)=s.value(v,XF,HF,CF); m=-(val/np.maximum(q,1e-9)); m[q<1e-7]=9
            if verbose: print("   round %d eps %.6f (%s); fine-grid margin %.6f"%(it,eps.value,pr.status,m.min()))
            if m.min()>.45*eps.value or it==rounds-1: break
            bad=np.argsort(m)[:400]; a,q2=s.rows(XF[bad],HF[bad],CF[bad],y[bad],z[bad],sv[bad]); R=np.vstack([R,a]);Q=np.r_[Q,q2]
            e=np.abs(a).max(axis=0)
        s.v=v; s.eps=float(eps.value); s.fm=float(m.min()); return s.fm,v
def certtext(P,v,c1=None,c2=None,r=None,R=None):
    k=P.k; I=P.ix; sc=np.array(P.sc); T0=np.zeros((k,k));T1=np.zeros((k,k))
    for q,(i,j) in enumerate(P.iu):
        T0[i,j]=T0[j,i]=v[I['T0']+q]/(sc[i]*sc[j]); T1[i,j]=T1[j,i]=(0.0 if P.near else v[I['T1']+q]/(sc[i]*sc[j]))
    s2=v[I['s2']:I['s2']+k]/sc; s3=v[I['s3']:I['s3']+k]/sc; f=lambda a:' '.join(repr(float(x)) for x in np.ravel(a))
    om=[(a,0.0 if P.near else 1-a-kk,max(v[I['om']+j],0.0)) for j,(a,kk) in enumerate(P.om)]; om=[o for o in om if o[2]>0]
    ha=[(t,max(v[I['G']+j],0.0)) for j,t in enumerate(P.t)]; ha=[h for h in ha if h[1]>0]
    c1=P.c1 if c1 is None else c1; c2=P.c2 if c2 is None else c2; r=P.r if r is None else r; R=P.R if R is None else R
    s="%d %d %d %d %d\n"%(P.n,k,int(P.near),len(om),len(ha)); s+=f([c1,c2,r,R])+"\n"+' '.join(str(a) for a in P.a)+"\n"+f(T0)+"\n"+f(T1)+"\n"+f(s2)+"\n"+f(s3)+"\n"
    s+=f([v[I['eta']],v[I['ze']],0.0 if P.near else v[I['m1']],0.0 if P.near else v[I['m2']],v[I['m1b']],v[I['m2b']]])+"\n"+'\n'.join(f(o) for o in om)+"\n"+'\n'.join(f(h) for h in ha)+"\n"
    return s
def run(texts,maxc=3000000,timeout=600):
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
                if R>=c1-SAFE and (1+w)*v**3<=LM(v2,R)*(1+SAFE)+SAFE: out.append((r,R,v,w))
                w=w2
        v=v2
    return np.array(out).reshape(-1,4)
class Cover:
    def __init__(s,n,tag,pw=(-3,12),K=16,tmax=250):
        s.n,s.tag,s.pw,s.K=n,tag,pw,K; s.fn='./state_%s.pkl'%tag; s.t0=time.time(); s.tmax=tmax
        if os.path.exists(s.fn): s.__dict__.update(pickle.load(open(s.fn,'rb')))
        else: s.done=[]; s.pool=[]; s.c=1.0; s.queue=[]; s.fail=[]; s.nsdp=0; s.nver=0
    def save(s): pickle.dump({k:getattr(s,k) for k in ('done','pool','c','queue','fail','nsdp','nver')},open(s.fn,'wb'))
    def tryv(s,c1,c2,r,R,cand):
        if not cand: return None
        tx=[certtext(P,v,c1,c2,r,R) for P,v in cand]; o=run(tx,maxc=40000); s.nver+=len(tx); L=[l for l in o.split('\n') if 'VERIFIED' in l]
        for l in L:
            if ': VERIFIED' in l: i=int(l.split()[0]); return cand[i],tx[i]
        return None
    def item(s,c1,c2,C,depth=0):
        """cover the cells C for c in [c1,c2]"""
        r,R=C[:,0].min()-1e-12,C[:,1].max()+1e-12; near=(c1==1.0)
        cand=[q for q in s.pool[::-1] if q[0].near==near][:8]
        cand=sorted(cand,key=lambda q:abs(q[0].r-r)+abs(q[0].R-R)+abs(q[0].c1-c1))[:5]
        a=s.tryv(c1,c2,r,R,cand)
        if a is None:
            P=Prob(s.n,c1,c2,max(r-.002,.01),R+.002,pw=s.pw,K=s.K,near=near); m,v=P.solve(rounds=5,NR=26,NH=7,fine=((200,40) if c1<1.03 else (140,30))); s.nsdp+=1
            if v is not None and m>-1: 
                a=s.tryv(c1,c2,r,R,[(P,v)])
                if a: s.pool.append((P,v))
        if a: s.done.append((c1,c2,r,R,a[1])); return True
        rr=C[:,0].max()-C[:,0].min()
        if rr>.004 and depth<5:
            md=(C[:,0].max()+C[:,0].min())/2; A,B=C[C[:,0]<=md],C[C[:,0]>md]; return all([s.item(c1,c2,q,depth+1) for q in (A,B) if len(q)])
        s.fail.append((c1,c2,r,R)); print("   FAILED",(c1,c2,r,R),flush=True); return False
    def work(s,widths,cend,dr=.025):
        n=s.n
        while True:
            if not s.queue:
                if s.c>=cend: print("END reached c=%.4f"%s.c); break
                c1=s.c; c2=min(widths(c1),cend); C=cells(n,c1,c2); s.c=c2
                if len(C)==0: s.done.append((c1,c2,None,None,None)); continue
                lo=C[:,0].min(); k=np.floor((C[:,0]-lo)/dr).astype(int); s.queue=[(c1,c2,C[k==i]) for i in np.unique(k)]; s.save()
            q=s.queue.pop(0); s.item(*q); s.save()
            if time.time()-s.t0>s.tmax: break
        print("n=%d: covered up to c=%.4f (queue %d), certificates %d, sdp solves %d, verifications %d, failures %d, %.0fs"%(n,s.c,len(s.queue),len(s.done),s.nsdp,s.nver,len(s.fail),time.time()-s.t0),flush=True)
def widths(c):
    if c<1.0001: return 1.008
    for a in (1.016,1.026,1.037,1.049,1.062,1.076,1.09,1.105,1.12,1.14,1.16,1.18,1.2,1.225,1.25,1.28,1.31,1.34,1.38,1.42,1.46,1.5,1.55,1.6,1.65,1.7):
        if a>c+1e-9: return a
    return c+.05
if __name__=="__main__":
    # python3 search.py n seconds : (re)starts the search, writes certs_n<n>.txt when finished
    n=int(sys.argv[1]); s=Cover(n,'n%d'%n,tmax=float(sys.argv[2])); s.work(widths,1.7)
    open('certs_n%d.txt'%n,'w').write('# Curated by Paata Ivanisvili\n'+'\n'.join(q[4] for q in s.done if q[4]))
