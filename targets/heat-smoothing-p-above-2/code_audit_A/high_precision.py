"""High precision check of D_s(R)/E RNR for symmetric R (mpmath): orthonormal polynomials by the discrete Stieltjes procedure."""
import sys, numpy as np
from mpmath import mp, mpf, binomial, exp, log, sqrt, log1p
import symmetric_ed as S
from scipy.optimize import minimize
def expdeg(w,g,n):
    """sum_i i c_i^2 for g in L2(w), nodes k=0..n; also returns sum c_i^2 / ||g||^2"""
    x=[mpf(k)-mpf(n)/2 for k in range(n+1)]; pm=[mpf(0)]*(n+1); nm=mpf(1); W=sum(w); p=[1/sqrt(W)]*(n+1); tot=mpf(0); s2=mpf(0); b=mpf(0)
    for i in range(n+1):
        c=sum(w[k]*p[k]*g[k] for k in range(n+1)); tot+=i*c*c; s2+=c*c
        if i==n: break
        a=sum(w[k]*x[k]*p[k]*p[k] for k in range(n+1)); q=[(x[k]-a)*p[k]-b*pm[k] for k in range(n+1)]; b=sqrt(sum(w[k]*q[k]*q[k] for k in range(n+1))); pm,p=p,[v/b for v in q]
    return tot,s2/sum(w[k]*g[k]**2 for k in range(n+1))
def ratio_hp(logR,n,s,dps):
    mp.dps=dps; s=mpf(s); B=[binomial(n,k)/mpf(2)**n for k in range(n+1)]; L=[mpf(v) for v in logR]
    a,qa=expdeg([B[k]*exp(2*s*L[k]) for k in range(n+1)],[exp((1-s)*L[k]) for k in range(n+1)],n); b,qb=expdeg(B,[exp(L[k]) for k in range(n+1)],n); return float(a/b),float(qa),float(qb)
def fam(n,p):
    k=np.arange(n+1); be=1/(1+np.exp(-p[1])); lp=(n-k)*np.log1p(-be)+k*np.log1p(be); return .5*np.logaddexp(np.log1p(-1/(1+np.exp(-p[0]))),-np.logaddexp(0,-p[0])+lp)
if __name__=='__main__':
    for s,n,pts in ((.1,80,[(-44.36,4.98)]),(.5,80,[(-41.37,4.95)]),(.1,160,[(-95,5.1),(-100,5.1),(-97,5.6)]),(.5,160,[(-88,5.3),(-95,5.3),(-95,6.0),(-100,5.6)])):
        v=[ratio_hp(fam(n,p),n,s,120) for p in pts]; print(f's={s} n={n}: '+', '.join(f'{r[0]:.5f} at log eta={p[0]}, logit beta={p[1]}' for r,p in zip(v,pts)),flush=True)
