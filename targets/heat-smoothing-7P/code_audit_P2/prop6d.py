# Curated by Paata Ivanisvili
# Proposition 6: explicit test functions f = tail (levels >= d) of cos(xi x), and combinations of a few of them; direct evaluation (60 digits)
from mpmath import mp, mpf, exp, cos, cosh, sqrt, log, pi, quad, matrix, factorial, linspace
import numpy as np
mp.dps=50
X=[mpf(i)/40 for i in range(0,40*26+1)]; dx=mpf(1)/40; gw=[exp(-x*x/2)/sqrt(2*pi)*dx*(1 if i==0 else 2) for i,x in enumerate(X)]
def tailcos(xi,d):
    # cos(xi x) - sum_{k<d, k even} (-1)^{k/2} xi^k/k! e^{-xi^2/2} He_k(x)
    out=[cos(xi*x) for x in X]; He0=[mpf(1)]*len(X); He1=X[:]; c=exp(-xi*xi/2); k=0; H=[He0,He1]
    for k in range(0,d,2):
        while len(H)<=k: j=len(H)-1; H.append([X[i]*H[j][i]-j*H[j-1][i] for i in range(len(X))])
        co=(-1)**(k//2)*xi**k/factorial(k)*c; out=[o-co*h for o,h in zip(out,H[k])]
    return out
def val(p,d,T,beta,xi,f=None):
    al=1-mpf(2)/p; b=exp(-mpf(T))*beta; f=f or tailcos(mpf(xi),d)
    g=[(cosh(b*x)*exp(beta**2*(1-exp(-2*mpf(T)))/2))**al for x in X]; nu=log((exp(2*mpf(beta)**2)+1)/2)/2
    n=sum(w*abs(t)**p for w,t in zip(gw,f))**(1/mpf(p)); e=sum(w*t*h for w,t,h in zip(gw,f,g)); return log(abs(e)/n)-al*nu
for p,d,T,au in ((4,16,.8,-11.88),(4,40,.8,-17.7),(3,40,.8,-14.3),(2.5,16,.8,-8.74)):
    best=(-99,)
    for xi in ([3,4,5,6,7] if d==16 else [6,7,8,9,10,11]):
        f=tailcos(mpf(xi),d)
        for beta in (2,3,4,5,6):
            v=float(val(p,d,T,mpf(beta),xi,f)); best=max(best,(v,xi,beta))
    print(p,d,T,"best explicit value",round(best[0],3),"xi, beta",best[1:],"author",au,"-dT",-d*T,flush=True)
