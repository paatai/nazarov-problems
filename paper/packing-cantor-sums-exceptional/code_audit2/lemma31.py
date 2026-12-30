# Curated by Paata Ivanisvili
# Brute force test of Lemma 3.1 of paper/packing-cantor-sums-exceptional: classification of the cylinders counted in M_n,
# and the bound int N_jk dmu <= 2^(n+k(n)-j-k-3) * sum over near-coincident configurations of P([c]).
import numpy as np, itertools, math
rng=np.random.default_rng(5)
def run(a,b,lam,n,trials):
    al=math.log(a)/math.log(b); kn=math.ceil(n*al-1e-12); D=40
    wm=(1-2*a)/2; wp=2/(1-2*b)
    c1=0
    while (2+2*lam)*a**c1>(1-2*a)/2: c1+=1
    x=(1-a)*a**np.arange(D); y=lam*(1-b)*b**np.arange(D)
    S1=np.array(list(itertools.product((0,1),repeat=n))); S2=np.array(list(itertools.product((0,1),repeat=kn)))
    lo1=S1 @ x[:n]; lo2=S2 @ y[:kn]; diam=a**n+lam*b**kn
    c2=math.ceil(1+math.log((3+lam)*a**(-c1)/(lam*(1-2*b)))/math.log(1/b)); mean={}; worst=0
    for _ in range(trials):
        w=rng.integers(0,2,D); v=rng.integers(0,2,D); p=w @ x+v @ y
        L=lo1[:,None]+lo2[None,:]                       # cylinder images: contained in [L, L+diam], end points attained
        cnt=np.argwhere((L-p<=a**n+1e-15)&(p-L-diam<=a**n+1e-15))   # superset of the counted cylinders (convex hulls)
        first=0
        for i,l in cnt:
            d1=np.nonzero(S1[i]!=w[:n])[0]; d2=np.nonzero(S2[l]!=v[:kn])[0]
            j=d1[0] if len(d1) else n; k=d2[0] if len(d2) else kn
            if j>=n-c1:
                first+=1; assert k>=kn-c2
            else:
                assert k<kn and w[j]!=v[k]
                ljk=lam*b**k/a**j; assert wm<=ljk<=wp
                mean[j,k]=mean.get((j,k),0)+1/trials
        assert first<=2**(c1+c2); worst=max(worst,len(cnt))
    rat=0
    for (j,k),v0 in mean.items():
        m=n-j; mp=math.ceil(m*al-1e-12); ljk=lam*b**k/a**j
        E1=np.array(list(itertools.product((-1,0,1),repeat=m))); E2=np.array(list(itertools.product((-1,0,1),repeat=mp)))
        U=(1-a)*(1+E1 @ (a**np.arange(1,m+1))); V=(1-b)*(1+E2 @ (b**np.arange(1,mp+1)))
        t=(E1!=0).sum(1)[:,None]+(E2!=0).sum(1)[None,:]
        near=np.abs(U[:,None]-ljk*V[None,:])<=(2+lam)*a**m+a**(m+1)+ljk*b**(mp+1)
        S=(2.0**-t*near).sum(); bound=2.0**(kn-k-mp-3)*S; rat=max(rat,v0/bound)
    print('a=%.3f b=%.3f lam=%.2f n=%d k(n)=%d c1=%d c2=%d max M_n=%d, max mean N_jk/bound = %.3f'%(a,b,lam,n,kn,c1,c2,worst,rat))
for a,b,lam in ((1/4,1/5,1),(1/5,1/4,1),(0.3,0.05,1),(0.05,0.3,0.6),(0.32,0.03,2.5),(1/8,0.31,1)):
    for n in (4,6):
        if n+math.ceil(n*math.log(a)/math.log(b))<=16: run(a,b,lam,n,1500)
