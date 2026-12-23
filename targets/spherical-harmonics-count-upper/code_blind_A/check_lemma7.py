# Lemma 7: (ii) u_k(s/n) -> J_k(s); (iv) u_k(t1)/u_k(t2) <= (t1/t2)^(k/2) for k >= 4 rho, t2 <= 2 rho/n (evidence only).
import numpy as np
from scipy.special import jv
def u(n,k,th,M=4000):
    psi=(np.arange(M)+.5)*np.pi/M
    v=np.exp(n*np.log(np.cos(th)+1j*np.sin(th)*np.cos(psi)))*np.cos(k*psi)
    return (v.mean()*(-1j)**k)
err=max(abs(u(n,k,s/n)-jv(k,s)) for n in (400,) for k in range(0,6) for s in np.linspace(0,8,17))
print('max |u_k(s/n)-J_k(s)|, n=400, k<=5, s<=8:',float(err))
from mpmath import mp, mpf, binomial, legenp, sin
mp.dps=40; worst=0
for n in (30,100,300):
    for rho in (1,2,4):
        for k in range(4*rho,min(n,60)+1,3):
            for a,b in ((.05,1),(.5,1),(1,1.5),(1,2),(.01,2)):
                t1,t2=mpf(a*rho)/n,mpf(b*rho)/n
                if t2>=mp.pi/2: continue
                f=lambda t: mp.hyp2f1(k-n,n+k+1,k+1,mp.sin(t/2)**2)*mp.sin(t)**k      # proportional to P_n^k(cos t)
                r=f(t1)/f(t2); bound=(t1/t2)**(mpf(k)/2); worst=max(worst,float(r/bound)); assert r>0
print('largest ratio / bound in (iv):',worst,'(must be <= 1)')
