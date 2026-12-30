# Curated by Paata Ivanisvili
# Lemma R: min over |z|=1+1/s of |P_m(z)| s / 2^{bits(m-1)} for van der Corput points; and the exact value of min_y T_s.
import numpy as np
def rev(q,p): 
    r=0
    for i in range(p): r=2*r+((q>>i)&1)
    return r/2**p
best=9
for s in (1,2,3,5,8,13,30,60):
    p=9; n=2**p; z=(1+1/s)*np.exp(2j*np.pi*(np.arange(8*n)+.5)/(8*n)); z=np.concatenate([z,(1+1/s)*np.exp(2j*np.pi*np.arange(8*n)/(8*n))])
    L=np.zeros(len(z)); mn=9; arg=None
    for m in range(1,n+1):
        L+=np.log(np.abs(z-np.exp(2j*np.pi*rev(m-1,p)))); v=L.min()+np.log(s)-bin(m-1).count('1')*np.log(2)
        if v<mn: mn=v; arg=m
    print(s,'min |P_m| s/2^bits(m-1) = %.4f at m=%d'%(np.exp(mn),arg))
print('proved lower bound: %.4f'%(np.exp(-2)/2))
