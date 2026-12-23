# Test of Lemma 1 (elementary bounds for the angular modes); evidence only, the lemma is proved in the report.
# u_k = normalised associated Legendre function, 2 pi int u_k^2 sin = 1; mu_k(R) = 2 pi int_0^R u_k^2 sin
import numpy as np
def modes(n,k,x):                       # stable recursion in the degree, order k fixed; normalisation 2 pi int_{-1}^1 p^2 = 1
    s=np.sqrt(1-x*x); logp=0.5*np.log(1/(4*np.pi))
    for j in range(1,k+1): logp=logp+0.5*np.log((2*j+1)/(2*j))
    with np.errstate(divide='ignore'): p0=np.exp(np.where(s>0,logp+k*np.log(s),-np.inf if k>0 else logp))
    if n==k: return p0
    p1=np.sqrt(2*k+3)*x*p0
    for l in range(k+2,n+1):
        a=np.sqrt((4*l*l-1)/(l*l-k*k)); b=np.sqrt(((l-1)**2-k*k)/(4*(l-1)**2-1)); p0,p1=p1,a*(x*p1-b*p0)
    return p1
worst_a=0; worst_b=9e9; worst_c=0; worst_v=0
for n in [1,2,3,5,10,25,60,120,240,400]:
    N=n+.5; th=np.linspace(0,np.pi,60001)[1:]-np.pi/120000; h=np.pi/60000
    for k in sorted(set([0,1,2,3,5,8,13,20,30,n//8,n//4,n//3,n//2,3*n//4,n-1,n])):
        if k<0 or k>n: continue
        u=modes(n,k,np.cos(th)); w=u*u*np.sin(th); mu=2*np.pi*np.cumsum(w)*h
        assert abs(mu[-1]-1)<2e-3,(n,k,mu[-1])
        worst_a=max(worst_a,(mu/th)[th>1e-3].max())
        sel=(th>=20*(k+1)/N)&(th<=1)
        if sel.any(): worst_b=min(worst_b,(mu/th)[sel].min())
        if k>=1:
            s2=th<=k/(150*N)
            if s2.any():
                with np.errstate(divide='ignore'): worst_c=max(worst_c,np.exp((np.log(u*u*k/N)+3*k)[s2].max()))
print('max mu_k(R)/R  =',round(worst_a,3),'(Lemma: <= 600)'); print('min mu_k(R)/R for 20(k+1)/N<=R<=1 :',round(worst_b,3),'(Lemma: >= 1/16)'); print('max (1/N) u_k^2 k e^{3k} for theta<=k/(150N):',worst_c,'(Lemma: <= 4)')
