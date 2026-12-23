# Curated by Paata Ivanisvili
# Rigorous verification of certificates (Section 3 of blind_reconstruction_A2.md).
#   python3 verify.py certs_n6.json            all certificates: matrices in exact rational arithmetic, U<0 in interval arithmetic, covering
import sys, json, time
import numpy as np
from fractions import Fraction as Fr
from ival import I, A, iv, powi, dn, up
PI=(Fr(314159265358979,10**14),Fr(314159265358980,10**14))
def isq(x,up_=False,den=10**12):      # rational bounds for sqrt(x)
    from math import isqrt
    k=isqrt(int(x*den*den)); return Fr(k+1,den) if up_ else Fr(k,den)
def fact2(n): return 1 if n<=0 else n*fact2(n-2)
def qstar(n):       # kappa_{n-1}/kappa_n : bounds.   kappa_n=pi^{n/2}/Gamma(n/2+1)
    # n even: (n)!!/( (n-1)!! ) /pi ... ; use kappa_{n-1}/kappa_n = Gamma(n/2+1)/(Gamma((n+1)/2) sqrt(pi))
    if n%2==0: x=Fr(fact2(n),fact2(n-1)); return x/PI[1],x/PI[0]          # n=2: 2/pi, n=4: 8/(3 pi), n=6: 48/(15 pi)
    x=Fr(fact2(n),fact2(n-1)); return x/2,x/2                               # n=3: 3/4, n=5: 15/16
def gmax(n): r=isq(Fr(n+2),True); return (2+(n-1)*r)/(2*(n+1))               # upper bound for q (Theorem B1 of the target busemann-petty-5-r3)
def J(n,b,j):       # int_0^b x^j (1-x)^(n-1) dx, exact
    from math import comb
    return sum(Fr((-1)**i*comb(n-1,i),i+j+1)*b**(i+j+1) for i in range(n))
def Tmax_up(n,q):   # upper bound for T_max at the constant q (decreasing in q): use beta_- with Q(beta_-)<=q
    lo,hi=Fr(1,10**6),Fr(1)
    if lo/(2*J(n,lo,0))>q: return Fr(1,3)       # q close to 1/2 or smaller: T<=1/3 for every density that is non-increasing on [0,1]
    for _ in range(44):
        m=(lo+hi)/2; m=Fr(round(m*2**50),2**50)
        if m/(2*J(n,m,0))<=q: lo=m
        else: hi=m
    return J(n,lo,2)/(lo**2*J(n,lo,0))
def Tmin_lo(n,q):   # lower bound for T_min at q (decreasing in q): q=1/(2(1-(n-1)d/n))
    d=(1-1/(2*q))*Fr(n,n-1); d=Fr(int(d*2**50)+1,2**50); I2=Fr(1,n)-2*d/(n+1)+d*d/(n+2)
    return ((1-d)**3/3+d*I2)/(1-Fr(n-1,n)*d)
