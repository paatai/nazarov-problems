# Curated by Paata Ivanisvili
# sheet, remark (c)
import numpy as np
from functions import gl
from scipy.integrate import quad
def delta(E,S,ne=30,ns=14):
    t,w=map(np.concatenate,zip(*[gl(a,b,ne) for a,b in E])); y,v=map(np.concatenate,zip(*[gl(a,b,ns) for a,b in S])); q=np.sqrt(w); D=t[:,None]-t[None,:]; K=np.zeros(D.shape,complex)
    for a,b in S: K+=(b-a)*np.sinc((b-a)*D)*np.exp(1j*np.pi*(a+b)*D)
    return 1-np.linalg.eigvalsh(q[:,None]*K*q[None,:])[-1]
s=.5
for ep in (.2,.05):
    for N in (20,60): 
        S=[(k,k+1-ep) for k in range(N)]; ne=int(20+np.pi*s*N)
        print('eps=%.2f N=%d: delta(E1)=%.6f (eps), delta(E1 u E2)=%.7f, limit %.7f'%(ep,N,delta([(0,s)],S,ne),delta([(0,s),(1,1+s)],S,ne),ep-np.sin(np.pi*ep)/np.pi))
for B in (7.,10.,30.):
    b=1.; a=B/(np.pi*b); I=2/b*(quad(lambda v:np.sin(v)**2/(v*np.sqrt(1+(v/B)**2)),0,200*B,limit=4000)[0]+.5*B/(200*B)); print('pi a b=%.0f: integral %.4f <= bound %.4f < pi a = %.4f: %s'%(B,I,(3+2*np.log(B))/b,np.pi*a,(3+2*np.log(B))/b<np.pi*a))
