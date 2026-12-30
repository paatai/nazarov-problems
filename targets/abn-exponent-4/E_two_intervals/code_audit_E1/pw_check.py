# Curated by Paata Ivanisvili
# Section 10 (numerical evidence that (PW) is false), own check: S = (-1,1) u (2.00,2.05), x = 2.025, Sigma = (-1,-.1) u (.1,1).
# floating point linear algebra with many digits (no error bounds)
# V(t) = (1/2) log sup{|F(x)|^2 : F in PW_{t Sigma}, int_{R\S}|F|^2 <= 1} = (1/2) log <(1-M)^{-1} k_x, k_x>; compared with the same quantity for the interval of the same length |Sigma| = 1.8, whose exponent is |Sigma|u_S(x)
import sys,time,numpy as np
from flint import arb,acb,acb_mat,ctx
from heights import martin
from numpy.polynomial.legendre import leggauss
def nnodes(om,L):
    """number of Gauss nodes for exp(i om s), |s|<=1, with error about e^-L: (e om/(4n))^(2n) <= e^-L"""
    n=int(om/2)+6
    while 2*n*np.log(4*n/(np.e*om))<L: n+=2
    return n
GL={}; XTRA=0
def gl(n):
    key=(n,ctx.prec)
    if key not in GL:
        x0,_=leggauss(n); X=[];W=[]
        for t in x0:
            t=arb(float(t))
            for it in range(8):
                p0,p1=arb(1),t
                for k in range(2,n+1): p0,p1=p1,((2*k-1)*t*p1-(k-1)*p0)/k
                dp=n*(t*p1-p0)/(t*t-1); t2=arb((t-p1/dp).mid()); t=t2
            p0,p1=arb(1),t
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*t*p1-(k-1)*p0)/k
            dp=n*(t*p1-p0)/(t*t-1); X.append(t); W.append(arb((2/((1-t*t)*dp*dp)).mid()))
        GL[key]=(X,W)
    return GL[key]
def V(S,Sig,x,t):
    hs=float(S[-1][1]-S[0][0]); X=[];W=[]
    for a,b in Sig:
        n=nnodes(np.pi*float(b-a)*hs,1.2*np.pi*2.05*1.8*t+40+XTRA); g,w=gl(n); c=(a+b)/2; h=(b-a)/2; X+=[c+h*t for t in g]; W+=[(h*t).sqrt() for t in w]
    N=len(X); pi=arb.pi(); tot=sum((b-a for a,b in S),arb(0)); sc=[[((2*pi*e*xi).cos(),(2*pi*e*xi).sin()) for ab in S for e in ab] for xi in X]; M=[[None]*N for _ in range(N)]
    for i in range(N):
        M[i][i]=acb(1-tot*W[i]*W[i])
        for j in range(i):
            d=2*pi*(X[i]-X[j]); re=arb(0); im=arb(0)
            for k in range(len(S)):
                for sg,e in ((-1,2*k),(1,2*k+1)):
                    c1,s1=sc[i][e]; c2,s2=sc[j][e]; re+=sg*(s1*c2-c1*s2); im+=sg*(c1*c2+s1*s2)
            z=acb(re/d,im/d)*(W[i]*W[j]); z=acb(z.real.mid(),z.imag.mid()); M[i][j]=-z; M[j][i]=-acb(z.real,-z.imag)
        M[i][i]=acb(M[i][i].real.mid())
    # M(xi,eta) = int_S e(-s(xi-eta))ds, k_x(xi) = e(-x xi)
    v=acb_mat([[acb((2*pi*x*X[i]).cos(),-(2*pi*x*X[i]).sin())*W[i]] for i in range(N)]); y=acb_mat(M).solve(v,algorithm='approx'); s=sum((acb(v[i,0].real,-v[i,0].imag)*y[i,0] for i in range(N)),acb(0)).real
    return s.log()/2,N
if __name__=='__main__':
    o,h=martin([(-1,1),(2,2.05)],400); uS=np.interp(2.025,np.sort(o[1][0]),o[1][1][np.argsort(o[1][0])]); print('u_S(2.025)=%.6f, |Sigma|u_S = %.6f'%(uS,1.8*uS),flush=True); old=None
    for t in [int(a) for a in sys.argv[1:]] or [10,20,30]:
        t0=time.time(); ctx.prec=int(200+2.05*1.8*t*np.pi*1.45*1.15); T=arb(t); S=[(arb(-1),arb(1)),(arb(2),arb(2)+arb(1)/20)]; x=arb('2.025'); a,n1=V(S,[(-T,-T/10),(T/10,T)],x,t); b,n2=V(S,[(-T*9/10,T*9/10)],x,t); d=float(((a-b)/arb.pi()).mid())
        print('t=%d: V two intervals %.5f, one interval %.5f; excess/pi = %.5f (two), %.5f (one); difference/pi = %.5f%s   (%d nodes, %.0f s)'%(t,float(a.mid()),float(b.mid()),float(a.mid())/np.pi-1.8*uS*t,float(b.mid())/np.pi-1.8*uS*t,d,'' if old is None else ', slope since the last t %.5f'%((d-old[1])/(t-old[0])),n1,time.time()-t0),flush=True); old=(t,d)
