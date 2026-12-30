# Curated by Paata Ivanisvili
# cells of the covariance position with the entropy cut; formulation of sdp10 without directional moments
from sl import *
from region import En,Sn,smax
from sdp10 import solve10
import sys,time
def c_range(n,C1,C2,r1,r2,th):
    """c-interval of the slanted cell: c>=max(theta,C A), A>=max(1,s^n e^-E_n); c<=C s; None if empty"""
    N=12; Cs=np.linspace(C1,C2,N+1); L=np.array([L0(C,n) for C in Cs]); lo=9.0; hi=0.0
    for i in range(N):
        s1=max(1.0,r1/L[i+1]); s2=min(Sn(n),r2/L[i])
        if s2<s1: continue
        a=max(1.0,np.exp(n*np.log(s1)-En(n))); lo=min(lo,Cs[i]*a); hi=max(hi,Cs[i+1]*s2)
    lo=max(lo,th); return (lo*(1-1e-10),hi*(1+1e-10)) if hi>lo else None
BASE=dict(dk=(),Yb=False,letw=True,zc=False,mult=('eta','lam','gam','mu','b4'),tol=1e-6,maxit=70)
def cell4(n,C1,C2,r1,r2,th,c=None):
    cr=c or c_range(n,C1,C2,r1,r2,th)
    if cr is None: return None
    B=slant_cell(n,C1,C2,r1,r2,cr[0],cr[1]); B.hs2=min(Sn(n),r2/L0(C1,n))**2*(1+1e-9); return B
def try4(n,C1,C2,r1,r2,th,kw={},c=None,show=True):
    B=cell4(n,C1,C2,r1,r2,th,c)
    if B is None: return None
    P=solve10(B,xg=ngrid(B.r,B.R),**dict(BASE,**kw))
    if show: print("n=%d C=[%.4f,%.4f] r0=[%.4f,%.4f] c=[%.4f,%.4f] R=%.3f %s eps %.2e cpu %.1f it %d"%(n,C1,C2,r1,r2,B.c0,B.c1,B.R,P.status,P.eps,P.time,P.it),flush=True)
    return P
if __name__=="__main__":
    n=int(sys.argv[1]); th=float(sys.argv[2])
    for (C,s) in eval(sys.argv[3]):
        r0=s*L0(C,n)
        for (dC,dr) in eval(sys.argv[4]): try4(n,C-dC,C+dC,r0-dr,r0+dr,th)
