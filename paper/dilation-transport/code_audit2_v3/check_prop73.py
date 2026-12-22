# Independent check of Proposition 7.3 (optional_1.diff): the sets C, B of its proof for several measures on the line.
# For every x in C (dense grid in F plus all end points): |B cap [x,T(x)]| <= delta |T(x)-x|; mu(C)=s; mu(A)=1-(1-4e)(1-e)q.
import numpy as np
from scipy import stats
def run(name,mu,delta,s,k,tau,N):
    e=1/k; assert N%k==0 and k>8 and 0<tau<=min(s/4,1-s)
    q=min(1-s,delta); j=np.arange(N); r=j/N
    th=np.full(N,1-s); th[(j>=N//k)&(j<2*N//k)]-=tau; th[(j>=N-2*N//k)&(j<N-N//k)]+=tau
    muC=1-th.sum()/N
    L=(j+1-th)/N                                 # C over the cell j is [j/N, L_j]
    mid=(j>=2*N//k)&(j<N-2*N//k)
    bl=L[mid]; br=bl+(1-e)*q/N; muB=(br-bl).sum()
    m=10
    v=np.concatenate([(j[:,None]/N+(L-j/N)[:,None]*np.linspace(0,1,m)).ravel()]); v=v[(v>0)]; jj=np.minimum((v*N+1e-9).astype(int),N-1)
    S=np.concatenate([[0],np.cumsum(1-th)])/N
    FT=np.minimum((S[jj]+v-jj/N)/s,1)
    x=mu.ppf(v); T=mu.ppf(FT); xl=mu.ppf(bl); xr=mu.ppf(br); c=np.concatenate([[0],np.cumsum(xr-xl)])
    def cum(y):
        i=np.searchsorted(xl,y,side='right'); base=c[np.maximum(i-1,0)]*(i>0)
        last=np.where(i>0,np.minimum(y,xr[np.maximum(i-1,0)])-xl[np.maximum(i-1,0)],0)
        return base+last
    fin=np.isfinite(T); b=cum(T[fin])-cum(x[fin]); len_=T[fin]-x[fin]; ok=b>0
    rr=b[ok]/len_[ok]; ratio=rr.max(); vm=v[fin][ok][rr.argmax()]
    print('%-18s delta=%.2f s=%.2f eps\'=1/%d tau=%.3f N=%d: mu(C)=%.6f mu(A)=%.4f  max{s,1-delta}=%.2f  max |B cap [x,Tx]|/|Tx-x| = %.7f at F(x)=%.3f <= delta: %s; T>=x: %s'%(name,delta,s,k,tau,N,muC,1-muB,max(s,1-delta),ratio,vm,ratio<=delta,(FT-v).min()>-1e-12))
for name,mu in (('uniform',stats.uniform()),('exponential',stats.expon()),('Pareto (kappa=-1)',stats.pareto(1.0)),('normal',stats.norm())):
    run(name,mu,.5,.6,10,.01,50000)
    run(name,mu,.5,.3,10,.005,50000)
    run(name,mu,.1,.95,10,.01,50000)
    run(name,mu,.5,.6,10,.1,2000)
