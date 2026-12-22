# (2.4), (4.2): nu_k mu_k^2 = sum_{j>=k/2} b_j gamma_{k,j};  gamma>=0;  0<b_j<=C n sqrt(j).  High precision, own code.
from mpmath import mp, mpf, gamma, sqrt, binomial
mp.dps=40
def leg(n,kmax):            # coefficients of P_k in powers of t, P_k(1)=1
    P=[[mpf(1)],[mpf(0),mpf(1)]]
    for k in range(1,kmax):
        a=[mpf(0)]+[(2*k+n-2)*c for c in P[k]]; b=[k*c for c in P[k-1]]+[mpf(0)]*2
        P.append([(x-y)/(k+n-2) for x,y in zip(a,b)])
    return P
def mom(n,j):               # integral of t^{2j} dm
    return gamma(mpf(n)/2)*gamma(j+mpf(1)/2)/(gamma(mpf(1)/2)*gamma(mpf(n)/2+j))
def mu(n,k):
    r=mpf(-1)**(k//2)
    for i in range(k//2): r*=mpf(2*i+1)/(n-1+2*i)
    return r
for n in (14,25,60):
    P=leg(n,12); cn=1/(gamma(mpf(n)/2)*gamma(mpf(n-2)/2)/gamma(mpf(n-1)/2)**2)
    J=1500; M=[mom(n,j) for j in range(J+8)]
    a=[mpf(1)]
    for j in range(1,J+1): a.append(a[-1]*(1+mpf(1)/(2*j)))
    b=[None]+[cn*((n-3)*a[j-1]-a[j]) for j in range(1,J+1)]
    print('n',n,'c_n',mp.nstr(cn,8),'min b_j>0',min(b[1:])>0,'max b_j/(n sqrt j)',mp.nstr(max(b[j]/(n*sqrt(j)) for j in range(1,J+1)),6))
    for k in range(2,13,2):
        g=[sum(c*M[j+i//2] for i,c in enumerate(P[k]) if i%2==0) for j in range(J+1)]
        low=max(abs(x) for x in g[:k//2]); pos=min(g[k//2:])>0
        lhs=k*(k+n-2)*mu(n,k)**2; rhs=sum(b[j]*g[j] for j in range(max(1,k//2),J+1))
        print('  k',k,'nu mu^2',mp.nstr(lhs,10),'series',mp.nstr(rhs,10),'gamma=0 for 2j<k:',low<mpf(10)**-30,'gamma>0:',pos)
