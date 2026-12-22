# Numerical checks of the single steps in Lemma 1 and Section 4 (evidence only; the proof does not use them).
import numpy as np, math
rng=np.random.default_rng(5)
# (1) Taylor step of Lemma 1: rho^2 <= q ((2 pi b l)^M/M!)^2 for f = sum_j e^{2 pi i c_j t} g_j, spectrum of g_j in [0,b], ||f||=1
def taylor(q,b,l,M,L=64.0,h=1/512):
    t=np.arange(0,L,h); k=np.arange(0,int(b*L))/L; cs=np.concatenate([[0],np.cumsum(b*(1+3*rng.random(q-1)))+b])[:q]
    cs=np.round(cs*L)/L
    a=rng.normal(size=(q,len(k)))+1j*rng.normal(size=(q,len(k))); a/=np.linalg.norm(a)            # ||f||^2 = sum |a|^2 (period L)
    n=int(round(l/h)); t=t[:(len(t)//n)*n]; f=np.zeros(len(t),complex); p=np.zeros(len(t),complex)
    start=np.arange(0,len(t),n); tI=t[start]; s=np.arange(n)*h
    for j in range(q):
        E=np.exp(2j*np.pi*np.outer(t,k))/math.sqrt(L); g=E@a[j]; f+=np.exp(2j*np.pi*cs[j]*t)*g
        P=np.zeros((len(start),n),complex)
        for m in range(M):
            gm=(np.exp(2j*np.pi*np.outer(tI,k))/math.sqrt(L))@(a[j]*(2j*np.pi*k)**m); P+=np.outer(gm,s**m)/math.factorial(m)
        p+=np.exp(2j*np.pi*cs[j]*t)*P.reshape(-1)
    return (np.abs(f-p)**2).sum()*h, q*((2*np.pi*b*l)**M/math.factorial(M))**2
r=0
for q in (1,2,3):
    for b in (1.0,2.0):
        for l in (1/16,1/8,1/4):
            for M in (1,2,3,5):
                x,y=taylor(q,b,l,M); r=max(r,x/y)
print("(1) max of (Taylor error)/(bound) =",round(r,4),"(must be <= 1)")
# (2) cut-offs of Section 4: ||k_j||_1 <= 6 sqrt(T), tail <= 6 sqrt(T) e^{-(pi+3)T}, phi errors <= 2 e^{-(pi+3)T}
from math import erfc,pi,sqrt,exp
w=[0,0,0]
for T in (0.2,1,2,4):
    for K in (1,3,10):
        b=1.0;d=K*b;s=d/sqrt(8*(pi+3)*T);al=2*pi**2*s**2;r_=2*(pi+3)/pi*T/d
        t=np.linspace(-12*max(1/s,r_),12*max(1/s,r_),4000001); hh=t[1]-t[0]; len_=b+d
        k=np.abs(len_*np.sinc(len_*t))*np.exp(-al*t*t)
        w[0]=max(w[0],k.sum()*hh/(6*sqrt(T))); w[1]=max(w[1],k[np.abs(t)>=r_].sum()*hh/(6*sqrt(T)*exp(-(pi+3)*T)))
        w[2]=max(w[2],erfc(d/2/s/sqrt(2))/(2*exp(-(pi+3)*T)))
        assert abs(al*r_**2-(pi+3)*T)<1e-9 and r_<=4*T/(K*b)
print("(2) ratios (kernel norm, tail, symbol error) to the bounds:",[round(x,4) for x in w],"(must be <= 1)")
# (3) exponents of Section 4
m=max((((pi+e/8)*(1+3*e/128))-pi)/e for e in np.linspace(1e-6,1,2001)); print("(3) max ((pi+eta/8)(1+3 eta/128)-pi)/eta =",round(m,4),"<= 0.23; total with eta/4:",round(m+.25,4),"< 1")
# (4) size of K
for q,e in ((2,1.0),(2,.1),(5,1.0)):
    kap=e/128;e2=e/4;R=pi+2;Lam=math.log(632/kap);y=e2/(q*Lam);lgL=math.log10(2*pi*math.e)+q*Lam*(R+e2)/e2/math.log(10)
    print("(4) q=%d eta=%.1f: log10 Q_0 = %.1f, log10 K = %.1f"%(q,e,math.log10(4/y)+lgL,math.log10(4/y)+lgL+math.log10(8/kap)))
