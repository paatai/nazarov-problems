# Curated by Paata Ivanisvili
"""Usage: equality_and_grid.py ND.  Exact sets A^# from exact_sharp.py.
E. A nontrivial equality case: B touches the end point 0, mu = the log-affine measure for which the threshold x_i(s) is maximal.
F. Why incomplete tests give quotients below 1: the first set of E, but (5.1) is tested only for finitely many slopes, or only for y>=h. Then too many
points are accepted, and the quotient is below 1; it increases to 1 if more instances are tested.
G. The obstruction: sets of Section 4.1 (cells accumulate at u; the rest (u,r_J) is added to B) with |A| < delta u + 1 - delta; A^# contains (0,u) up to r_J-u.
D. ND random sets, moderate slopes |s|<=40 only: the minimum of the quotient."""
import numpy as np, math, sys, exact_sharp as X
X.S0=np.concatenate([-np.logspace(5,-3,260),[0.],np.logspace(-3,5,200)])
rng=np.random.default_rng(11); SM=np.linspace(-40,40,161)
def Q(B,delta):
    C=X.core(B,delta)
    if not C: return math.inf,0.,C
    A=X.gaps(B); q,s=X.supmax(lambda s:delta*X.lmass(C,s)-X.lmass(A,s),S=SM); return math.exp(-q),s,C
for B,delta in (([(0.,.1),(.2,.24)],.4),([(0.,.3),(.4,.42)],.6),([(0.,.05),(.1,.13),(.2,.22)],.3)):
    x,(i,s)=X.left_threshold(B,len(B),B[-1][1],delta); q,sq,C=Q(B,delta); v=float(np.exp(X.lmass(X.gaps(B),s)-delta*X.lmass(C,s))) if math.isfinite(s) else float('nan')
    print(f'E. B={X.fmt(B)}, delta={delta}: A#={X.fmt(C)}, threshold x={x:.8f} from component {i} at s={s:.5f}; mu_s(A)/mu_s(A#)^delta = {v:.12f}; minimum over |s|<=40: {q:.12f} at s={sq:.5f}',flush=True)
B,delta=[(0.,.1),(.2,.24)],.4; A=X.gaps(B)
def quo(x): q,s=X.supmax(lambda s:delta*X.lmass([(x,1.)],s)-X.lmass(A,s),S=SM); return math.exp(-q),s
for Sg in ((0.,),(-6.,0.,6.),(-6.,-3.,0.,3.,6.),tuple(np.linspace(-6,6,25)),tuple(np.linspace(-6,6,401))):
    x=max(float(X.xi(np.array(Sg),i,B,2,delta).max()) for i in range(2)); q,sq=quo(x); print(f'F. the first set of E, (5.1) only for {len(Sg)} value(s) of s in [-6,6]: accepted set ({x:.6f},1), quotient {q:.6f} at s={sq:.2f}',flush=True)
for h in (.05,.02,.01,.001,.0001):
    x=X.left_threshold([(h,.1),(.2,.24)],2,.24,delta)[0]; q,sq=quo(x); print(f'F. the first set of E, (5.1) for all slopes, but only for y>={h}: accepted set ({x:.6f},1), quotient {q:.6f} at s={sq:.2f}',flush=True)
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
lo=math.inf; cnt=0; ND=int(sys.argv[1])
for _ in range(ND):
    B=X.rand_set(rng); delta=rng.uniform(.05,.95); q,s,C=Q(B,delta); cnt+=bool(C)
    if q<lo: lo,best=q,(delta,s,B,C)
print(f'D. {ND} random sets ({cnt} with nonempty core), |s|<=40: smallest quotient {lo:.10f}; delta={best[0]:.3f}, s={best[1]:.3f}, B={X.fmt(best[2])}, core={X.fmt(best[3])}',flush=True)
