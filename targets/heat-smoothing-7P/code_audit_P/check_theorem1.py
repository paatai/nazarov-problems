# Curated by Paata Ivanisvili
"""Theorem 1, n=1: random R = sum c_k h_k (Hermite functions). e^{i tau Delta} acts by dilation and c_k -> c_k e^{-ik phi}, phi = arctan(2 tau):
S_tau = (1/2) log(1+4 tau^2) + S[sum c_k e^{-ik phi} h_k].  Poisson average: tau = sigma tan(theta), theta uniform."""
import numpy as np
rng=np.random.default_rng(0)
K=9; y=np.linspace(-11,11,1101); dy=y[1]-y[0]
h=np.zeros((K+1,len(y))); h[0]=np.pi**-0.25*np.exp(-y**2/2); h[1]=np.sqrt(2)*y*h[0]
for k in range(1,K): h[k+1]=np.sqrt(2/(k+1))*y*h[k]-np.sqrt(k/(k+1))*h[k-1]
def S(c):
    d=abs(c @ h)**2; return -np.sum(d*np.log(np.maximum(d,1e-300)))*dy
def grad2(c):  # ||R'||^2 = <R,(N+1/2)R> - Re<a^2> part
    k=np.arange(K+1); a=np.sum(abs(c)**2*(k+0.5)); b=np.sum(np.conj(c[:-2])*c[2:]*np.sqrt((k[:-2]+1)*(k[:-2]+2)))
    return a-np.real(b)
def lhs(c,s,m=200):
    th=(np.arange(m)+0.5)/m*np.pi-np.pi/2; t=s*np.tan(th); ph=np.arctan(2*t); k=np.arange(K+1)
    return np.log(1+2*s)+np.mean([S(c*np.exp(-1j*k*p)) for p in ph])
worst=1e9
for it in range(40):
    L=rng.integers(1,K+1); c=np.zeros(K+1,complex); c[:L+1]=rng.normal(size=L+1)+(1j*rng.normal(size=L+1) if it%2 else 0)
    if it%5==0: c[rng.integers(0,L+1)]+=5
    c/=np.linalg.norm(c); g=grad2(c); g2=np.sum(abs(np.gradient(c @ h,dy))**2)*dy
    assert abs(g-g2)<2e-3*max(1,g)
    for s in (0.01,0.05,0.2,1.0,5.0):
        d=S(c)+np.log(1+4*s*g)-lhs(c,s); worst=min(worst,d)
print("minimum of RHS-LHS over 40 random R and 5 values of sigma: %.4e (must be >= 0)"%worst)
c=np.zeros(K+1,complex);c[0]=1
print("Gaussian: RHS-LHS =",[round(float(S(c)+np.log(1+4*s*0.5)-lhs(c,s)),12) for s in (0.05,1.0,5.0)])
