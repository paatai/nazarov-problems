# Curated by Paata Ivanisvili
# n = 2: mode l, power N: kappa_{lN} = sum_{j<=N} q_{l+2j,N-j} 2^{-l-2j} C(l+2j,j)  (coefficient of (AB)^{l/2+N} cos(l th)); also the same for h itself
from mpmath import mp,mpf,rf,binomial,factorial
mp.dps=60
def Fi_coef(i,K,L=260):
    c=mpf(1)/2+i; pre=mpf(2)**i*rf(mpf(1)/2,i)/factorial(i); out=[mpf(0)]*(K+1); b=mpf(1)  # binomial(-c,j)
    x=mpf(2)/3; t=x**c   # (3/2)^{-c}
    for l in range(L):
        a=b*t
        for k in range(min(l,K)+1): out[k]+=a*binomial(l,k)*(mpf(1)/4)**(l-k)*(-1)**k
        b*=(-c-2*l)*(-c-2*l-1)/((2*l+1)*(2*l+2)); t*=x*x
    return [pre*o for o in out]
def tables(I,K):
    m=[]
    for i in range(I+1): p=Fi_coef(i,K); m.append([p[k]/rf(mpf(1)/2,i+2*k) for k in range(K+1)])
    q=[[2*(m[i-1][k] if i else 0)-(i+2*k)*m[i][k] for k in range(K+1)] for i in range(I+1)]; return m,q
if __name__=='__main__':
    LL=12; NN=12; m,q=tables(LL+2*NN,NN)
    for nm,t in (('q',q),('h',m)):
        print(nm,'kappa_{lN}, normalized by the value of the M-type size 1/((N)!(N+l)!):')
        for l in range(LL+1): print(l,' '.join('%10.3e'%float(sum(t[l+2*j][N-j]*mpf(2)**(-l-2*j)*binomial(l+2*j,j) for j in range(N+1))*factorial(N)*factorial(N+l)) for N in range(NN+1)))
