# Curated by Paata Ivanisvili
# Step E with real numbers: growth of N_j, defect, window; and Fourier factors for random huge n
import math, random
import numpy as np
from mpmath import mp, mpf, floor
def check(n0,J=60):
    ln=lambda j: math.log(n0)+j*math.log(100)
    logN=0.0; logs=[0.0]; ok=True; first=None
    for j in range(1,J+1):
        logN=math.log(1600)+j*math.log(4)+12*ln(j)+sum(ln(k) for k in range(1,j))+2*logN; logs.append(logN)
    for j in range(1,J):
        lhs=math.log(j+1)+logs[j+1]; rhs=math.sqrt(n0)*10.0**j
        d=math.log(6)-ln(j)/3 <= -j*math.log(2)
        if not(lhs<=rhs and d): ok=False; first=first or j
    return ok,first,[l/2**j for j,l in enumerate(logs)][1:8]
for n0 in (10**3,10**4,2*10**4,10**5,10**6): print('n0=%d'%n0,'window and defect ok for all j<60:',check(n0))
# Fourier coefficients of a product with random digits, n_1=300, n_2=3000, n_3=30000 (all scales in 300 digits)
mp.dps=300; rng=np.random.default_rng(11); random.seed(4)
def sample(n):
    out=np.empty(0)
    while out.size<n:
        c=np.tan(np.pi*(rng.random(2*n+10)-.5)); keep=rng.random(c.size)<c*c/(1+c*c); out=np.concatenate([out,c[keep]])
    return out[:n]
ns=[300,3000,30000]; D=[sample(n) for n in ns]; N=[1]
for j,n in enumerate(ns): N.append(1600*4**(j+1)*n**12*int(np.prod([1]+ns[:j]))*N[-1]**2)
print('log10 N_j',[round(float(mp.log10(x)),1) for x in N[1:]],'exp(sqrt n_j) log10',[round(math.sqrt(n)/math.log(10),1) for n in ns])
def factor(n,j):   # |int e^{i n l_j a} d nu_j|, exact reduction mod 2 pi (points are exact doubles)
    two=2*mp.pi; r=mpf(n)/N[j+1]; s=0j
    if abs(r)<1e8:
        x=float(r)*D[j]; return abs(np.mean(np.exp(1j*x)))
    ph=np.array([float((r*mpf(float(a)))%two) for a in D[j]]); return abs(np.mean(np.exp(1j*ph)))
worst={}
for trial in range(40):
    j=random.choice([0,1]); lo=mp.log(N[j+1]*(12)); hi=mp.log(N[j+2]*(j+2)); n=int(mp.exp(lo+(hi-lo)*random.random())); f=factor(n,j); worst[j]=max(worst.get(j,0),f)
print('max of |factor j| over random n between 12 N_j and (j+1)N_{j+1}:',{ns[k]:round(v,4) for k,v in worst.items()},' sqrt(log(40)/n):',[round(math.sqrt(math.log(40)/n),4) for n in ns[:2]])
