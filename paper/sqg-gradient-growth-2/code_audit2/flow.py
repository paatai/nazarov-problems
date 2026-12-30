# Curated by Paata Ivanisvili
# N165 paper audit 2: tests of (h), Lemma 6.1 and Lemma 7.1 on the computed steady flow (output of steady.py, D = 48).
import numpy as np
z=np.load('/tmp/n165/psi_48.npz'); psi=z['psi']; D=float(z['D']); dx=float(z['dx']); N1,N2=psi.shape; o=N2//2
k1=np.fft.fftfreq(N1,1/N1)*np.pi/D; k2=np.fft.rfftfreq(N2,1/N2)*np.pi/(3*D); f=np.fft.rfft2(psi)
u1=-np.fft.irfft2(f*1j*k2[None,:],s=psi.shape); u2=np.fft.irfft2(f*1j*k1[:,None],s=psi.shape)
def lag(t): return np.stack([-(t)*(t-1)*(t-2)/6,(t+1)*(t-1)*(t-2)/2,-(t+1)*t*(t-2)/2,(t+1)*t*(t-1)/6])
def ip(g,a,b):   # local cubic interpolation
    p=a/dx; q=b/dx+o; i=np.floor(p).astype(int); j=np.floor(q).astype(int); A=lag(p-i); B=lag(q-j); s=0
    for m in range(4):
        for n in range(4): s=s+A[m]*B[n]*g[(i+m-1)%N1,(j+n-1)%N2]
    return s
def back(a,b,t,dt=.02):
    n=int(round(t/dt)); v=lambda a,b:(-ip(u1,a,b),-ip(u2,a,b)); mx=np.abs(a).copy()
    for _ in range(n):
        k=v(a,b); l=v(a+dt/2*k[0],b+dt/2*k[1]); m=v(a+dt/2*l[0],b+dt/2*l[1]); w=v(a+dt*m[0],b+dt*m[1]); a=a+dt/6*(k[0]+2*l[0]+2*m[0]+w[0]); b=b+dt/6*(k[1]+2*l[1]+2*m[1]+w[1])
    return a,b
r=.05; aa=r; t=30.; phi=lambda s:ip(u2,np.zeros_like(s),s); h0=lambda s:r*np.where(np.abs(s)<1e-9,1.,phi(back(np.zeros_like(s),s,t)[1])/np.where(np.abs(s)<1e-9,1,phi(s)))
X2=np.array([1e-3,.3,1.,2.,4.,8.,14.]); h=h0(X2); print("h(x2,t)/r at t=30:",["%.2e"%v for v in h/r])
s1=[];lo=9;hi=0;Mlo=9;hi2=0
for x2,hh in zip(X2,h):
    x1=np.geomspace(1e-7,1.,60); x1=x1[x1*min(1,x2)<.02]; b=np.full_like(x1,x2); a,_=back(x1,b,t); e=1e-4; a2,b2=back(x1*(1+e),b,t); dX=(a2-a)/(x1*e); rho=np.minimum(1,x1+hh); rs=np.minimum(1,a+r)
    q=a*hh/(x1*r); M=dX*rho/rs; s=a<=.5; hi2=max(hi2,(a*hh/(x1*r)).max()); print(" x2=%-6g ratio X1(0)h/(x1 r) where X1(0)<=1/2: %.3f..%.3f ; all: max %.2f ; d1X1*rho/rho_0: %.3f..%.3f"%(x2,q[s].min() if s.any() else np.nan,q[s].max() if s.any() else np.nan,q.max(),M.min(),M.max()))
# Lemma 7.1: beta = a r/((r+|Xi|) rho), claim rho I^2 <= C a l P0 with l = log(1/min h)
rng=np.random.default_rng(3); l=np.log(1/h.min())
for x2,hh in ((1e-3,h[0]),(1.,h[2]),(8.,h[5])):
    g=np.concatenate([[0],np.geomspace(1e-9,.4,900)]); g1=g[g*min(1,x2)<.05]; Xi=np.concatenate([[0],back(g1[1:],np.full(len(g1)-1,x2),t)[0]]); Be=lambda y:aa*r/((r+np.interp(np.abs(y),g1,Xi))*np.minimum(1,np.abs(y)+hh)); w=0
    for _ in range(4000):
        x=rng.choice([-1,1])*10**rng.uniform(-8,np.log10(g1[-1]/2)); e=10**rng.uniform(-8,np.log10(g1[-1]/2)); pts=np.unique(np.concatenate([np.linspace(0,e,400),np.geomspace(e*1e-7,e,400),np.clip(-x+np.concatenate([-np.geomspace(1e-10,1,300),np.geomspace(1e-10,1,300)]),0,e)])); y=Be(x+pts); I=np.trapz(y,pts); P=np.trapz(y*pts,pts); w=max(w,min(1,abs(x)+hh)*I*I/(aa*l*P))
    print("Lemma 7.1, x2=%g: largest rho I^2/(a l P0) over 4000 random (x1,e): %.3f"%(x2,w))
