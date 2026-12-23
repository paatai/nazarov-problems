# Curated by Paata Ivanisvili
# Paper audit 2: independent check of (2.2), (2.3), (4.3).  gamma_{k,j} from Rodrigues' formula (closed form with Gamma functions),
# compared with numerical integration; then nu_k mu_k^2 against the series sum_j b_j gamma_{k,j}.
from fractions import Fraction as Fr
from mpmath import mp,mpf,gamma,binomial,rf,nsum,inf
mp.dps=30
def nu(k,n): return k*(k+n-2)
def mu(k,n):
    r=Fr((-1)**(k//2))
    for i in range(k//2): r*=Fr(2*i+1,n-1+2*i)
    return r
# lambda_k(t^{2j}) = int t^{2j} p_k dpi by Rodrigues: (2j)!/( 2^{2j} ((2j-k)/2)! ) * Gamma(n/2)/Gamma(j+k/2+n/2)   (k even)
def gam(k,j,n):
    if k>2*j: return mpf(0)
    return gamma(2*j+1)/(mpf(2)**(2*j)*gamma(j-k//2+1))*gamma(mpf(n)/2)/gamma(j+k//2+mpf(n)/2)
def direct(k,j,n): # numerical integral with the Gegenbauer polynomial
    from mpmath import quad,gegenbauer
    lam=mpf(n-2)/2; c=gamma(mpf(n)/2)/(mp.sqrt(mp.pi)*gamma(mpf(n-1)/2))
    return quad(lambda t:c*t**(2*j)*gegenbauer(k,lam,t)/gegenbauer(k,lam,1)*(1-t*t)**(mpf(n-3)/2),[-1,0,1])
print('gamma formula vs integral',[mp.nstr(gam(k,j,9)-direct(k,j,9),5) for k,j in ((2,1),(4,2),(4,5),(6,4),(8,6))])
for n in (8,11,30,100):
    lam=mpf(1)
    cn=1/(gamma(mpf(n)/2)*gamma(mpf(n-2)/2)/gamma(mpf(n-1)/2)**2)
    for k in (2,4,6,8,10):
        a=mpf(1); s=mpf(0); j=1
        J=40000 if n<12 else 6000
        aj_1=mpf(1)
        for j in range(1,J):
            aj=aj_1*(1+mpf(1)/(2*j)); b=cn*((n-3)*aj_1-aj)
            if j>=k//2: s+=b*gam(k,j,n)
            aj_1=aj
        ex=nu(k,n)*mu(k,n)**2
        print(n,k,mp.nstr(mpf(ex.numerator)/ex.denominator,12),mp.nstr(s,12))
# monotonicity (2.3)
ok=True
for n in range(7,200):
    for k in range(2,400,2):
        if nu(k+2,n)*abs(mu(k+2,n))>nu(k,n)*abs(mu(k,n)): ok=False
        if k>60: break
print('nu_k|mu_k| nonincreasing for n>=7:',ok)
