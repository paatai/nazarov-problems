# Curated by Paata Ivanisvili
# Supplement S1(b): f = g_omega * nu_omega with the Riesz product nu_omega = prod P(N_j x - omega_j), P = 1 + (1/D) sum_(kappa<=D) cos; exact up to rounding.
import numpy as np, itertools
rng=np.random.default_rng(4)
for D,N in ((1,(1,4,17,70)),(2,(1,6,37)),(1,(3,12,49,200))):
    n=len(N); M=4096; x=np.arange(M)/M; w=rng.random(n)
    P=lambda t: 1+sum(np.cos(2*np.pi*k*t) for k in range(1,D+1))/D
    nu=np.prod([P(N[j]*x-w[j]) for j in range(n)],axis=0); assert nu.min()>-1e-12 and abs(nu.mean()-1)<1e-12
    K=[k for k in itertools.product(range(-D,D+1),repeat=n) if sum(c!=0 for c in k)<=2]; c=rng.normal(size=len(K))+1j*rng.normal(size=len(K))
    f=sum(a*np.exp(2j*np.pi*np.dot(k,N)*x) for a,k in zip(c,K)); g=sum(a*(2*D)**sum(t!=0 for t in k)*np.exp(2j*np.pi*(np.dot(k,w)+np.dot(k,N)*x)) for a,k in zip(c,K))
    h=np.fft.ifft(np.fft.fft(g)*np.fft.fft(nu))/M; print(f"D={D} N={N}: max|f-g*nu|/max|f| = {abs(f-h).max()/abs(f).max():.1e}; ||f||_4/||f||_2={np.mean(abs(f)**4)**.25/np.mean(abs(f)**2)**.5:.3f}")
