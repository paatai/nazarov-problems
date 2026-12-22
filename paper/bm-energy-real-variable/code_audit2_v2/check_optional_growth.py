# Curated by Paata Ivanisvili
"""Optional Theorem 1.7 (kappa>0).

Part 1: example for (b) with kappa=1, tau=pi(x+x|x|), sigma=1, u=sum a_i Phi_0((x-t_i)/r_i) (large positive jumps of hu).
  A=tau/2+hv, n=floor(A/pi), s=A-pi n-pi/2, w=v+hs, f=(-1)^n exp(-w) exp(i tau/2).
  hs is computed from the jumps of s (exact logarithms) and from A' (product integration of the logarithmic kernel).
  Test: f^ must vanish on (-infinity,0), f is bounded and small at infinity.
Part 2: the weighted sum over blocks in the lower bound (6.12) for kappa=0,1,2,3: max over x of
  sum_J |J|^kappa sum_c |c| r_c/(r_c^2+(x-x_c)^2) / (1+|x|)^kappa   for random families with sum_J |J|^kappa s_J<=2^-12.
"""
import numpy as np
from scipy.signal import fftconvolve
t0=np.array([-2.35,1.15]); a=np.array([2.6,1.4]); r=np.array([9.,8.]); KK=10.; R=11.0; T=40.
hN=2**16; h=2*T/hN; x=-T+(np.arange(hN)+.5)*h
def A(x): return .5*np.pi*(x+x*np.abs(x))+sum(ai*(np.pi*(x>=ti)-np.arctan((x-ti)/ri)) for ai,ti,ri in zip(a,t0,r))-KK*np.arctan(x/R)+.2
def dA(x): return .5*np.pi*(1+2*np.abs(x))-sum(ai*ri/(ri*ri+(x-ti)**2) for ai,ti,ri in zip(a,t0,r))-KK*R/(x*x+R*R)
print('min of the regular part of A\' =%.3f (must be >=0)'%dA(x).min())
v=sum(.5*ai*np.log1p((ri/(x-ti))**2) for ai,ti,ri in zip(a,t0,r))+.5*KK*np.log1p((x/R)**2)
# zeros of f: points where A crosses pi Z
g=np.unique(np.r_[np.linspace(-T,T,60001),t0]); tau=[];mul=[]
Al=A(np.nextafter(g[:-1],g[1:])); Ah=A(np.nextafter(g[1:],g[:-1]))
for lo,hi,p,q in zip(g[:-1],g[1:],Al,Ah):
    for k in range(int(np.floor(p/np.pi))+1,int(np.floor(q/np.pi))+1):
        l0,h0=lo,hi
        for _ in range(55):
            m=.5*(l0+h0)
            if A(m)<k*np.pi: l0=m
            else: h0=m
        tau.append(.5*(l0+h0)); mul.append(1)
jump=[]
for ti,ai in zip(t0,a):
    m=int(np.floor(A(ti)/np.pi)-np.floor(A(np.nextafter(ti,-9e9))/np.pi)); jump.append(m)
    if m: tau.append(ti); mul.append(m)
tau=np.array(tau); mul=np.array(mul,float)
print('zeros used: %d, multiplicities at the spikes: %s'%(len(tau),jump))
# pi*hs(x) = const + sum_l (-pi m_l) log|x-tau_l| + sum_i pi a_i log|x-t_i| + int log|x-t| (regular part of A')dt  over [-T,T], end corrections constant+O(x/T)
S=np.zeros_like(x)
for i in range(0,len(tau),400): S-=np.log(np.abs(x[:,None]-tau[None,i:i+400]))@mul[i:i+400]
for ti,ai in zip(t0,a): S+=ai*np.log(np.abs(x-ti))
k=np.arange(-hN+1,hN)*h; L=lambda s: s*np.log(np.abs(s))-s
ker=(L(k+h/2)-L(k-h/2))
S+=fftconvolve(dA(x),ker,mode='full')[hN-1:2*hN-1]/np.pi
# boundary terms of the integration by parts: -s(T)log|T-x|+s(-T)log|x+T|
sT=A(T)-np.pi*np.floor(A(T)/np.pi)-np.pi/2; smT=A(-T)-np.pi*np.floor(A(-T)/np.pi)-np.pi/2
S+=(-sT*np.log(T-x)+smT*np.log(x+T))/np.pi
w=v+S; w-=np.interp(0.013,x,w)
sel=np.abs(x)<26
f=np.where(sel,(-1.0)**np.floor(A(x)/np.pi)*np.exp(-w),0)*np.exp(.25j*np.pi*(x+x*np.abs(x))*2)
print('sup|f|=%.3g, |f| at |x| about 10, 20, 25: %s'%(np.abs(f).max(),[float('%.2g'%np.abs(f[np.abs(np.abs(x)-X)<.5]).max()) for X in (10,20,25)]))
F=np.fft.fftshift(np.fft.fft(f))*h; xi=np.fft.fftshift(np.fft.fftfreq(hN,h))
tot=np.sum(np.abs(F)**2)
print('mass of f^ on xi<0: %.2e, on xi<-0.5: %.2e, on (0,2): %.3f, on xi>2: %.3f (fractions of the L2 norm squared)'%(np.sum(np.abs(F[xi<-1e-9])**2)/tot,np.sum(np.abs(F[xi<-.5])**2)/tot,np.sum(np.abs(F[(xi>=0)&(xi<2)])**2)/tot,np.sum(np.abs(F[xi>=2])**2)/tot))
print('sup of |f^| on (-20,-0.1): %.2e, on (0,20): %.2e'%(np.abs(F[(xi>-20)&(xi<-.1)]).max(),np.abs(F[(xi>0)&(xi<20)]).max()))
# Part 2
rng=np.random.default_rng(8)
for kap in (0,1,2,3):
    worst=0
    for trial in range(40):
        fam=[]; budget=2.0**-12
        for j in range(3,16):
            Lj=2.0**j; b=budget*rng.random()*2.0**-(1+rng.integers(0,6))/Lj**kap; s=0
            for _ in range(rng.integers(0,25)):
                q=int(rng.integers(6,24)); 
                if s+4.0**-q>b: continue
                p=int(rng.integers(0,2**min(q,10)))*2**max(0,q-10); I=(Lj*(1+p*2.0**-q),Lj*2.0**-q)
                if any(not(I[0]+I[1]<=c[0] or c[0]+c[1]<=I[0]) for c in fam): continue
                fam.append((I[0],I[1],j)); s+=4.0**-q
        if not fam: continue
        f0=np.array(fam); xc=f0[:,0]+f0[:,1]/2; l=f0[:,1]; jj=f0[:,2]; rc=np.empty(len(l))
        for j in set(jj):
            i=np.nonzero(jj==j)[0]; rc[i]=[np.max(l[i]*(1+np.abs(y-xc[i])/l[i])**-1.5) for y in xc[i]]
        X=np.r_[xc,xc+l,-xc,0.,rng.uniform(-2**16,2**16,200)]
        val=np.array([np.sum(2.0**(jj*kap)*l*rc/(rc**2+(y-xc)**2)) for y in X])/(1+np.abs(X))**kap; worst=max(worst,val.max())
    print('kappa=%d: largest weighted sum/(1+|x|)^kappa = %.3f'%(kap,worst))
