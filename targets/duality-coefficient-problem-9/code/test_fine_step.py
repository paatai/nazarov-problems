# Curated by Paata Ivanisvili
# Random test of (2.1) and (2.2) in the proof of Lemma 2.2 (real and complex scalars). Evidence only.
import numpy as np
rng=np.random.default_rng(3)
def phi(t,eta):
    t=np.abs(t); r=1/(1+2*eta**2)
    return np.where(t<=r,r/2-t*t/2,np.where(t<=1,(1-t)**2/(4*eta**2),0.0))
w1=w2=-9.0
for trial in range(40000):
    eta=10**rng.uniform(-3,np.log10(1/8)); n=rng.integers(1,30); cpl=trial%2
    mu=rng.random(n)**rng.integers(1,6); mu/=mu.sum()
    a=rng.choice([1.05,1+3*eta**2,2.0])*rng.random(n)**rng.choice([.05,.3,1.])
    xi=a*(np.exp(2j*np.pi*rng.random(n)) if cpl else rng.choice([-1,1],n))
    r=1/(1+2*eta**2); B=np.abs(xi)<(1-eta**2)*r
    beta=np.where(B,r-np.abs(xi),0.0); nb=np.sqrt((mu*beta**2).sum())
    if nb==0: continue
    z=rng.normal(size=n)*rng.random(n)**rng.integers(0,8)
    if rng.random()<.5: z=-np.abs(z)
    z=z*eta*nb/np.sqrt((mu*z**2).sum())*rng.choice([1,rng.random()])
    m=np.maximum(beta+z,0.0)                      # moduli of the answer
    u=m*(np.exp(2j*np.pi*rng.random(n)) if cpl else rng.choice([-1,1],n))
    assert np.sqrt((mu*(np.abs(u)-beta)**2).sum())<=eta*nb*(1+1e-9)
    P=lambda v:(mu*phi(np.abs(v),eta)).sum()
    w1=max(w1,(.5*(P(xi+u)+P(xi-u))-P(xi)+nb**2/8)/nb**2)
    psi=.5*(phi(np.abs(xi)+m,eta)+phi(np.abs(xi)-m,eta))
    w2=max(w2,(.5*(phi(np.abs(xi+u),eta)+phi(np.abs(xi-u),eta))-psi).max())
print("max of (left-right)/|beta|^2 in (2.1):",w1,"  max of left-right in (2.2):",w2)
