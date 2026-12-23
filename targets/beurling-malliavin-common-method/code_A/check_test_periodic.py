# Curated by Paata Ivanisvili
# Periodic model of the one-sided test with prescribed zeros (evidence only, not used in any proof).
# periodic model of the one-sided test (evidence only). Period T; H periodic; u = sum a_j U_j, U_j=-log|2 sin(pi(x-x_j)/T)|, |D|U_j = pi(delta - 1/T)
import numpy as np, math
rng=np.random.default_rng(2)
n=2**17; T=64.0; x=(np.arange(n)+0.5)*T/n; k=np.fft.fftfreq(n,d=1.0/n)
H=lambda g: np.real(np.fft.ifft(-1j*np.sign(k)*np.fft.fft(g)))
P=lambda g,e: np.real(np.fft.ifft(np.exp(-2*np.pi*np.abs(k)/T*e)*np.fft.fft(g)))
def run(sigma,masses,pos,lam=(),name=""):
    u=np.zeros(n); mu=[]     # smear every mass over a tiny interval of width w to have mu a.c. but very concentrated
    for a,p in list(zip(masses,pos))+[(1.0,l) for l in lam]:
        u+= -a*np.log(np.abs(2*np.sin(np.pi*(x-p)/T)))
    A=sum(masses)+len(lam)
    # exact phase phi = pi sigma x + Hu : Hu for -log|2 sin(pi(x-p)/T)| is pi*(frac((x-p)/T) ... ) : jump +pi at p, slope -pi/T
    saw=lambda y: np.pi*(np.floor(y/T)-y/T)+np.pi/2      # jumps by +pi at multiples of T, slope -pi/T
    phi=np.pi*sigma*x+sum(a*saw(x-p) for a,p in list(zip(masses,pos))+[(1.0,l) for l in lam])
    nl=sum(np.floor((x-l)/T)+1 for l in lam) if len(lam) else np.zeros(n)
    ph1=phi-np.pi*nl
    N=nl+np.floor(ph1/np.pi); s=phi-np.pi*N-np.pi/2
    F=-u-H(s)
    f=np.exp(F)*np.exp(1j*np.pi*sigma*x)*np.where(N%2==0,1,-1)
    c=np.fft.fft(f)/n; K=int(round(sigma*T)); en=np.abs(c)**2; idx=k.astype(int)
    out=en[(idx<0)|(idx>K)].sum()/en.sum()
    res=[ (F+P(u,e)).max() for e in (1.0,0.3,0.1,0.03)]
    print("%-28s sigma*T=%d total mass A=%.1f  min ds/dx ok=%s  energy outside [0,sigma]: %.1e  max(F+P_eps u), eps=1,.3,.1,.03: %s"%(name,K,A,A<sigma*T,out,np.round(res,2)))
    if len(lam):
        for l in lam: print("    |f| near prescribed zero %.2f: %.2e (typical %.2e)"%(l,np.abs(f[np.argmin(np.abs(x-l))]),np.median(np.abs(f))))
run(1.0,[],[],name="u=0")
run(1.0,[0.7]*20,rng.uniform(0,T,20),name="20 masses 0.7")
run(1.0,[0.7]*20,30+rng.uniform(0,0.5,20),name="20 masses 0.7 in [30,30.5]")
run(1.0,[5.3,8.6,3.9],[10.0,31.0,31.2],name="large masses")
run(1.0,[0.5]*30,30+rng.uniform(0,2,30),lam=[5.03,5.04,17.7,30.5],name="with prescribed zeros")
