# Curated by Paata Ivanisvili
# Lemmas 8.3, 8.4 and 4.1 on random configurations: measure of the exceptional set / bound
import numpy as np
rng=np.random.default_rng(2)
def meas(ok,L): return ok.mean()*L
x=(np.arange(200000)+.5)/200000
w83=w84=w41=0; w41b=0
for it in range(3000):
    d=rng.integers(1,9)
    # 4.1
    c=rng.choice([0,1,2])
    t=(rng.random(d) if c==0 else rng.beta(.2,.2,d) if c==1 else rng.normal(.5,1,d))+1j*rng.normal(size=d)*rng.choice([0,.1,1])
    b=rng.choice([0,1,rng.random()]); A=rng.choice([1.2,2,4,8,16])
    lg=np.zeros_like(x)
    for s in t: lg+=np.maximum(0,np.log(abs(b-s)+1e-300)-np.log(abs(x-s)+1e-300))
    m=(lg>d*np.log(A)).mean(); w41=max(w41,m*A/(4*2**(-1/d)))
    # 8.3
    h=rng.choice([.1,1,2.5,np.pi]); be=np.exp(1j*h*b)
    r=np.exp(rng.normal(size=d)*rng.choice([0,.1,1])); ta=r*np.exp(1j*h*(rng.random(d) if rng.random()<.6 else rng.normal(.5,2,d)))
    z=np.exp(1j*h*x); lg=np.zeros_like(x)
    for s in ta: lg+=np.maximum(0,np.log(abs(be-s)+1e-300)-np.log(abs(z-s)+1e-300))
    m=(lg>d*np.log(A)).mean(); w83=max(w83,m*A/(4*2**(-1/d)))
    # 8.4
    B=rng.choice([2.0,2.5,4,8]); u=2*np.pi*x; z=np.exp(1j*u); be=np.exp(1j*rng.random()*7)
    ta=np.exp(rng.normal(size=d)*rng.choice([0,.1]))*(-be)*np.exp(1j*rng.normal(size=d)*rng.choice([0,.3,2])); lg=np.zeros_like(x)
    for s in ta: lg+=np.maximum(0,np.log(abs(be-s)+1e-300)-np.log(abs(z-s)+1e-300))
    m=(lg>d*np.log(B)).mean()*2*np.pi; w84=max(w84,m/(4*np.arcsin(2/B)))
print('largest quotient measure/bound: Lemma 4.1(a) %.4f, Lemma 8.3 %.4f, Lemma 8.4 %.4f'%(w41,w83,w84))
