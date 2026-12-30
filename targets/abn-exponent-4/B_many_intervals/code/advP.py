# Curated by Paata Ivanisvili
# adversarial test of (P): Q(S,Sigma) <= Q(S,I) Q(J,Sigma), Q=A^2/(2D), semiclassical limit.
# A from the slope of (a_0+(1/2)log T)/2 (Hann-weighted least squares in lam), D from the slope of D in lam^2 (with a constant and a log-free fit).
import numpy as np, sys, time
from flint import acb_mat, acb, arb, ctx
import rprime
from ss_scale import gl
from qprod_scal import scal
ctx.prec=330
def mid(z): return acb(z.real.mid(),z.imag.mid())
def aD(S,Sg,extra=14):
    """a_0 and D only (no end-point rates)"""
    S=[(arb(a),arb(b)) for a,b in S]; Sg=[(arb(a),arb(b)) for a,b in Sg]; R=float((Sg[-1][1]-Sg[0][0]).mid())/2; cen=(Sg[-1][1]+Sg[0][0])/2; Sg=[(a-cen,b-cen) for a,b in Sg]
    x=[];w=[]
    for a,b in S:
        n=int(4.2*float((b-a).mid())*R+extra); X,Y=gl(n); x+=[a+(b-a)*(t+1)/2 for t in X]; w+=[(b-a)*t/2 for t in Y]
    n=len(x); s=[t.sqrt() for t in w]; W=sum((b-a for a,b in Sg),arb(0)); tp=2*arb.pi()
    # k(x-y)=sum (e(b(x-y))-e(a(x-y)))/(2 pi i (x-y)) ; tabulate e(b x), e(a x)
    tab=[]
    for a,b in Sg:
        for sg,e in ((1,b),(-1,a)): tab.append((sg,[acb((tp*e*t).cos(),(tp*e*t).sin()) for t in x]))
    M=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            v=acb(0)
            for sg,t in tab: v+=sg*t[i]*t[j].conjugate()
            v=-v/acb(0,tp*(x[i]-x[j]))*s[i]*s[j]; M[i][j]=v; M[j][i]=v.conjugate()
        M[i][i]=acb(1-W*w[i])
    M=acb_mat(M); D=-float(abs(M.det()).log().mid()); Mi=M.inv(); v=acb_mat([[acb(1+.07*i,.03*i)] for i in range(n)])
    for _ in range(40):
        v=Mi*v; q=arb(0)
        for i in range(n): q+=abs(v[i,0])**2
        nn=q.sqrt().mid(); v=acb_mat([[mid(v[i,0]/nn)] for i in range(n)])
    return float(arb(nn).log().mid()),D
def Qpair(S,Sg0,l0=9.,l1=21.,n=11):
    L=sum(b-a for a,b in S); W=sum(b-a for a,b in Sg0); lam=np.linspace(l0,l1,n)/(L*W); w=np.sin(np.pi*np.arange(1,n+1)/(n+1))**2; a=[];d=[]
    for l in lam:
        u,v=aD(S,[(l*p,l*q) for p,q in Sg0]); a.append(u); d.append(v)
    a=np.array(a);d=np.array(d); A=np.polyfit(lam,(a+.5*np.log(lam*L*W))/2,1,w=np.sqrt(w))[0]; D=np.polyfit(lam**2,d,1,w=np.sqrt(w))[0]
    res=np.sqrt(np.average((np.polyval(np.polyfit(lam,(a+.5*np.log(lam*L*W))/2,1,w=np.sqrt(w)),lam)-(a+.5*np.log(lam*L*W))/2)**2,weights=w))
    return A,D,res
def test(S,Sg,**k):
    A,D,res=Qpair(S,Sg,**k); mS,cS,_=scal(S); mG,cG,_=scal(Sg); q1=mS**2/2/cS;q2=mG**2/2/cG; Q=A*A/2/D
    return Q,q1,q2,Q/(q1*q2),res
def comb(q,b,h): return [(i*(b+h),i*(b+h)+b) for i in range(q)]
if __name__=="__main__":
    t=time.time(); print('interval x interval',np.round(test([(0,1.)],[(0,1.)]),4),'%.0fs'%(time.time()-t),flush=True)
    shapes={'S 2 int .3|.05|.7, Sigma .6|.05|.4':([(0,.3),(.35,1.05)],[(0,.6),(.65,1.05)]),
     'large gaps .3|.6|.7 x .7|.5|.3':([(0,.3),(.9,1.6)],[(0,.7),(1.2,1.5)]),
     'tiny satellites .9|.02|.1 x .9|.02|.1':([(0,.9),(.92,1.02)],[(0,.9),(.92,1.02)]),
     'tiny satellites .9|.02|.1 x .1|.02|.9':([(0,.9),(.92,1.02)],[(0,.1),(.12,1.02)]),
     'three: .1|.02|.8|.02|.1 both':([(0,.1),(.12,.92),(.94,1.04)],[(0,.1),(.12,.92),(.94,1.04)]),
     'three: .2|.1|.6|.1|.2 both':([(0,.2),(.3,.9),(1.,1.2)],[(0,.2),(.3,.9),(1.,1.2)]),
     'comb3 (1/3,.05) both':(comb(3,1/3.,.05),comb(3,1/3.,.05)),
     'comb3 (1/3,.2) both':(comb(3,1/3.,.2),comb(3,1/3.,.2)),
     'far .55|1.5|.45 x .55|1.5|.45':([(0,.55),(2.05,2.5)],[(0,.55),(2.05,2.5)])}
    for k,(S,Sg) in shapes.items():
        t=time.time(); Q,q1,q2,r,res=test(S,Sg); print('%-42s Q=%.4f Q_S=%.4f Q_Sigma=%.4f  Q/(Q_S Q_Sigma)=%.4f  (rms residual of the A-fit %.3f) %.0fs'%(k,Q,q1,q2,r,res,time.time()-t),flush=True)
