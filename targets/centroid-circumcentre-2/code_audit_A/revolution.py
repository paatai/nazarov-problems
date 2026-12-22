# Remark 9 (b) of audit_hostile_A.md: bodies of revolution {|x'| <= r(t)}, 0<=t<=1, r concave: b_1 >= T/2 (T = first maximum of r), n=d-1=1..6.
import numpy as np
rng=np.random.default_rng(2)
def b1(t,r,n):
    """piecewise linear profile (t_i,r_i); exact moments by Gauss quadrature on every piece"""
    x,w=np.polynomial.legendre.leggauss(12); x=(x+1)/2; w=w/2
    A=r[0]**n+r[-1]**n; M=r[-1]**n
    for a,b,p,q in zip(t[:-1],t[1:],r[:-1],r[1:]):
        h=b-a; R=p+(q-p)*x; f=n*R**(n-1)*np.sqrt(1+((q-p)/h)**2)*h*w; A+=f.sum(); M+=(f*(a+h*x)).sum()
    return M/A
lo=9
for it in range(200000):
    n=int(rng.integers(1,7)); k=int(rng.integers(2,7)); t=np.unique(np.concatenate([[0,1],rng.random(k-2)])); 
    c=rng.random((4,2))*10.0**rng.uniform(-3,3); 
    if rng.random()<.5: c=c+10.0**rng.uniform(-3,4)
    t=np.unique(np.concatenate([t,np.linspace(0,1,9)])); r=np.min(c[:,:1]*(1-t)+c[:,1:]*t,axis=0)
    T=t[np.argmax(r>=r.max()*(1-1e-13))]; lo=min(lo,b1(t,r,n)-T/2)
print('min of b_1 - T/2 over 200000 random profiles, n=1..6: %.3e'%lo)
for n in (2,3): print('truncated cones r=N^2+N t, n=%d, N=1e2,1e4: b_1 ='%n,[float(round(b1(np.array([0,1.]),np.array([N*N,N*N+N]),n),6)) for N in (1e2,1e4)])
