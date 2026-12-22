# Curated by Paata Ivanisvili
# Class I (or O): show E|grad log h|^2 < E log(h/rho) on the exact linear relaxation, box by box in z_6 (or z_4,z_6)
import sys,numpy as np,time,highspy
from numpy.polynomial.legendre import leggauss
argv=sys.argv[:]
cls,n,Mr,K,boxf=argv[1],int(argv[2]),int(argv[3]),int(argv[4]),argv[5]
sys.argv=['exlp.py',cls,str(n),str(Mr),'0','4']
src=open('exlp.py').read().replace("np.savez('/tmp/work/bp5i/box_%s.npz'%cls,lo=lo,hi=hi)","")
exec(src)
INF=highspy.kHighsInf
class LP:
    def __init__(s,A,b,lb,ub):
        s.h=highspy.Highs();s.h.setOptionValue('output_flag',False)
        A=csr_matrix(A);m_,n_=A.shape;s.n=n_
        lpm=highspy.HighsLp();lpm.num_col_=n_;lpm.num_row_=m_;lpm.col_cost_=np.zeros(n_);lpm.col_lower_=np.asarray(lb,float);lpm.col_upper_=np.asarray(ub,float)
        lpm.row_lower_=np.full(m_,-INF);lpm.row_upper_=np.asarray(b,float)
        lpm.a_matrix_.format_=highspy.MatrixFormat.kRowwise;lpm.a_matrix_.start_=A.indptr;lpm.a_matrix_.index_=A.indices;lpm.a_matrix_.value_=A.data
        s.h.passModel(lpm)
    def max(s,c):
        s.h.changeColsCost(s.n,np.arange(s.n,dtype=np.int32),-np.asarray(c,float));s.h.run()
        st=s.h.getModelStatus()
        if st==highspy.HighsModelStatus.kInfeasible: return None
        assert st==highspy.HighsModelStatus.kOptimal,st
        return -s.h.getInfo().objective_function_value
# ---- cells
NC=M_*n;ncol=N+NC
gx,gw=leggauss(4);gx=(gx+1)/2;gw=gw/2
CELL=[];XQ=[];WQ=[];CQ=[]
det=abs(np.linalg.det(T))
for m in range(M_):
    for l in range(n):
        c=m*n+l
        P0=V[idx(m,l)];P1=V[idx(m+1,l)];P2=V[idx(m,l+1)];P3=V[idx(m+1,l+1)]
        for tri in ((P0,P2,P3),(P0,P1,P3)):
            ar=np.linalg.det(np.array(tri))
            if abs(ar)<1e-14: continue
            for a,wa in zip(gx,gw):
                for b_,wb in zip(gx,gw):
                    y=(1-a)*tri[0]+a*(1-b_)*tri[1]+a*b_*tri[2];r=np.linalg.norm(y)
                    XQ.append(y/r);WQ.append(wa*wb*a*abs(ar)/r**3);CQ.append(c)
XQ=np.array(XQ);WQ=np.array(WQ);WQ/=WQ.sum();CQ=np.array(CQ)
wc=np.bincount(CQ,WQ,minlength=NC)
IQ=np.asarray(interp(XQ).todense())                          # values of gbar at the quadrature points
gbar=np.zeros((NC,N))
np.add.at(gbar,CQ,IQ*WQ[:,None]);gbar/=wc[:,None]            # cell average of gbar
sel=np.arange(len(XQ))[::3]
AQ=np.array([avg_row(u) for u in XQ[sel]]);wsel=np.bincount(CQ[sel],WQ[sel],minlength=NC)
AVC=np.zeros((NC,N));np.add.at(AVC,CQ[sel],AQ*WQ[sel][:,None]);AVC/=wsel[:,None]   # cell average of Rgbar
rows=[];rhs=[]
for c in range(NC):
    r=np.zeros(ncol);r[N+c]=1;r[:N]-=gbar[c];rows.append(r);rhs.append(0.)
    for lam in LAM:
        r=np.zeros(ncol);r[N+c]=-1;r[:N]-=2*AVC[c]/lam**3;rows.append(r);rhs.append(-3/lam**2)
AL=.02
near=np.zeros(len(XQ),int)
cellnodes=np.array([[idx(m,l),idx(m+1,l),idx(m,l+1),idx(m+1,l+1)] for m in range(M_) for l in range(n)])
dd=np.stack([np.einsum('ij,ij->i',XQ,U[cellnodes[CQ,j]]) for j in range(4)],1)
near=cellnodes[CQ,dd.argmax(1)]
IX2=np.asarray(interp((U[near]-AL*XQ)).todense())         # g(U_p - AL x) <= IX2
LB=-IX2/AL; LB[np.arange(len(XQ)),near]+=1/(AL*nv[near])   # g(x) >= (g(U_p)-g(U_p-AL x))/AL
low=np.zeros((NC,N));np.add.at(low,CQ,LB*WQ[:,None]);low/=wc[:,None]
print('ball: cell averages upper %.6f lower %.6f'%((gbar@nv).max(),(low@nv).min()))
for c in range(NC):
    r=np.zeros(ncol);r[N+c]=-1;r[:N]+=low[c];rows.append(r);rhs.append(0.)
