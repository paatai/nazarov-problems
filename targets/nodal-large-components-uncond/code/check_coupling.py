# Curated by Paata Ivanisvili
# Lemma 3.1: n^2 max|P~^k-J_k| stays bounded for the radius N=n+1/2 (with the radius n only n max|...| does). Illustration, no proof uses it.
# Step 2: n^2 max |P~^k - J_k| (radius N=n+1/2) stays bounded; with radius n the difference is only O(1/n). Derivatives up to order 4 by differences of the analytic functions; k = 2 also relative to r^2.
from mpmath import mp, mpf, hyp2f1, besselj, gamma, sin, cos, sqrt, diff, pi
mp.dps=30
def Pt(n,k,r,N): # ((n+k)!/(n-k)!)^{1/2} /(2^k k!) sin^k(th) F(k-n,n+k+1;k+1;sin^2(th/2)), positive near 0
    th=mpf(r)/N; c=mpf(1)
    for j in range(1,k+1): c*=(n+j)*(n-j+1)
    return sqrt(c)/(2**k*gamma(k+1))*sin(th)**k*hyp2f1(k-n,n+k+1,k+1,sin(th/2)**2)
print('   n   k   n^2 max|diff|(N=n+1/2)   n max|diff|(N=n)    n^2 max |4th derivative of diff|   n^2 max |diff|/r^2 on (0,1]')
for k in (0,2,3,7,15):
    for n in (60,120,240,480):
        N=n+mpf(1)/2; rs=[mpf(j)/2 for j in range(1,21)]; a=max(abs(Pt(n,k,r,N)-besselj(k,r)) for r in rs); b=max(abs(Pt(n,k,r,mpf(n))-besselj(k,r)) for r in rs); h=mpf(1)/50
        g=lambda r:Pt(n,k,r,N)-besselj(k,r); d4=max(abs(g(r-2*h)-4*g(r-h)+6*g(r)-4*g(r+h)+g(r+2*h))/h**4 for r in rs[2::3]); near=max(abs(g(mpf(j)/20))/(mpf(j)/20)**2 for j in range(1,21)) if k>=2 else 0
        print('%4d %3d %16.5f %20.5f %24.5f %24.6f'%(n,k,a*n*n,b*n,d4*n*n,near*n*n))
