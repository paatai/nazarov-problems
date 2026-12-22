# Curated by Paata Ivanisvili
"""D. Moderate s only (|s|<=40): the minimum of the quotient over random sets and by a minimizing search, exact cores from exact_sharp.py.
E. A nontrivial equality case: B touches the end point 0, mu = the log-affine measure for which the threshold x_i(s) is maximal.
F. The same set with the condition tested only on a grid: the quotient is below 1 and increases to the exact value when the grid is refined.
G. The obstruction: sets of Section 4.1 (cells accumulate at u; the rest (u,r_J) is added to B) with |A| < delta u + 1 - delta; A^# contains (0,u) up to r_J-u."""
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
for B,delta in (([(0.,.1),(.2,.24)],.4),([(0.,.3),(.4,.42)],.6),([(0.,.05),(.1,.13),(.2,.22)],.3)):
    x,(i,s)=X.left_threshold(B,len(B),B[-1][1],delta); q,sq,C=Q(B,delta); v=float(np.exp(X.lmass(X.gaps(B),s)-delta*X.lmass(C,s))) if math.isfinite(s) else float('nan')
    print(f'E. B={X.fmt(B)}, delta={delta}: A#={X.fmt(C)}, threshold x={x:.8f} from component {i} at s={s:.5f}; mu_s(A)/mu_s(A#)^delta = {v:.12f}; minimum over |s|<=40: {q:.12f} at s={sq:.5f}',flush=True)
B,delta=[(0.,.1),(.2,.24)],.4; A=X.gaps(B)
for h,Sg in ((1/20,(-4.,0.,4.)),(1/40,(-8.,-4.,-2.,0.,2.,4.)),(1/80,tuple(np.linspace(-12,6,19)))):
    G=X.grid_core(B,delta,h,Sg); q=min((float(np.exp(X.lmass(A,s)-delta*X.lmass(G,s))),s) for s in SM); print(f'F. grid h=1/{round(1/h)}, {len(Sg)} values of s: core measure {sum(b-a for a,b in G):.4f}, quotient {q[0]:.4f} at s={q[1]:.1f}; exact core measure {sum(b-a for a,b in X.core(B,delta)):.4f}, exact quotient {Q(B,delta)[0]:.6f}',flush=True)
# G: sets of Section 4.1 (truncated at r_J, where the rest of (u,r_J) is added to B, which makes A smaller)
from math import gamma
def beta_cdf(x,p,n=4000):               # P(T<x), T ~ Beta(p,1-p), by t = w^{1/p}
    w=(np.arange(n)+.5)/n*x**p; t=w**(1/p); return float(((1-t)**(-p)).sum()*x**p/n/p*math.sin(math.pi*p)/math.pi)
for u,delta,dp,M,J in ((.25,.5,.42,60,400),(.3,.6,.52,60,400)):
    r=u+(1-u)*(1-1/M)**np.arange(J+1); Bs=[]
    for j in range(J):
        t=(1/r[j+1]-1)/(1/u-1); al=beta_cdf(min(t,1.),dp); bj=1-al     # alpha(r)=P(Y>r)=P(T<t)
        Bs.append((r[j]-bj*(r[j]-r[j+1]),r[j]))
    Bs=[(u,r[J])]+Bs[::-1]; a=1-sum(d-c for c,d in Bs)
    Bm=[(1-d,1-c) for c,d in reversed(Bs)]; k=len(Bm); Sg=np.concatenate([-np.logspace(5,-2,90),[0.],np.logspace(-2,5,90)])
    th=max(max(min(1.,c+(d-c)/delta) for c,d in Bm),max(float(X.xi(Sg,i,Bm,k,delta).max()) for i in range(k)))
    print(f'G. u={u}, delta={delta}, delta\'={dp}, M={M}: |A|={a:.4f} < delta u+1-delta={delta*u+1-delta:.4f} (u^delta={u**delta:.4f}); (0,{1-th:.6f}) belongs to A^# (r_J-u={r[J]-u:.1e})',flush=True)
