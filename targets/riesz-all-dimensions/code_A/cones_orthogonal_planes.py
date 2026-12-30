# Curated by Paata Ivanisvili
# check of the non-flat reflectionless cones: N orthogonal k-planes with density |x|^{s-k}, k<s<k+1
from mpmath import mp, mpf, gamma, quad, findroot, pi, sqrt, inf, beta, binomial
mp.dps=15
def ratio(k,eta): return eta*gamma(mpf(1)/2-eta)*gamma(mpf(k)/2)/(gamma(1-eta)*gamma(mpf(k+1)/2))
def solve(k,N):
    lo,hi=mpf('1e-9'),mpf('0.5')-mpf('1e-9')
    for _ in range(45):
        m=(lo+hi)/2
        if ratio(k,m)<N-1: lo=m
        else: hi=m
    return k+2*lo
def own_k1(s):
    # p.v. int (1-y)|1-y|^{-s-1}|y|^{s-1} dy over R, k=1; y=1+h and y=1-h combined, tail h>1 separately
    f=lambda h: h**(-s)*((abs(1-h))**(s-1)-(1+h)**(s-1))
    return quad(f,[0,mpf('0.01'),0.5,1])+quad(f,[1,2,10,100,10**4,10**6])+0
def own_k(k,s):
    # radial force on a k-plane at |x|=1: use polar angle around x: y=x+h w ; average over w in S^{k-1}
    # int_0^inf h^{k-1-s} int -w1 |x+h w|^{s-k} dw dh, w1=cos a, weight sin^{k-2}a
    A=2*pi**(mpf(k-1)/2)/gamma(mpf(k-1)/2)
    from mpmath import cos,sin
    def g(h): return quad(lambda a: -cos(a)*(1+h*h+2*h*cos(a))**((s-k)/2)*sin(a)**(k-2),[0,pi/2,pi])*A
    return quad(lambda h: h**(k-1-s)*g(h),[0,0.1,0.5,1,2,10,100,2000])
def cross(k,s):
    S=2*pi**(mpf(k)/2)/gamma(mpf(k)/2)
    return S*beta(s/2,mpf(1)/2)/2
if __name__=="__main__":
    for k in (1,2,3,5,10,20,40):
        print('k=%d'%k,'  '.join('N=%d: s=%.6f'%(N,solve(k,N)) for N in (2,3,5,10)))
    mp.dps=10
    s=solve(1,2); print('k=1,N=2: own',own_k1(s),'cross',cross(1,s))
    s=solve(3,2); print('k=3,N=2: own',own_k(3,s),'cross',cross(3,s))
    s=solve(3,4); print('k=3,N=4: own',own_k(3,s),'3*cross',3*cross(3,s))
