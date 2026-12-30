# Curated by Paata Ivanisvili
import numpy as np, itertools, math
rng=np.random.default_rng(1)
def phi(x,t,a,c,m,n):
    d=m*n; s=0.0
    sq=((x[None,:]-a)**2).sum(1)
    for idx in itertools.product(range(len(c)),repeat=m):
        s+=np.prod(c[list(idx)])*(sq[list(idx)].sum()+t*t)**(-(d-1)/2)
    return -s/(d-1)
def lap_formula(x,t,a,c,m,n):
    d=m*n; s=0.0
    z=x[None,:]-a; sq=(z**2).sum(1)
    for idx in itertools.product(range(len(c)),repeat=m):
        idx=list(idx); r2=sq[idx].sum()+t*t
        S=z[idx].sum(0); off=(S @ S)-sq[idx].sum()
        s+=np.prod(c[idx])*r2**(-(d+3)/2)*off
    return -(d+1)*s
worst=-1e9; err=0
for m,n in [(2,1),(3,1),(2,2),(3,2),(4,1)]:
    for tr in range(40):
        K=4; a=rng.normal(size=(K,n)); c=rng.exponential(size=K)
        x=rng.normal(size=n); t=rng.uniform(.3,1.5)
        L=lap_formula(x,t,a,c,m,n); worst=max(worst,L)
        h=1e-3; num=0; p0=phi(x,t,a,c,m,n)
        for j in range(n):
            e=np.zeros(n); e[j]=h
            num+=(phi(x+e,t,a,c,m,n)+phi(x-e,t,a,c,m,n)-2*p0)/h**2
        num+=(phi(x,t+h,a,c,m,n)+phi(x,t-h,a,c,m,n)-2*p0)/h**2
        err=max(err,abs(num-L)/(1+abs(L)))
print("max Laplacian (should be <=0):",worst,"max rel. difference formula/finite differences:",err)
# exponent algebra of 5.8 and 6.8
for m in range(2,7):
    for p in np.linspace(1.02,1.98,25):
        r=m*p; q=p/(p-1); g1=1/(m*p+q); g2=1/(2*m*p+p-2); k=1/p-.5
        th=1-p*g2; assert 0<=th<=1 and abs(th*k+m*(1-th)-1/p)<1e-9 and abs(th/p-(1/p-g2))<1e-9
        th=r/(q*(r-m+1)); assert 0<=th<=1+1e-12
        assert abs(th*(r-m+1)/r-1/q)<1e-9 and abs((1-th)/p+th*(m-1)/(m*p)-(1/p-g1))<1e-9
        assert abs(1+p*g1-(1+1/(m-1+q)))<1e-9
        # example I: a=G^{r-m+1}, A-norm a^{1/p}G^{1/q}; example II: a=G^{r-1+p/2}, A-norm G^{m+1/2}, N=G^m
        assert abs((1/q)/(r-m+1)-g1)<1e-9 and abs(.5/(r-1+p/2)-g2)<1e-9
        aI=r-m+1; NI=aI/p; AI=aI/p+1/q
        # lower bounds L1-L4 for example I: K=1, level A=a, W-Carleson G
        assert NI>=max(aI/p, (aI*(m-1)+(r-m+1))/r)-1e-9
        aII=r-1+p/2; NII=m; 
        assert NII>=max(aII/p,1*m,aII/p+(1/p-.5),aII*(m-1)/r)-1e-9
        # beta/gamma maximum attained by the two examples
        assert abs(max((AI-NI)/aI,(m+.5-NII)/aII)-max(g1,g2))<1e-9
        assert abs(max(AI/NI,(m+.5)/NII)-(1+max(1/(m-1+q),1/(2*m))))<1e-9
print("exponent algebra ok")
