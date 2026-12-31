# Curated by Paata Ivanisvili
# (FLUX): a(x) = log(K_S(x,x)/(t|T|))/(2 pi t), K_S = reproducing kernel of PW_tT with norm L^2(R minus S).  |D| = half Laplacian = Hilbert transform o d/dx.
# test: for every level s:  int_{a>s} |D|a dx <= |T| |{a>s}| .   |D|a integrated over (e1,e2) = Ha(e2)-Ha(e1), Ha(x) = (1/pi) pv int a(x')/(x-x') dx'.
import sys, math, time, numpy as np, functools
from functools import lru_cache
from flint import arb, acb, arb_mat, acb_mat, ctx
@lru_cache(None)
def gla(n,prec):
    ctx.prec=prec; xs=[];ws=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True); xs.append(x); ws.append(w)
    return xs,ws
def klog(S,T,t,xg,A0=.5):
    Xm=max(abs(xg[0]-(S[0][0]+S[-1][1])/2),1e-9)
    dig=int(2*math.pi*t*A0/2.3*1.15+22); ctx.prec=int(dig*3.4)
    S=[(arb(str(a)),arb(str(b))) for a,b in S]; T=[(arb(str(a)),arb(str(b))) for a,b in T]; t_=arb(str(t)); hull=float(S[-1][1]-S[0][0]); X=[];W=[]
    for l,r in T:
        m=int(3.3*Xm*float(r-l)*t+14+1.0*dig); x,w=gla(m,ctx.prec); X+=[(l+r)/2+(r-l)/2*u for u in x]; W+=[(r-l)/2*u for u in w]
    N=len(X); pi=arb.pi(); sq=[w.sqrt() for w in W]
    ends=[(b,1) for a,b in S]+[(a,-1) for a,b in S]; EE=[[ (acb(0,2)*pi*t_*e*x).exp() for x in X] for e,s in ends]
    meas=sum((b-a for a,b in S),arb(0)); I2=1/(acb(0,2)*pi); M=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            if i==j: M[i][i]=acb(1-t_*meas*W[i]); continue
            z=acb(0)
            for (e,s),E in zip(ends,EE): z+= s*E[j]*E[i].conjugate()
            z=z*I2/(X[j]-X[i])*sq[i]*sq[j]; M[i][j]=-z; M[j][i]=-z.conjugate()
    MI=acb_mat(M).solve(acb_mat(N,N,[acb(1) if i==j else acb(0) for i in range(N) for j in range(N)]),algorithm='approx')
    # K_S(x,x) = t sum_{ij} conj(B_i) MI_ij B_j ; the entries of MI are large (e^E), the sum is dominated by them inside S; outside cancellation -> use arb products
    B=acb_mat(N,len(xg),[(acb(0,-2)*pi*t_*X[i]*arb(float(x))).exp()*sq[i] for i in range(N) for x in xg]); Y=MI*B; out=[]
    for k in range(len(xg)):
        v=sum((B[i,k].conjugate()*Y[i,k] for i in range(N)),acb(0)).real.mid()*t_; out.append(float(v.log()))
    return np.array(out),N
def flux(S,T,t,X=None,h=.01,A0=.5,verbose=True):
    X=X or (S[-1][1]-S[0][0])*1.3
    tm=sum(b-a for a,b in T); c=(S[0][0]+S[-1][1])/2; xg=c+np.arange(-X,X+h/2,h)+h/7; k,N=klog(S,T,t,xg,A0); a=(k-math.log(t*tm))/(2*math.pi*t)
    # Hilbert transform at midpoints between grid points: Ha(x_{i+1/2}) = (h/pi) sum a_j/(x-x_j) (midpoint rule, exact for band limited a)
    xm=xg[:-1]+h/2; Ha=np.array([np.sum(a/(x-xg)) for x in xm])*h/math.pi; am=(a[1:]+a[:-1])/2
    lev=np.linspace(.02,.995,60)*a.max(); res=[]
    for s in lev:
        ins=am>s; d=np.diff(np.concatenate([[0],ins.astype(int),[0]])); st=np.where(d==1)[0]; en=np.where(d==-1)[0]-1
        fl=sum(Ha[e]-Ha[b] for b,e in zip(st,en)); ln=sum(xm[e]-xm[b] for b,e in zip(st,en)); res.append((s,ln,fl,fl/(tm*ln) if ln>0 else np.nan))
    return a,xg,np.array(res),N,Ha
if __name__=="__main__":
    for S,T,t in [([(0,1)],[(0,1)],8.),([(0,.5),(.68,1.18)],[(0,.5),(.68,1.18)],10.),([(-1,-.1),(.1,1)],[(-1,1),(2.6,2.609)],3.)]:
        t0=time.time(); a,xg,r,N,Ha=flux(S,T,t); sm=sum(q-p for p,q in S); tm=sum(q-p for p,q in T); print("S",S,"T",T,"t",t,"N",N,"max a %.4f, |S||T|/2 = %.4f"%(a.max(),sm*tm/2),"%.1fs"%(time.time()-t0)); print(" level/measure/flux/ratio:",[tuple(np.round(v,3)) for v in r[::8]],"max ratio (measure>.1): %.4f"%np.nanmax(np.where(r[:,1]>.1,r[:,3],0)),flush=True)
