# Curated by Paata Ivanisvili
# Bakry-Emery curvature of birth-death chains: largest kappa with Gamma_2 >= kappa Gamma pointwise (Gamma_2(f) = (1/2)[2 Gamma(f,Nf) - N Gamma(f)], L=-N)
import numpy as np, math
def curv(b,d):       # b[j] up-rates (b[-1]=0), d[j] down-rates (d[0]=0)
    n=len(b);N=np.diag(b+d)-np.diag(b[:-1],1)-np.diag(d[1:],-1);G=[]
    for x in range(n):
        A=np.zeros((n,n))
        for y,r in ((x+1,b[x]),(x-1,d[x])):
            if 0<=y<n and r>0:v=np.zeros(n);v[y]=1;v[x]=-1;A+=.5*r*np.outer(v,v)
        G.append(A)
    out=[]
    for x in range(n):
        G2=.5*(G[x] @ N+N.T @ G[x]-sum(N[x,y]*G[y] for y in range(n)));I=[y for y in range(max(0,x-2),min(n,x+3)) if y!=x];A=G2[np.ix_(I,I)];B=G[x][np.ix_(I,I)]      # f(x)=0 wlog
        lo,hi=-50.,50.
        for _ in range(60):
            k=(lo+hi)/2
            if np.linalg.eigvalsh(A-k*B)[0]>=-1e-11:lo=k
            else:hi=k
        out.append(lo)
    return np.array(out)
for q in (1.2,2.,6.,9.):
    M=14;b=np.full(M+1,q);b[-1]=0;d=np.ones(M+1);d[0]=0;c=curv(b,d);print('q %.1f constant rates, reflecting ends: curvature at j=0,1,2, middle, M-1, M: %s  min %.4f'%(q,np.round(np.r_[c[:3],c[7],c[-2:]],4),c.min()))
    kap=.05;d2=1+kap*np.arange(M+1);d2[0]=0;c=curv(b,d2);print('     down-rates 1+.05 j: min %.4f'%c.min())
