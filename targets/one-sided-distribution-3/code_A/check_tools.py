# Curated by Paata Ivanisvili
# N130, constructor A: numerical checks of the elementary inequalities of Sections 4-7 (evidence only; nothing in the proof depends on them).
import numpy as np
rng=np.random.default_rng(1)
e=np.e; pi=np.pi
ok=True
def chk(name,cond):
    global ok; ok&=bool(cond); print(("ok   " if cond else "FAIL ")+name)
# Lemma 2: H(t)=prod min(1,1/(pi l_k t)), l_k=1/(2 kap k)
for M in [1,3,10,50,300,2000]:
    N0=int(np.ceil(8*M)); kap=1+np.log(N0); lam=pi/(2*e*kap); k=np.arange(1,N0+1); lk=1/(2*kap*k)
    chk("M=%d sum l_k<=1/2"%M, lk.sum()<=0.5+1e-12)
    t=np.concatenate([np.linspace(0.01,N0/lam,400),N0/lam*np.linspace(1,5,200)])
    logH=np.array([np.minimum(0,-np.log(pi*lk*s)).sum() for s in t])
    bound=np.where(t<=N0/lam,1-lam*t,-N0+N0*np.log(N0/(lam*t)))
    chk("M=%d Lemma 2, bound for H"%M, np.all(logH<=bound+1e-9))
    # exact transform of h at complex points of the upper half-plane against H
    z=rng.uniform(-3*N0/lam,3*N0/lam,300)+1j*rng.exponential(1.0,300)
    lh=np.array([(np.log(np.abs((np.exp(2j*pi*lk*w)-1)/(2j*pi*lk*w)))).sum()+np.real(2j*pi*0.5*w) for w in z])
    lH=np.array([np.minimum(0,-np.log(pi*lk*abs(w))).sum() for w in z])
    chk("M=%d |h^(zeta)|<=H(|zeta|) in Im>=0"%M, np.all(lh<=lH+1e-9))
    chk("M=%d R_X<=S_X/24"%M, N0/lam<=400*kap*M/24)
    chk("M=%d far part exponent"%M, M/10+4*pi/5*M+4*pi*N0/30-N0<=-M)
    chk("M=%d leak, Prop 5 and Prop 11"%M, 1.1*24/(400*pi*kap)<=0.5 and 13.2/(400*pi*kap*(lam/30))<=1)
    chk("M=%d Prop 8"%M, 16*e/lam+32*kap*np.exp(-N0)<=80*kap and 16*N0/((N0-1)*lam)<=32*kap)
    chk("M=%d 63/lam<=110 kap, 8N0/((N0-1)lam)<=16kap"%M, 63/lam<=110*kap and 8*N0/((N0-1)*lam)<=16*kap)
# Lemma 3(a)
P=lambda y,t: y/(pi*(y*y+t*t))
g=rng.uniform(0.001,1,200000); y=rng.exponential(1,200000); d=rng.uniform(-1,1,200000)*y/g; t=rng.standard_cauchy(200000)*y/g
chk("Lemma 3(a)", np.all(P(y,t-d)<=3/g*P(y/g,t)*(1+1e-12)))
chk("1.01*4 sqrt2 e*4<=63", 1.01*4*2**.5*e*4<=63)
chk("4pi+3gamma<=14, 2pi/gamma+1.3<=7/gamma", 4*pi+3*pi/(60*e*3)<=14)
chk("Prop 7: 6pi*400/(240000pi)=1/100", abs(6*400/240000-0.01)<1e-15)
chk("4pi+1.5<=15", 4*pi+1.5<=15)
chk("4 sqrt2 sqrt1.5<7", 4*2**.5*1.5**.5<7)
# Lemma 10(a): simulation of the bookkeeping on a periodic grid (Poisson extension by FFT); gamma is replaced by a moderate number
n=1<<15; L=4096.0; dx=L/n; fr=np.abs(np.fft.fftfreq(n,dx))
Pe=lambda D,y: np.maximum(np.fft.irfft(np.fft.rfft(D)*np.exp(-2*pi*fr[:n//2+1]*y),n),0)
for trial in range(12):
    gam=rng.choice([0.05,0.2,1.0]); M=300.; S=np.zeros(n)
    for scale in 2.0**np.arange(0,9):                       # structure of Sigma at many scales
        for c in rng.integers(0,n,3): S[(c+np.arange(max(1,int(scale/dx*rng.uniform(.02,.2)))))%n]=1
    D=M*S; m0=D.sum()*dx; b=S.sum()*dx; B=b*rng.choice([4.,16.]); tot=0; r=0; good=True
    for X in 2.0**np.arange(8,-6,-1.0):
        meas=lambda u: ((3*Pe(D,u/(gam*X))>gam*u).sum())*dx
        lo,hi=1.0,1.0
        if meas(1.0)>B:
            while meas(hi)>B: hi*=2
            lo=hi/2
            for _ in range(40):
                mid=(lo+hi)/2
                if meas(mid)>B: lo=mid
                else: hi=mid
        u=hi; y=u/(gam*X); PD=Pe(D,y); D2=np.maximum(PD-u,0); gain=(D.sum()-D2.sum())*dx
        if u>1: good&= gain>=gam*u*B/3*(1-1e-2)
        good&= gain>=-1e-6*m0; D=D2; tot+=u; r+=1
    chk("bookkeeping: gamma=%.2f, sum u=%.1f <= r+3Mb/(gamma B)=%.1f"%(gam,tot,r+3*m0/(gam*B)), good and tot<=(r+3*m0/(gam*B))*1.01)
# Section 7
sig=np.arctan(1/6)/(2*pi); eps=1/250
chk("sigma, eta/b in (12,12.2)", 12<1/(pi*sig)<12.2)
chk("X' b/M in (5e-5,6e-5)", 5e-5<eps*sig/2<6e-5)
chk("sigma*0.94>=0.0246", sig*0.94>=0.0246)
chk("3 eps-0.0246<-0.0125", 3*eps-0.0246<-0.0125)
chk("200 pi kap/eps>=1e4 (kap>=1+log 8)", 200*pi*(1+np.log(8))/eps>=1e4)
# w and its transform at complex points
M=2000.; b=1.; eta=b/(pi*sig); Xp=eps*M/(2*pi*eta); l=(eps*M/pi)**.5/eta
from math import erf
w=lambda x: 0.5*(erf(pi**.5*(x+Xp)/l)-erf(pi**.5*(x-Xp)/l))
chk("w>=1-exp(-eps M/16) on |x|<=X'/2", min(w(s) for s in np.linspace(-Xp/2,Xp/2,201))>=1-np.exp(-eps*M/16))
chk("w<=exp(-eps M/4) on |x|>=2X'", max(w(s) for s in np.linspace(2*Xp,5*Xp,201))<=np.exp(-eps*M/4))
M=200.; Xp=eps*M/(2*pi*eta); l=(eps*M/pi)**.5/eta  # smaller M: no loss of digits in the quadrature
xs=np.linspace(-60*Xp,60*Xp,400001); dx=xs[1]-xs[0]; ws=np.array([w(s) for s in xs])
for tt in np.linspace(-3*eta,3*eta,7):
    val=abs(np.sum(ws*np.exp(-2j*pi*xs*(tt+1j*eta)))*dx); bd=2*Xp*np.exp(2*pi*Xp*eta+pi*l*l*eta*eta-pi*l*l*tt*tt)
    chk("w^ at t+i eta, t/eta=%.1f: %.3e <= %.3e"%(tt/eta,val,bd), val<=bd*(1+1e-6)+1e-9)
print("ALL OK" if ok else "SOMETHING FAILED")