def rlo(n,c1,v2,w1): return isq(w1/((n+2)*v2*Tmax_up(n,qstar(n)[0]*c1/v2)))
def Rhi(n,c2,v1,w2): q=min(qstar(n)[1]*c2/v1,gmax(n)); return isq(w2/((n+2)*v1*Tmin_lo(n,q)),True)
def lam(n,k):
    r=Fr((-1)**(k//2))
    for i in range(k//2): r*=Fr(2*i+1,n-1+2*i)
    return r
def posdef(M):      # exact LDL^T, all pivots > 0
    M=[r[:] for r in M]; m=len(M)
    for i in range(m):
        if M[i][i]<=0: return False
        for j in range(i+1,m):
            f=M[j][i]/M[i][i]
            for k in range(i,m): M[j][k]-=f*M[i][k]
    return True
def matrices(x,K0=40):
    """all forms M_k (k=2 on the subspace without the component of degree 2 of rho^(n+2)), k=0, and the tail k>K0"""
    n,pw=x['n'],x['pw']; m=len(pw); F=lambda z:Fr(z); Am=[[F(x['A'][i][j])/2+F(x['A'][j][i])/2 for j in range(m)] for i in range(m)]; Bm=[[F(x['B'][i][j])/2+F(x['B'][j][i])/2 for j in range(m)] for i in range(m)] if 'Bint' not in x else x['Bint']
    d=[F(z) for z in x['d']]; e=[F(z) for z in x['e']]; be,ga=F(x['be']),F(x['ga'])
    def M(la,El,Bc,E2):          # A+Bc*B+la*Sd+El*Se+(be*la^2+ga*E2) E11 ,  El=E_k lambda_k, E2=E_k lambda_k^2
        R=[[Am[i][j]+Bc*Bm[i][j] for j in range(m)] for i in range(m)]
        for j in range(m): t=(la*d[j]+El*e[j])/2; R[0][j]+=t; R[j][0]+=t
        R[0][0]+=be*la*la+ga*E2; return R
    sub=lambda R,ix:[[R[i][j] for j in ix] for i in ix]
    for k in range(2,K0+1,2):
        la,E=lam(n,k),k*(k+n-2); R=M(la,E*la,E,E*la*la)
        if k==2: R=sub(R,[i for i in range(m) if pw[i]!=n+2])
        if not posdef(R): return False,'M_%d'%k
    ix=[i for i in range(m) if pw[i]!=n-1 and (x.get('near') or pw[i]!=n+2)]
    if not posdef(sub(Am,ix)): return False,'M_0'
    # tail k>=K1=K0+2:  0<|lambda_k|<=l1, E_k>=E1
    K1=K0+2; E1=K1*(K1+n-2); l1=abs(lam(n,K1)); Z=lambda la,El,Bc,sub_:[[z-(sub_ if (i==0 and j==0) else 0) for j,z in enumerate(r)] for i,r in enumerate(M(la,El,Bc,0))]
    if n<6:
        # M_k = A+la*Sd+be*la^2*E11+E_k*N(la),  N(la)=B+la*Se+ga*la^2*E11, ga<=0: N and the lower bound are concave in la, so la=+-l1 is enough
        if ga>0: return False,'ga'
        for la in (l1,-l1):
            N=[[Bm[i][j] for j in range(m)] for i in range(m)]
            for j in range(m): N[0][j]+=la*e[j]/2; N[j][0]+=la*e[j]/2
            N[0][0]+=ga*la*la
            if not posdef(N): return False,'tail N'
            R=[[Am[i][j]+E1*N[i][j] for j in range(m)] for i in range(m)]
            for j in range(m): R[0][j]+=la*d[j]/2; R[j][0]+=la*d[j]/2
            R[0][0]-=abs(be)*l1*l1
            if not posdef(R): return False,'tail M'
    else:
        # n>=6: E_k|lambda_k| in [cmin,cmax], B>=0 (near the ball B=N^T C N with C>0; its kernel is spanned by the exponents), 0<=E_k lambda_k^2<=cmax*l1
        if not posdef([[Fr(z) for z in r] for r in x['C']] if x.get('near') else Bm): return False,'B'
        cmax,cmin=(Fr(3),3-3*l1) if n==6 else (E1*l1,Fr(0))
        for s_ in (1,-1):
            for t in (0,1):
                for c_ in (cmax,cmin):
                    if not posdef(Z(s_*t*l1,s_*c_,E1,abs(be)*l1*l1+be*(t*l1)**2+abs(ga)*cmax*l1)): return False,'tail near'
    return True,'ok'
def Ufun(x,rho,D,c,w,sig,ind,ts,ks,mv,r):
    n,pw=x['n'],x['pw']; m=len(pw); ir=rho.inv(); b=c*(1.-D)*ir; P={}
    def pw_(q):
        if q not in P: P[q]=rho.powi(q)
        return P[q]
    kap={i:(w if (pw[i]==n+2 and not x.get('near')) else None) for i in range(m)}
    g=[pw_(pw[i])-(kap[i] if kap[i] is not None else 1.) for i in range(m)]; b1=b-1.
    U=None
    for i in range(m):
        row=None
        for j in range(i,m):
            co=iv(Fr(x['A'][i][j])/2+Fr(x['A'][j][i])/2)*(1. if i==j else 2.); t=g[j]*co; row=t if row is None else row+t
        row=row+b1*iv(x['d'][i]); t=row*g[i]; U=t if U is None else U+t
    U=U+b1.sq()*iv(x['be'])
    l=x['l']; U=U+(pw_(n-1)-1.)*iv(l[0])+b1*iv(l[1])+((pw_(n+2)-w)*iv(l[2]) if not x.get('near') else (pw_(n+2)-1.)*iv(l[2]))
    U=U+pw_(n)*iv(l[3])+mv
    Y=None
    for i in range(m):
        for j in range(i,m):
            co=iv((Fr(x['B'][i][j])/2+Fr(x['B'][j][i])/2)*pw[i]*pw[j]*(1 if i==j else 2)); q=pw[i]+pw[j]
            t=(pw_(q)*co) if q!=0 else A(co); Y=t if Y is None else Y+t
    for tj,kj,on in zip(ts,ks,ind):       # on: array, 1 on cells left of tj
        if kj==0: continue
        k_=I(on)*iv(kj); Y=Y-A(k_); U=U+((-rho)+iv(tj))*ir*(k_*float(n-1))
    S=None
    for i in range(m): t=pw_(pw[i])*(iv(x['e'][i])*float(pw[i])); S=t if S is None else S+t
    S=b*S; q=S-I(sig); 
    if x['ga']!=0: Y=Y+q.sq()*((b.sq()*iv(-4*Fr(x['ga']))).inv())
    Ym=rho.sq()*iv(1/(r*r))-1.
    return U-D*I(sig)+Ym*Y.pos()
def sigma(x,rho,D,c,w,ts,ks,r):
    pw=np.array(x['pw'],float); b=c*(1-D)/rho; dg=np.stack([q*rho**q for q in pw],-1); S=b*(dg@np.array(x['e']))
    if x['ga']==0: return np.maximum(S,0)
    Zm=-x['ga']*b**2; Bm=np.array(x['B']); Y=np.einsum('...i,ij,...j->...',dg,Bm,dg)-((rho[:,None]<ts)*ks).sum(-1); Ym=np.maximum(rho**2/float(r)**2-1,1e-12); best=np.full(rho.shape,1e99); arg=0*rho
    for sg in (S+2*Zm*D/Ym,S+np.sqrt(np.maximum(-Y,0)*4*Zm),0*S,S):
        sg=np.maximum(sg,0); v=-sg*D+Ym*np.maximum(0,Y+(S-sg)**2/(4*Zm)); k=v<best; best=np.where(k,v,best); arg=np.where(k,sg,arg)
    return arg
def cells(x,c1,c2,v1,v2,w1,w2,n0=(28,12),maxdepth=30,maxcells=60000,stat=None):
    n=x['n']; r=rlo(n,c1,v2,w1); R=Rhi(n,c2,v1,w2)
    if r>=1: return True
    ts=np.array(x['ts'],float); ks=np.array(x['k'],float); l3=Fr(x['l'][3]); mv=iv(max(-l3*v1,-l3*v2)) if not x.get('near') else iv(-l3)
    rf,Rf=float(dn(float(r))),float(up(float(R))); br=np.unique(np.concatenate([np.linspace(rf,Rf,n0[0]+1),rf+(Rf-rf)*2.**-np.arange(5,24),ts[(ts>rf)&(ts<Rf)]])); bD=np.linspace(0,float(up(1-rf/Rf)),n0[1]+1)     # br: geometric near rho=r
    a,b_=np.meshgrid(np.arange(len(br)-1),np.arange(len(bD)-1),indexing='ij'); a,b_=a.ravel(),b_.ravel(); X=np.stack([br[a],br[a+1],bD[b_],bD[b_+1]],1); r2=iv(r*r); RR=iv(R*R)-r2
    cI,wI=I(iv(c1).lo,iv(c2).hi),I(iv(w1).lo,iv(w2).hi); cm,wm=float(c1+c2)/2,float(w1+w2)/2; cr,wr=float(up(max(cm-cI.lo,cI.hi-cm))),float(up(max(wm-wI.lo,wI.hi-wm))); tot=0
    for dep in range(maxdepth):
        # drop cells outside the domain:  h>=rho1/(1-D1)=h1 ;  outside if h1>R or  (h1 rho1-r^2)>0 and (rho2^2-r^2)(R^2-r^2) < (h1 rho1-r^2)^2
        p1,p2,D1=I(X[:,0]),I(X[:,1]),I(X[:,2]); h1=p1/(1.-D1); z=h1*p1-r2; q=(p2.sq()-r2)*RR; out=(h1.lo>Rf)|((z.lo>0)&(z.sq().lo>q.hi))
        X=X[~out]
        if len(X)==0: break
        tot+=len(X); mid=np.stack([(X[:,0]+X[:,1])/2,(X[:,2]+X[:,3])/2],1); rad=up(np.stack([np.maximum(mid[:,0]-X[:,0],X[:,1]-mid[:,0]),np.maximum(mid[:,1]-X[:,2],X[:,3]-mid[:,1])],1)); sg=sigma(x,mid[:,0],mid[:,1],cm,wm,ts,ks,r); ind=[(X[:,1]<=tj)*1. for tj in ts]
        N=len(X); one=np.ones(N)
        V=Ufun(x,A(I(mid[:,0])),A(I(mid[:,1])),A(I(cm*one)),A(I(wm*one)),sg,ind,ts,ks,mv,r).v
        G=Ufun(x,A(I(X[:,0],X[:,1]),{0:iv(1.)}),A(I(X[:,2],X[:,3]),{1:iv(1.)}),A(cI,{2:iv(1.)}),A(wI,{3:iv(1.)}),sg,ind,ts,ks,mv,r)
        mg=lambda k:up(np.maximum(np.abs(G.d[k].lo),np.abs(G.d[k].hi))) if k in G.d else 0*one
        c_=[up(mg(0)*rad[:,0]),up(mg(1)*rad[:,1]),up(mg(2)*cr),up(mg(3)*wr)]; bound=np.minimum(up(up(up(up(V.hi+c_[0])+c_[1])+c_[2])+c_[3]),G.v.hi)
        bad=~(bound<0); X=X[bad]; k0,k1=c_[0][bad]>.5*c_[1][bad],c_[1][bad]>.5*c_[0][bad]
        if len(X)==0: break
        if len(X)>maxcells: return False
        def split(Z,a):       # halve the cells Z in the coordinate a (0: rho, 1: D)
            m_=(Z[:,2*a]+Z[:,2*a+1])/2; P_,Q_=Z.copy(),Z.copy(); P_[:,2*a+1]=m_; Q_[:,2*a]=m_; return np.concatenate([P_,Q_])
        X=np.concatenate([split(X[k0&~k1],0),split(X[k1&~k0],1),split(split(X[k0&k1],0),1),split(X[~k0&~k1],0)])
    if stat is not None: stat.append(tot)
    return len(X)==0
EPS=Fr(1,10**9)
def verify_box(x,depth=4,stat=None):
    ok,msg=matrices(x)
    if not ok: return False,msg
    c1,c2,v1,v2,w1,w2=[Fr(z) for z in x['box']]; todo=[(c1-EPS,c2+EPS,w1-EPS,w2+EPS,0)]; v1-=EPS; v2+=EPS
    while todo:
        a,b,s,t,k=todo.pop()
        if cells(x,a,b,v1,v2,s,t,stat=stat,maxcells=60000 if k<depth else 400000): continue
        if k>=depth: return False,'U at c in [%.5f,%.5f], w in [%.5f,%.5f]'%(a,b,s,t)
        if k%2==0: m=(a+b)/2; todo+=[(a,m,s,t,k+1),(m,b,s,t,k+1)]
        else: m=(s+t)/2; todo+=[(a,b,s,m,k+1),(a,b,m,t,k+1)]
    return True,'ok'
if __name__=='__main__':
    from multiprocessing import Pool
    L=[json.loads(z) for z in open(sys.argv[1])]; t0=time.time(); st=[]
    def one(x):
        s=[]; r=verify_box(x,stat=s); return r[0],r[1],sum(s)
    with Pool(2) as p: res=p.map(one,L,chunksize=1)
    bad=[(L[i]['box'],r[1]) for i,r in enumerate(res) if not r[0]]
    print(sys.argv[1],'certificates',len(L),'verified',sum(r[0] for r in res),'cells',sum(r[2] for r in res),'time %.0f s'%(time.time()-t0)); print('failures',bad[:12])
