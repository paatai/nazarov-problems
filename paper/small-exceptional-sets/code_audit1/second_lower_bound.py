# Curated by Paata Ivanisvili
# Every step of the proof of (1.6), B(x) >= c/log(1/x) for 0<x<=1/2, and of the text after Proposition 8.2 on the sharpness of (8.1).
import math, numpy as np
from scipy.special import i0e
# mean of e^{s cos}: I_0(s) <= e^{s^2/4}
s=np.linspace(0,60,60001); print('I_0(s)<=e^{s^2/4}:',bool(np.all(np.log(i0e(s))+s<=s*s/4+1e-12)))
# exponent at s=1/sqrt2: -s/(2 sqrt2)+s^2/4 = -1/8
s0=1/math.sqrt(2); print('exponent per term:',-s0/(2*math.sqrt(2))+s0**2/4)
# exact large deviation probabilities against 4e^{-n/8} (importance: n where the bound is <1)
rng=np.random.default_rng(4)
for n in [12,16,20,24]:
    N=1_500_000; S=np.zeros(N,complex)
    for _ in range(n): S+=np.exp(2j*np.pi*rng.random(N))
    print('n=%d Prob(|S|>=n/2)=%.2e <= 4e^{-n/8}=%.2e'%(n,(abs(S)>=n/2).mean(),4*math.exp(-n/8)))
# smallest n with 5e^{-n/8}<=x: B(x)>=log2/n >= c/log(1/x)
xs=[.5*10**(-k/40) for k in range(0,12000)]
print('c = min log2*log(1/x)/n =',min(math.log(2)*math.log(1/x)/math.ceil(8*math.log(5/x)-1e-12) for x in xs))
# integer part of 1/(6 beta): e^{4 beta n}<2, n>=1/(12 beta), 5e^{-n/8}<=5e^{-1/(96 beta)}
ok=True
for b in np.exp(-np.linspace(math.log(6),40,20000)):
    n=math.floor(1/(6*b)); ok&= n>=1/(12*b)-1e-9 and 4*b*n<math.log(2) and n>=1
print('O4: n=[1/(6 beta)] ok:',ok,' condition is below 1 for beta <',1/(96*math.log(5)))
# (8.2) => for n<=c1 x^{-1/3}: |E|<=e^{-36/beta} is enough for e^{4 beta n}
print('144/36 =',144/36)
# independence: sum a_k N^k != 0 for N>2max|a_k|
import itertools
bad=0
for a in itertools.product(range(-3,4),repeat=4):
    if any(a) and sum(v*7**(k+1) for k,v in enumerate(a))==0: bad+=1
print('vanishing integer combinations for N=7, |a_k|<=3:',bad)
