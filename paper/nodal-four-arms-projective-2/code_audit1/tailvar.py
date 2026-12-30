# Curated by Paata Ivanisvili
# Section 3.3: variance of f - Pi_{y,k} f at distance r<=4, k>=60, i.e. 2*sum_{j>k} Q_j(r)^2 <= exp(-2k)?
# |Q_j(r)| <= (r/2)^j/j! (Gegenbauer polynomials are maximal at 1; prod (N^2-(i-1/2)^2) <= N^(2j)).
from mpmath import mp, mpf, factorial, exp, legenp, cos, sqrt, log
mp.dps=60
worst=0
for k in (60,61,80,120):
    s=2*sum((mpf(2)**j/factorial(j))**2 for j in range(k+1,k+60))
    print('k',k,'log of bound',mp.nstr(log(s),6),'needed',-2*k)
# check of the pointwise bound for some n,j,r
bad=0
for n in (10,40,150):
    N=n+mpf(1)/2
    for j in (1,2,5,9):
        for r in (mpf(1)/2,2,4):
            th=r/N; x=cos(th)
            # P_n^j via explicit Gegenbauer sum
            v=abs(legenp(n,j,x,type=2))*sqrt(factorial(n-j)/factorial(n+j))
            if v>(mpf(r)/2)**j/factorial(j)*(1+mpf(10)**-20): bad+=1
print('violations of |Q_j(r)|<=(r/2)^j/j!:',bad)
