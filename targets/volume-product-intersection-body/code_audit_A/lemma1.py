# Lemma 1 on random even densities f with f^(1/2) concave on [-H,H] (piecewise linear, exact integration), including the extreme cases.
import numpy as np
rng=np.random.default_rng(2); lo1=lo2=9; hi1=hi2=0
def test(x,k):      # k piecewise linear on [0,H], nodes x; f=k^2 normalised
    h=np.diff(x); a,b=k[:-1],k[1:]; m0=np.sum(h*(a*a+a*b+b*b)/3); xa,xb=x[:-1],x[1:]
    g,w=np.polynomial.legendre.leggauss(4); g=(g+1)/2; w=w/2; m2=sum(wi*h*((xa+(xb-xa)*t)**2*(a+(b-a)*t)**2) for t,wi in zip(g,w)).sum()
    return m2/m0/x[-1]**2,(k[0]**2/(2*m0))**2*m2/m0          # q^2/H^2, f(0)^2 q^2
for i in range(200000):
    n=int(rng.integers(1,7)); x=np.concatenate([[0],np.sort(rng.uniform(0,1,n-1)),[1]]); s=-np.sort(rng.exponential(size=n)*rng.choice([.01,1,10])*(rng.uniform(size=n)<.8)); s=np.minimum(s,0); k=np.concatenate([[0],np.cumsum(s*np.diff(x))]); k-=k[-1]; k+=rng.choice([0,0,rng.exponential(),1e3]); 
    if k[0]<=0: k+=1
    a,b=test(x,k); lo1,hi1,lo2,hi2=min(lo1,a),max(hi1,a),min(lo2,b),max(hi2,b)
print(f'200000 densities: q^2/H^2 in [{lo1:.7f},{hi1:.7f}], allowed [0.1,0.3333333]; f(0)^2 q^2 in [{lo2:.7f},{hi2:.7f}], allowed [{1/12:.7f},{9/40:.7f}]')
print('double cone:',test(np.array([0,1.]),np.array([1.,0])),' cylinder:',test(np.array([0,1.]),np.array([1.,1])))
assert lo1>=.1-1e-12 and hi1<=1/3+1e-12 and lo2>=1/12-1e-12 and hi2<=9/40+1e-12
