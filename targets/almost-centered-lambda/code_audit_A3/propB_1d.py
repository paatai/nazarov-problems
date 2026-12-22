# Curated by Paata Ivanisvili
# Test D: Proposition B with finite T on the circle (one dimension), K=[-sqrt3,sqrt3] (variance 1):
#  L := [ p/(p-1) ||f||^p - 1/(p-1) ||P_T f||^p ]^(1/p)  <=  ||M_0 f||_p + C D_T(f)^(1/p),   D_T = int_0^T int (sqrt(tau)|u_x|)^p dx dtau/tau (plus one octave)
# for multiplicative cascades with many scales and small steps (small D) and for indicator cascades.
import numpy as np
rng=np.random.default_rng(1)
N=2**17; k=2*np.pi*np.fft.fftfreq(N,d=1.0)
def cascade(levels,base,a,kind):
    f=np.ones(N); x=np.arange(N)
    for j in range(1,levels+1):
        P=N//base**j
        if P<2: break
        if kind=='cos': f*=1+a*np.cos(2*np.pi*x/P+rng.random()*6.28)
        if kind=='step': f*=1+a*np.sign(np.sin(2*np.pi*(x+rng.integers(P))/P)+1e-9)
        if kind=='strip': f*=((x+rng.integers(P))%P<(1-a)*P)
    return f
def M0(f):
    c=np.concatenate([[0],np.cumsum(np.concatenate([f,f,f]))]); best=f.copy(); idx=np.arange(N)+N
    for r in np.unique(np.round(np.exp(np.linspace(0,np.log(N/2),260))).astype(int)):
        best=np.maximum(best,(c[idx+r+1]-c[idx-r])/(2*r+1))
    return best
for p in (4,6):
    for kind,lv,base,a in (('cos',8,4,.1),('cos',8,4,.3),('cos',16,2,.2),('step',8,4,.1),('step',8,4,.3),('step',5,8,.5),('strip',8,4,.1),('strip',8,4,.3),('strip',5,8,.5)):
        f=cascade(lv,base,a,kind); fh=np.fft.fft(f); n=lambda g: (np.mean(np.abs(g)**p))**(1/p)
        D=0; ts=np.exp(np.arange(np.log(.05),np.log(N**2/20),.2))
        for t in ts: D+=0.2*np.mean((np.sqrt(t)*np.abs(np.real(np.fft.ifft(1j*k*fh*np.exp(-t*k*k/2)))))**p)
        PT=n(np.real(np.fft.ifft(fh*np.exp(-ts[-1]*k*k/2))))
        Lh=(p/(p-1)*n(f)**p-PT**p/(p-1))**(1/p); m=n(M0(f))
        print('p',p,kind,'levels',lv,'a',a,'| (D/||f||^p)^(1/p)=%.3f  lower bound L/||f||=%.4f  ||M_0 f||/||f||=%.4f  needed C=%.2f'%(D**(1/p)/n(f),Lh/n(f),m/n(f),max(0,(Lh-m)/D**(1/p))),flush=True)
