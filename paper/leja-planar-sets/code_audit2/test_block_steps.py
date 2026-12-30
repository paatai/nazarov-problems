# Curated by Paata Ivanisvili
# The single steps of the proof of Lemma 8.3 (second moments) on Leja sequences. All ratios lhs/rhs must be at most 1 (up to O(eps/sigma)).
#  s1: kappa1 p_m <= gamma_m;  s2: gamma_m <= 4 kappa1 p_m;  s3: p_m a_m/2 <= decrease of the potential when B_m is added;
#  s4: sum gamma_m a_m <= 32 kappa1 (T+1);  s5: P(F_i and F_m) <= (2/kappa1) p_i g(x_m,x_i) (exact value p_i p_m(x_i) by the strong Markov property);
#  s6: (for a class with one element and a_m = 0 this is an equality) E X^2 <= (1+8h/kappa1) E X on each class, for h = largest a_m of the class (sharpest admissible choice);  s7: E X <= 1+8h/kappa1, same h.
import numpy as np
from leja_num import poly,cantor,leja
from test_sec8 import solve,green,sets
for nm,Z in sets.items():
    n=96; x=leja(Z,n+1,Z[137]); d=.05/n**2; sig=d/(3*np.e); eps=sig**2/n; k1=np.log(2*n/sig); N=n
    LZ=np.zeros(len(Z));T=0
    for M in range(1,n+1):
        LZ=LZ+np.log(np.abs(Z-x[M-1])+1e-300);top=LZ.max();xs=x[:M];D=np.abs(xs[:,None]-xs[None]);np.fill_diagonal(D,eps);T=max(T,(top-np.log(D).sum(1)).max())
    R={k:[-np.inf,0] for k in ('s1','s2','s3','s4','s5','s6 (one element)','s6 (two or more)','s7')}; big=0
    def up(k,a,b):
        R[k][0]=max(R[k][0],a/b);R[k][1]+=1
    for y in [x[3]+eps*1.0001,x[70]+eps*1.0001j,x[N//2]+eps*1.0001j,x[N-2]-eps*1.0001,(x[5]+x[6])/2,Z[777],x[60]+3*sig]:
        for r in range(2,7):
            a,b=N-2**r,N-2**(r-1); I=list(range(max(a,0),b)); p={};gm={};am={};pp={}
            for m in I:
                E1=x[m+1:N+1];E0=x[m:N+1]; g,_=green(E1,eps,y,x[m:m+1]); gm[m]=g[0]; q,_=solve(E0,eps,y); p[m]=q[0]
                prev=[i for i in I if i<m]
                if prev:
                    ga,_=green(E1,eps,x[m],x[prev]); am[m]=ga.sum()
                    g1,_=green(E1,eps,y,x[prev]); g0,_=green(E0,eps,y,x[prev]); up('s3',.5*p[m]*am[m],(g1-g0).sum())
                    for i,gi in zip(prev,ga):
                        qi,_=solve(E0,eps,x[i]); pp[i,m]=qi[0]; up('s5',qi[0],2/k1*gi)
                else: am[m]=0.
                up('s1',k1*p[m],gm[m]); up('s2',gm[m],4*k1*p[m])
            up('s4',sum(gm[m]*am[m] for m in I),32*k1*(T+1))
            for k in range(0,int(np.ceil(np.log2(n)))):
                Mk=[m for m in I if 2.**(-k-1)<p[m]<=2.**-k]
                if not Mk: continue
                big=max(big,len(Mk)); h=max(am[m] for m in Mk); EX=sum(p[m] for m in Mk); EX2=EX+2*sum(p[i]*pp[i,m] for m in Mk for i in Mk if i<m)
                up('s6 (one element)' if len(Mk)==1 else 's6 (two or more)',EX2,(1+8*h/k1)*EX); up('s7',EX,1+8*h/k1); assert EX**2<=EX2*(1+1e-9),(EX,EX2)
    print('%-24s kappa1 %.1f T %.1f largest class %d  '%(nm,k1,T,big)+'  '.join('%s %.6f (%d)'%(k,*v) for k,v in R.items()),flush=True)
