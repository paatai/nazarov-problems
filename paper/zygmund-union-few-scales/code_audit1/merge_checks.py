# Curated by Paata Ivanisvili
# merge check of the new texts of audit 2: (a) the last sentence of Remark 8.2 fails for g=-1/2 and holds with mean 0 (Jensen, explicit); (b) N=2 occurs for every K
import math, random
import numpy as np
random.seed(2); rng=np.random.default_rng(2)
# (a) H=1/2+g, g=sum_{k=1}^n c_k e_k (mean 0, no negative frequencies), ||g||<=1. Jensen: log(1/2) <= int log|H|.
n=1<<14; worst=9
for _ in range(400):
    d=random.choice([1,2,5,30,200]); c=(rng.normal(size=d)+1j*rng.normal(size=d)); c*=random.choice([.3,.5,.8,1.])/np.linalg.norm(c)
    F=np.zeros(n,complex); F[1:d+1]=c; H=.5+np.fft.ifft(F)*n
    worst=min(worst,np.log(np.maximum(np.abs(H),1e-300)).mean()-math.log(.5))
print("min of int log|1/2+g| - log(1/2) over 400 random g with mean 0:",round(float(worst),6),"(>=0 up to discretisation); for g=-1/2: 1/2+g=0 on the whole circle")
# (b)
bad=0
def once(A,B): 
    s=[a-b for a in A for b in B]; return len(s)==len(set(s))
for _ in range(5000):
    K=set(random.sample(range(-50,51),random.randint(2,9))); V1,U1,V2,U2=K,{0},{0},{-k for k in K}
    for V,U in ((V1,U1),(V2,U2)):
        bad+= sorted(v-u for v in V for u in U)!=sorted(K)
    bad+= not(once(V1,V2) and once(V2,V1) and once(U1,U2) and once(U2,U1))
print("V1=K,U1={0},V2={0},U2=-K: violations of (1),(2) in 5000 random K:",bad)
