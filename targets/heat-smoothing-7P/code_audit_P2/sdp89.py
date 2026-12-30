# Curated by Paata Ivanisvili
# Own SDP for the hypotheses of Theorem 8 (flat) and Theorem 9 (cube) on finite level sets; exact treatment of "for every u" (matrix Lukacs on each cell)
import cvxpy as cp, numpy as np, sys, time
from fractions import Fraction as Fr
def solve(pr):
    for kw in (dict(solver=cp.CLARABEL),dict(solver=cp.CLARABEL,equilibrate_enable=True,equilibrate_max_iter=50,static_regularization_constant=1e-7),dict(solver=cp.SCS,eps=1e-7,max_iters=200000)):
        try:
            pr.solve(**kw)
            if pr.status in ("optimal","optimal_inaccurate"): return
        except Exception as e: pass
def orb(s): a,b,c,d=s; return min([(a,b,c,d),(d,c,b,a),(b,a,d,c),(c,d,a,b)])
sh=lambda s:(s[1],s[2],s[3],s[0])
def setup(Sv):
    keys={}
    for s in ((a,b,c,d) for a in Sv for b in Sv for c in Sv for d in Sv): keys.setdefault(orb(s),len(keys))
    return keys
def flat(Sv,ret=False):
    Sv=[float(x) for x in Sv]; keys=setup(Sv); m=len(keys); be=cp.Variable(m); a0=cp.Variable(m); c=cp.Variable()
    pairs=[(x,y) for x in Sv for y in Sv]
    q=lambda p,r:(p[0],p[1],r[1],r[0])
    lo={p:(np.sqrt(p[0])-np.sqrt(p[1]))**2 for p in pairs}; hi={p:(np.sqrt(p[0])+np.sqrt(p[1]))**2 for p in pairs}
    br=sorted(set([round(v,12) for v in list(lo.values())+list(hi.values())])); cons=[]
    def mats(P):
        N=len(P); idx=np.array([[keys[orb(q(p,r))] for r in P] for p in P]); idx1=np.array([[keys[orb(sh(q(p,r)))] for r in P] for p in P])
        S=np.array([[sum(p)+sum(r) for r in P] for p in P]); dd=np.array([[(p[0]-p[1])*(r[0]-r[1])/4 for r in P] for p in P])
        B=cp.reshape(be[idx.flatten()],(N,N),order="C"); B1=cp.reshape(be[idx1.flatten()],(N,N),order="C")
        A=S/4-c*np.ones((N,N))+.5*(cp.reshape(a0[idx.flatten()],(N,N),order="C")-cp.reshape(a0[idx1.flatten()],(N,N),order="C"))
        return B,B1,A,S,dd
    done=set()
    for u0,u1 in zip(br[:-1],br[1:]):
        mid=(u0+u1)/2; P=[p for p in pairs if lo[p]<=mid<=hi[p]]
        if not P: continue
        B,B1,A,S,dd=mats(P); N=len(P)
        if tuple(P) not in done: cons.append((B+B.T)/2>>0); done.add(tuple(P))
        # Q(u)=C2 u^2+C1 u+C0 >=0 on [u0,u1]: Q = [I uI]M[I;uI]+(u-u0)(u1-u)W
        C2=B1+.5*B; C1=A-.5*cp.multiply(B,S); C0=2*cp.multiply(B,dd)
        M=cp.Variable((2*N,2*N),PSD=True); W=cp.Variable((N,N),PSD=True)
        cons+=[C2==M[N:,N:]-W, C1==M[:N,N:]+M[N:,:N]+(u0+u1)*W, C0==M[:N,:N]-u0*u1*W]
    P=[(x,x) for x in Sv]; B,B1,A,S,dd=mats(P); X=A-.5*cp.multiply(B,S); cons+=[(X+X.T)/2>>0,(B+B.T)/2>>0]
    pr=cp.Problem(cp.Maximize(c),cons); solve(pr)
    if ret: return c.value,keys,be.value,a0.value
    return c.value,pr.status
def cube(Sv,ret=False):
    keys=setup(Sv); m=len(keys); be=cp.Variable(m); a0=cp.Variable(m); g0=cp.Variable(m); c=cp.Variable(); cons=[]
    pairs=[(x,y) for x in Sv for y in Sv]; q=lambda p,r:(p[0],p[1],r[1],r[0])
    for t in range(0,2*max(Sv)+1):
        P=[p for p in pairs if abs(p[0]-p[1])<=t<=sum(p) and (sum(p)-t)%2==0]
        if not P: continue
        def mk(v,P,shift): 
            idx=np.array([[keys[orb(sh(q(p,r)) if shift else q(p,r))] for r in P] for p in P]); return cp.reshape(v[idx.flatten()],(len(P),len(P)),order="C")
        S=np.array([[sum(p)+sum(r) for r in P] for p in P]); dd=np.array([[(p[0]-p[1])*(r[0]-r[1])/4 for r in P] for p in P]); N=len(P)
        B=mk(be,P,0); B1=mk(be,P,1); A=S/2-c*np.ones((N,N))+.5*(mk(a0,P,0)-mk(a0,P,1))
        if t>=1: cons.append((B+B.T)/2>>0)
        X=A+(B1+.5*B)*t-.5*cp.multiply(B,S)+(2/t*cp.multiply(B,dd) if t else 0); cons.append((X+X.T)/2>>0)
        P2=[p for p in P if sum(p)>=t+2]
        if P2: Y=2*mk(be,P2,0)+mk(g0,P2,0)-mk(g0,P2,1)-1; cons.append((Y+Y.T)/2>>0)
    pr=cp.Problem(cp.Maximize(c),cons); solve(pr)
    if ret: return c.value,keys,be.value,a0.value,g0.value
    return c.value,pr.status
if __name__=="__main__":
    import warnings; warnings.filterwarnings("ignore")
    for S in ([1],[1,2],[1,1.5,2],[1,1.25,1.5,2]):
        t=time.time(); r=flat(S); print("flat",S,"c =",round(float(r[0]),6),r[1],round(time.time()-t,1),"s",flush=True)
    for S in ([8,10,12,14],[4,5,6,7,8],[1,2,3,4,5,6]):
        t=time.time(); r=cube(S); print("cube",S,"c =",None if r[0] is None else round(float(r[0]),6),"c/d =",None if r[0] is None else round(float(r[0])/min(S),6),r[1],round(time.time()-t,1),"s",flush=True)