rows=np.array(rows);rhs=np.array(rhs)
# ---- harmonics
ks,Bq,_=B.basis(K,XQ,WQ) if K<=60 else B.basis(K,XQ,WQ)
Zq=Bq[:,0,:];lamk=np.array([B.mk(k)/2 for k in ks]);Lk=ks*(ks+1.);muk=Lk*lamk**2
print('modes',len(ks),'cells',NC,'orth err %.1e'%np.abs((Zq*WQ)@Zq.T-np.eye(len(ks))).max(),flush=True)
cellnodes=np.array([[idx(m,l),idx(m+1,l),idx(m,l+1),idx(m+1,l+1)] for m in range(M_) for l in range(n)])
nrmc=np.array([np.linalg.norm(V[cn],axis=1) for cn in cellnodes])
base=csr_matrix(np.vstack([np.hstack([np.array(Ac+Ap),np.zeros((len(Ac+Ap),NC))]),rows]));baseb=np.concatenate([bc,bp,rhs])
def zrows(lo,hi):
    """linear bounds  L_k(x) <= E[g^-2 Z_k] <= U_k(x)"""
    lc=lo[cellnodes].min(1)-.003;hc=np.minimum(hi[cellnodes].max(1)*1.003,1.2)
    s1=(lc**-2-hc**-2)/(hc-lc);s0=lc**-2+s1*lc               # secant  g^-2 <= s0-s1 g
    mid=(lc+hc)/2;t0_=3/mid**2;t1=2/mid**3                   # tangent g^-2 >= t0-t1 g
    U0=np.zeros(len(ks));Ug=np.zeros((len(ks),ncol));L0=np.zeros(len(ks));Lg=np.zeros((len(ks),ncol))
    for k in range(len(ks)):
        z=Zq[k];zp=np.maximum(z,0);zm=np.maximum(-z,0)
        ap=np.bincount(CQ,WQ*zp,minlength=NC);am=np.bincount(CQ,WQ*zm,minlength=NC)
        # upper: s0*ap - s1*int g zp - t0*am + t1*int g zm ; int g z* = int gbar z* - (deficit) , deficit in [0, D max z*], D=wc(gbar_c-G_c)
        zmax=np.maximum.reduceat(zp,np.searchsorted(CQ,np.arange(NC)));zmn=np.maximum.reduceat(zm,np.searchsorted(CQ,np.arange(NC)))
        zmi=np.minimum.reduceat(z,np.searchsorted(CQ,np.arange(NC)));zma=np.maximum.reduceat(z,np.searchsorted(CQ,np.arange(NC)))
        U0[k]=(s0*ap-t0_*am).sum();L0[k]=(t0_*ap-s0*am).sum()
        Ug[k,:N]=-((s1[CQ]*zp-t1[CQ]*zm)*WQ)@IQ
        Lg[k,:N]=-((t1[CQ]*zp-s1[CQ]*zm)*WQ)@IQ
        # deficits: + s1*def+ - t1*def-  <= max over the cell of (s1 zp - t1 zm) * D
        du=np.where(zma>0,s1*np.maximum(zma,0),t1*zma); dl=np.where(zmi<0,s1*zmi,t1*zmi)
        Ug[k,:N]+=(du*wc)@gbar;Ug[k,N:]-=du*wc
        Lg[k,:N]+=(dl*wc)@gbar;Lg[k,N:]-=dl*wc
    return U0,Ug,L0,Lg
def erow(lo,hi):
    """e >= E k(g), k(g)=log g+1-g^-2 concave: secant on every cell"""
    lc=lo[cellnodes].min(1)-.003;hc=hi[cellnodes].max(1)*1.003
    kf=lambda x: np.log(x)+1-x**-2
    k1=(kf(hc)-kf(lc))/(hc-lc);k0=kf(lc)-k1*lc
    r=np.zeros(ncol);r[N:]=wc*k1;return (wc*k0).sum(),r
def system(lo,hi,extra=None):
    Aa,ba=axis_rows(lo,hi);A=[base,csr_matrix(np.hstack([np.array(Aa),np.zeros((len(Aa),NC))]))];b=[baseb,np.array(ba)]
    if extra: A.append(csr_matrix(np.array([x[0] for x in extra])));b.append(np.array([x[1] for x in extra]))
    lb=np.concatenate([lo*nv,np.full(NC,.8)]);ub=np.concatenate([hi*nv,np.full(NC,1.25)])
    return LP(vstack(A),np.concatenate(b),lb,ub)
def tighten(lo,hi,extra=None,nodes=None):
    P_=system(lo,hi,extra);nl=lo.copy();nh=hi.copy()
    for i in (range(N) if nodes is None else nodes):
        c=np.zeros(ncol);c[i]=1/nv[i]
        v=P_.max(c)
        if v is None: return None
        nh[i]=min(hi[i],v+1e-7);nl[i]=max(lo[i],-P_.max(-c)-1e-7)
    return nl,nh
