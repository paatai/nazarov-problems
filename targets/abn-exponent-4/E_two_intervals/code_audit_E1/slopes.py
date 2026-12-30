# Curated by Paata Ivanisvili
# exponents A(S,Sigma) estimated from log(1/delta) at two values of t (multiple precision, python-flint), against the bounds of Theorems 1, 2, 5, 7 and against |S||Sigma|/2
import numpy as np, sys, time
from flint import arb,acb,acb_mat,arb_mat,ctx
from numpy.polynomial.legendre import leggauss
from heights import martin
ctx.prec=300; XTRA=0
def nnodes(om,L):
    """number of Gauss nodes for exp(i om s), |s|<=1, with error about e^-L: (e om/(4n))^(2n) <= e^-L"""
    n=int(om/2)+6
    while 2*n*np.log(4*n/(np.e*om))<L: n+=2
    return n
GL={}
def gl(n):
    if n not in GL:
        x0,_=leggauss(n); X=[];W=[]
        for t in x0:
            t=arb(float(t))
            for _ in range(5):
                p0,p1=arb(1),t
                for k in range(2,n+1): p0,p1=p1,((2*k-1)*t*p1-(k-1)*p0)/k
                dp=n*(t*p1-p0)/(t*t-1); t=arb((t-p1/dp).mid())
            p0,p1=arb(1),t
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*t*p1-(k-1)*p0)/k
            dp=n*(t*p1-p0)/(t*t-1); X.append(t); W.append(arb((2/((1-t*t)*dp*dp)).mid()))
        GL[n]=(X,W)
    return GL[n]
def logdelta(S,Sig):
    """log(1/smallest eigenvalue of 1 - P_Sig 1_S P_Sig), inverse iteration"""
    hs=S[-1][1]-S[0][0]; X=[];W=[]
    for a,b in Sig:
        n=nnodes(np.pi*(b-a)*hs,1.3*np.pi*sum(d-c for c,d in S)*sum(d-c for c,d in Sig)+45+XTRA); x,w=gl(n); c=(arb(a)+arb(b))/2; h=(arb(b)-arb(a))/2; X+=[c+h*t for t in x]; W+=[(h*t).sqrt() for t in w]
    N=len(X); c0=(arb(S[0][0])+arb(S[-1][1]))/2; pi=arb.pi(); M=[[None]*N for _ in range(N)]; tot=sum((arb(b)-arb(a) for a,b in S),arb(0))
    E=[[(2*pi*(arb(e)-c0)*x) for ab in S for e in ab] for x in X]; sc=[[(t.cos(),t.sin()) for t in r] for r in E]
    for i in range(N):
        M[i][i]=acb(1-tot*W[i]*W[i])
        for j in range(i):
            d=2*pi*(X[i]-X[j]); re=arb(0); im=arb(0)
            for k in range(len(S)):
                for sg,e in ((-1,2*k),(1,2*k+1)):
                    c1,s1=sc[i][e]; c2,s2=sc[j][e]; re+=sg*(s1*c2-c1*s2); im+=sg*(c1*c2+s1*s2)
            z=acb(re/d,im/d)*(W[i]*W[j]); M[i][j]=-z; M[j][i]=-acb(z.real,-z.imag)
    A=acb_mat(M).mid() if hasattr(acb_mat(M),'mid') else acb_mat(M); rng=np.random.default_rng(1); v=acb_mat([[acb(float(rng.normal()),float(rng.normal()))] for _ in range(N)]); inv=A.inv(); old=None
    for it in range(60):
        v=(inv*v); v=acb_mat([[acb(v[i,0].real.mid(),v[i,0].imag.mid())] for i in range(N)]); nr=sum((abs(v[i,0])**2 for i in range(N)),arb(0)).sqrt(); l=float(nr.log().mid()); v=acb_mat([[acb((v[i,0].real/nr).mid(),(v[i,0].imag/nr).mid())] for i in range(N)])
        if old is not None and abs(l-old)<1e-9: break
        old=l
    return l
def build(l,g,tot):
    l=np.array(l)/np.sum(l)*tot; p=0;G=[]
    for i in range(len(l)): G.append((p,p+l[i])); p+=l[i]+(g[i] if i<len(g) else 0)
    return G
if __name__=='__main__':
    t0=time.time(); T1,T2=9.,18.; a,b=logdelta([(0,1)],[(0,T1)]),logdelta([(0,1)],[(0,T2)]); sl=(b-a)/(np.pi*(T2-T1)); print('interval: L(9)=%.6f L(18)=%.6f, slope/pi %.4f (%.1f s)'%(a,b,sl,time.time()-t0),flush=True)
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7); nn=int(sys.argv[2]) if len(sys.argv)>2 else 24; mn=[9]*5
    for tr in range(nn):
        J=rng.integers(1,5); K=2 if tr%2 else rng.integers(2,5)
        S=build(10**rng.uniform(-1.2,0,J),10**rng.uniform(-1.7,0,J-1)*.8,1.); ls=10**rng.uniform(-1,0,K); gs=10**rng.uniform(-1.6,-.1,K-1); Sg=build(ls,gs,1.)
        A=[logdelta(S,[(p*T,q*T) for p,q in Sg]) for T in (T1,T2)]; est=.5*(A[1]-A[0])/(np.pi*(T2-T1))/sl
        m=martin(S,300)[1].max(); L=sorted([q-p for p,q in Sg])[::-1]; s,s2=L[0],L[1]; sb=(s+s2)/2; g=min(Sg[i+1][0]-Sg[i][1] for i in range(K-1))
        b11=.5*s2*(1+sb/g)+(s-s2)*m; b12=(sb+g)/np.pi*np.log(1/np.tan(np.pi*g/(4*(sb+g))))+.5*(s-s2)*m
        hh=martin(Sg,300)[1]; hS=S[-1][1]-S[0][0]; hu=martin(S,300)[1]
        b7=min((Sg[j][1]-Sg[i][0])*m+hS*max([hh[l] for l in range(K) if l<i or l>j] or [0]) for i in range(K) for j in range(i,K))
        r=[.5-est,b11-est,b12-est,b7-est]
        if K==2:
            Y=(2/np.pi)*(.5+g)*np.log(1/np.tan(np.pi*g/(2+4*g))); b2=min(max(m,.5*(s+s2/(4*g))),max(m,.5*(s-.25)+Y/4)); c=s; b5=2*c*m; r+=[b2-est,b5-est]
        for i in range(4): mn[i]=min(mn[i],r[i])
        if K==2: mn[4]=min(mn[4],r[4],r[5])
        print('J=%d K=%d  A about %.4f | bound minus A: |S||Sigma|/2 %.4f, (1.1) %.4f, (1.2) %.4f, Thm 7 %.4f %s'%(J,K,est,r[0],r[1],r[2],r[3],'' if K>2 else ', Thm 2 %.4f, Thm 5 %.4f'%(r[4],r[5])),flush=True)
    print('smallest differences:',['%.4f'%x for x in mn],'time %.0f s'%(time.time()-t0))
