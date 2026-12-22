# Curated by Paata Ivanisvili
"""D. Moderate s only (|s|<=40): the minimum of the quotient over random sets and by a minimizing search, exact cores from exact_sharp.py.
E. A nontrivial equality case: B touches the end point 0, mu = the log-affine measure for which the threshold x_i(s) is maximal.
F. The same set with the condition tested only on a grid: the quotient is below 1 and increases to the exact value when the grid is refined.
G. The obstruction: sets of Section 4.1 with |A| < delta u + 1 - delta and (0,u) contained in A^#."""
import numpy as np, math, sys, exact_sharp as X
X.S0=np.concatenate([-np.logspace(5,-3,260),[0.],np.logspace(-3,5,200)])
rng=np.random.default_rng(11); SM=np.linspace(-40,40,161)
def Q(B,delta):
    C=X.core(B,delta)
    if not C: return math.inf,0.,C
    A=X.gaps(B); q,s=X.supmax(lambda s:delta*X.lmass(C,s)-X.lmass(A,s),S=SM); return math.exp(-q),s,C
lo=math.inf; cnt=0
for _ in range(600):
    B=X.rand_set(rng); delta=rng.uniform(.05,.95); q,s,C=Q(B,delta); cnt+=bool(C)
    if q<lo: lo,best=q,(delta,s,B,C)
print(f'D. 600 random sets ({cnt} with nonempty core), |s|<=40: smallest quotient {lo:.10f}; delta={best[0]:.3f}, s={best[1]:.3f}, B={X.fmt(best[2])}, core={X.fmt(best[3])}',flush=True)
def E_case(B,delta):
    k=len(B); x,info=X.left_threshold(B,k,B[-1][1],delta); return x,info
for B,delta in (([(0.,.2),(.45,.5)],.5),([(0.,.1),(.2,.24),(.5,.53)],.4),([(0.,.05),(.3,.42)],.7)):
    x,info=E_case(B,delta); s=info[1]; C=[c for c in X.core(B,delta)]
    v=float(np.exp(X.lmass(X.gaps(B),s)-delta*X.lmass([(x,1.)],s))) if math.isfinite(s) else float('nan')
    print(f'E. B={X.fmt(B)}, delta={delta}: core={X.fmt(C)}, threshold x={x:.6f} from component {info[0]} at s={s:.4f}; mu_s(A)/mu_s((x,1))^delta = {v:.10f}; minimum over |s|<=40: {Q(B,delta)[0]:.10f}',flush=True)
B,delta=[(0.,.2),(.45,.5)],.5; A=X.gaps(B)
for h,Sg in ((1/20,(-4.,0.,4.)),(1/40,(-8.,-4.,-2.,0.,2.,4.)),(1/80,tuple(np.linspace(-12,6,19)))):
    G=X.grid_core(B,delta,h,Sg); q=min((float(np.exp(X.lmass(A,s)-delta*X.lmass(G,s))),s) for s in SM); print(f'F. grid h=1/{round(1/h)}, {len(Sg)} values of s: core measure {sum(b-a for a,b in G):.4f}, quotient {q[0]:.4f} at s={q[1]:.1f}; exact core measure {sum(b-a for a,b in X.core(B,delta)):.4f}, exact quotient {Q(B,delta)[0]:.6f}',flush=True)
# G: sets of Section 4.1 (truncated at r_J, where the rest of (u,r_J) is added to B, which makes A smaller)
from math import gamma
def beta_cdf(x,p,n=4000):               # P(T<x), T ~ Beta(p,1-p), by t = w^{1/p}
    w=(np.arange(n)+.5)/n*x**p; t=w**(1/p); return float(((1-t)**(-p)).sum()*x**p/n/p*math.sin(math.pi*p)/math.pi)
for u,delta,dp,M,J in ((.25,.5,.42,60,700),(.3,.6,.52,60,700)):
    r=u+(1-u)*(1-1/M)**np.arange(J+1); Bs=[]
    for j in range(J):
        t=(1/r[j+1]-1)/(1/u-1); al=beta_cdf(min(t,1.),dp); bj=1-al     # alpha(r)=P(Y>r)=P(T<t)
        Bs.append((r[j]-bj*(r[j]-r[j+1]),r[j]))
    Bs=[(u,r[J])]+Bs[::-1]; a=1-sum(d-c for c,d in Bs)
    Bm=[(1-d,1-c) for c,d in reversed(Bs)]; k=len(Bm); th=0.; Sg=np.concatenate([-np.logspace(4,-2,120),[0.],np.logspace(-2,4,120)])
    for i in range(k):
        c,d=Bm[i]; e=[Bm[i]]+Bm[i+1:]; s=Sg; ref=np.where(s<0,c,1.); lM=X.logI(c,1.,s,ref); ends=np.array([b[1] for b in e]); st=np.array([b[0] for b in e[1:]]+[1.])
        L=st-ends; ss=s[:,None]; t=np.abs(ss)*L; top=np.where(ss<0,ends,st); LI=ss*(top-ref[:,None])+np.log(np.maximum(L,1e-300))+np.where(t<1e-5,-t/2,np.log(-np.expm1(-np.maximum(t,1e-300))/np.maximum(t,1e-300)))
        g=LI.max(1)+np.log(np.exp(LI-LI.max(1)[:,None]).sum(1)); lm=(g+(delta-1)*lM)/delta; A_=np.abs(s); la=np.log(np.maximum(A_,1e-300))
        x=np.where(s<0,c+np.logaddexp(la+lm,s*(1-c))/np.where(s<0,s,-1.),1+np.log1p(-np.minimum(A_*np.exp(lm),1-1e-16))/np.where(s>0,s,1.)); x=np.where(A_<1e-9,1-np.exp(lm),x)
        th=max(th,float(x.max()))
    print(f'G. u={u}, delta={delta}, delta\'={dp}, M={M}: |A|={a:.4f} < delta u+1-delta={delta*u+1-delta:.4f} (u^delta={u**delta:.4f}); (0,{1-th:.6f}) belongs to A^# (u={u})',flush=True)
