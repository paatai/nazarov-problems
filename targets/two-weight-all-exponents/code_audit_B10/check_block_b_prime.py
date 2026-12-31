# Curated by Paata Ivanisvili
# n017 B10, audit, Proposition (b') of the report (issue I2): the block y_i=2^-i e1 (i<=K1=ceil(K^(q/2))), sigma=sum u_i^-q delta, u_i=2^-i; x_j=2^j e2 (j<=K), w=sum K^-1 h_j^-p delta, h_j=2^-jN, for p<=2.
# In the variables psi_i=u_i^(1-q)f(y_i), G_j=h_j^(1-p)g(x_j) everything is a finite matrix A_{ji}=(1+4^(-i-j))^(-N/2) (n=2, N=3): |f|=|psi|_{l^p}, |Tf|=(K^-1 sum_j |(A psi)_j|^p)^(1/p),
# |g|=(K^-1 sum G_j^q)^(1/q), |T*g|=(sum_i |K^-1 sum_j A_ji G_j|^q)^(1/q).
# Printed: norm (test psi=1, exact up to a factor near 1), sup over single tests g in G_alpha (all intervals of indices, c on a grid, both signs), upper bound for all families (constant C1=sup sum|psi|/(sum psi^2)^(1/2)), tests of T* on 1_R.
import numpy as np
N=3
for p in (1.5,1.2,2.0):
    q=p/(p-1)
    for K in (4,16,36):
        K1=int(np.ceil(K**(q/2)-1e-9))
        if K1>300: continue
        i=np.arange(1,K1+1); j=np.arange(1,K+1); A=(1+4.0**(-i[None,:]-j[:,None]))**(-N/2)
        nT=lambda s:((abs(A @ s)**p).mean())**(1/p); out=[]
        norm=nT(np.ones(K1))/K1**(1/p)
        cs=np.concatenate([[0],2.0**np.arange(1,-min(K1,60)-3,-.5),-2.0**np.arange(1,-min(K1,60)-3,-.5)])
        for al in (0.,1.,2.,q-1,3.5):
            b=0;c1=0
            for c in cs:
                d=2.0**(-i.astype(float))-c; lg=(q-1)*i*np.log(2)+al*np.log(np.where(d==0,1,abs(d))); 
                for sg in (0,1):
                    s0=np.sign(d) if sg else np.ones(K1); s0=np.where((d==0)&((al>0)|(sg==1)),0,s0)
                    for lo in range(0,K1,max(1,K1//12)):
                        for hi in range(lo+1,K1+1,max(1,K1//40)):
                            l=lg[lo:hi]; v=s0[lo:hi]*np.exp(l-l.max()); 
                            if not v.any(): continue
                            s=np.zeros(K1); s[lo:hi]=v; b=max(b,nT(s)/(abs(s)**p).sum()**(1/p)); c1=max(c1,abs(s).sum()/np.sqrt((s**2).sum()))
            out.append('a=%.1f%s: %.2f (families <= %.2f)'%(al,' (extremal)' if abs(al-q+1)<1e-9 else '',b,c1))
        ts=0
        for lo in range(K):
            for hi in range(lo+1,K+1):
                G=np.zeros(K); G[lo:hi]=2.0**(N*(p-1)*(j[lo:hi]-j[hi-1])); ts=max(ts,((abs(A.T @ G/K)**q).sum())**(1/q)/((G**q).mean())**(1/q))
        c2=1/(1-2.0**(-N*(p-1)))
        print('p=%.1f K=%2d K1=%3d: norm >= %.2f (K^.5=%.1f); tests of T: %s; tests of T* on 1_R phi(x1): single %.2f, families <= %.2f'%(p,K,K1,norm,K**.5,'; '.join(out),ts,c2*K1**(1/q)*K**-.5),flush=True)
