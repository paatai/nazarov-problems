# Curated by Paata Ivanisvili
# cells with directional moments: lines from slines
from cell4 import *
from sdp11 import solve11
_sl={}
def lines_for(n,C1,C2,r1,r2,k):
    key=(n,C1,C2,r1,r2,k)
    if key not in _sl: _sl[key]=slines(n,C1,C2,r1,r2,k)
    return _sl[key]
def try5(n,C1,C2,r1,r2,th,kw={},c=None,show=True,opts=()):
    B=cell4(n,C1,C2,r1,r2,th,c)
    if B is None: return None
    a=dict(BASE,Yb=True,zc=True,mult=('eta','lam','gam','mu','beta','b4')); a.update(kw); dk=a['dk']; a['dlines']=[lines_for(n,C1,C2,r1,r2,k) for k in dk]
    if 'cum' in opts: As4=B.hg*B.hs2; a['cum']=28.223*n*(n*(n+2)*(n+4)*(n+6)/24)*((n+4)*As4/(n*(n+2)**2))**2
    if 'kp' in opts:
        r,R=B.r,B.R; a['kp']=[]
        for j in dk:
            for ell in (r,.88,.94,1.0):
                al=ell**(2*j+1); xx=np.linspace(r,max(ell,r),2000); be=max(0.0,float((al*xx**(n-1.0)-xx**(n+2.0*j)).max()))*1.001 if ell>r else 0.0
                if ell>=r: a['kp'].append((j,j,al,1,be))
            a['kp'].append((j,j,R**(2*j+1),-1,0.0))
    if 'P2' in opts: As4=B.hg*B.hs2; a['norms']=[(2,n+4,64*n*(n*(n+2)/2)*((n+4)*As4/(n*(n+2)**2))**2)]
    P=solve11(B,xg=ngrid(B.r,B.R),**a)
    if show: print("n=%d C=[%.4f,%.4f] r0=[%.4f,%.4f] c=[%.4f,%.4f] R=%.3f %s eps %.2e cpu %.1f it %d"%(n,C1,C2,r1,r2,B.c0,B.c1,B.R,P.status,P.eps,P.time,P.it),opts,kw,flush=True)
    return P
if __name__=="__main__":
    n=int(sys.argv[1]); th=float(sys.argv[2])
    for (C,s,dC,dr) in eval(sys.argv[3]):
        r0=s*L0(C,n)
        for (o,kw) in eval(sys.argv[4]): try5(n,C-dC,C+dC,r0-dr,r0+dr,th,kw,opts=o)
