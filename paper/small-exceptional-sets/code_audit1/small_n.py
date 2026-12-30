# Curated by Paata Ivanisvili
# Proposition 8.2: c1=(8C_*^2)^(-2/3); n <= c1 x^{-1/3}, |E|<=x  =>  sup_I|P| <= exp(144 n/log(1/x)) sup_{I\E}|P|.
# Proof steps tested: (i) log binom(n+K-1,K) <= 2 sqrt(nK); (ii) k = max{k: C'N_k^3 <= 1/x} >= 1; (iii) bound l/(2k) < 144 n/l;
# (iv) the bound that the power trick really gives, log(C'N_k^3)/(2k), against n/l.
from mpmath import mp, mpf, log, loggamma, sqrt
import math
mp.dps=40
def lN(n,k):
    m=min(k,n-1); M=n+k-1
    if m<=3000: return sum(math.log((M-m+i)/i) for i in range(1,m+1))
    return float(loggamma(mpf(n+k))-loggamma(mpf(k+1))-loggamma(mpf(n)))
w=max((lN(n,K)/(2*math.sqrt(n*K)),n,K) for n in list(range(2,60))+[100,1000,10**5,10**9] for K in list(range(1,200))+[10**3,10**5,10**9])
print('(i) max log N_K / (2 sqrt(nK)) =',w)
bad=0; worst=0; cnt=0; sharp=0
for A in [2,316]:
    Cs=2*math.sqrt(2*math.log(2*A)+4); Cp=8*Cs**2; c1=Cp**(-2/3)
    for l in [2*math.log(Cp)+.001,20,30,50,100,300,600,1500]:
        nmax=math.log(c1)+l/3                       # log of c1 x^{-1/3}
        ns=set([1,2,3,5,10])|{int(math.exp(t*nmax)) for t in [.05*i for i in range(21)]}|{int(l*f) for f in [.05,.2,1,3,10]}
        for n in ns:
            if n<2 or math.log(n)>nmax or l/n>600: continue
            f=lambda k: math.log(Cp)+3*lN(n,k)-l
            if f(1)>1e-9: bad+=1; print('k=1 not admissible',A,l,n); continue
            lo,hi=1,2
            while f(hi)<=0: hi*=2
            while hi-lo>1:
                m=(lo+hi)//2
                if f(m)<=0: lo=m
                else: hi=m
            k=lo; cnt+=1
            b=l/(2*k)
            if not b<144*n/l: bad+=1; print('FAIL',A,l,n,k)
            worst=max(worst,b/(n/l)); sharp=max(sharp,(math.log(Cp)+3*lN(n,k))/(2*k)/(n/l))
print('tests',cnt,'failures',bad,' max (l/(2k))/(n/l) =',round(worst,2),' (claimed <144)')
