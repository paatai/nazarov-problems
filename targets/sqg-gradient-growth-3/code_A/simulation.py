# Curated by Paata Ivanisvili
# Small simulation of the scenario of constructor_A.md at moderate viscosity (illustration only, not part of the proof):
# background theta_b (s = 0.05) + plateau of height b = 0.03 with a front of width h0 = 0.3 on y = 0, kappa = 0.001, grid 720^2.
import numpy as np, time
n=720; h=2*np.pi/n; x=np.arange(n)*h; X,Y=np.meshgrid(x,x,indexing='ij')
kx=np.fft.fftfreq(n,1/n)[:,None]; ky=np.arange(n//2+1)[None,:]; K=np.sqrt(kx**2+ky**2); Ki=np.where(K>0,1/np.where(K>0,K,1),0)
F=np.fft.rfft2; iF=lambda a: np.fft.irfft2(a,s=(n,n)); mask=(np.abs(kx)<n/3)&(ky<n/3)
s=0.05; e=np.sin(X)*np.sin(Y); f=lambda r: np.maximum(np.abs(r)-s,0)*np.sign(r); g=lambda r:r-f(r); I=lambda a:a.sum()*h*h; phi=0*e
for it in range(200):
    psi=e+phi; mu=1/(1-I(g(psi)*e)/np.pi**2); gh=g(psi); gp=gh-I(gh*e)/np.pi**2*e; den=K-np.sqrt(2)*mu; den[np.abs(den)<.3]=np.inf
    new=-np.sqrt(2)*mu*iF(F(gp)/den); d=np.abs(new-phi).max(); phi=new
    if d<1e-12: break
psi=e+phi; thb=-np.sqrt(2)*mu*f(psi); lam=iF(-kx*ky*F(psi))[0,0]
b,h0,kap=0.03,0.3,0.001
step=lambda r: np.clip(1-(np.abs(r)-0.05)/0.15,0,1); j=step(psi); j=j*j*(3-2*j)
q=np.tanh(np.sin(Y)/h0*1.5)
th=thb+b*q*j; tf=F(th)*mask
def rhs(tf):
    pf=tf*Ki; u1=iF(-1j*ky*pf); u2=iF(1j*kx*pf); tx=iF(1j*kx*tf); ty=iF(1j*ky*tf)
    return -F(u1*tx+u2*ty)*mask
dt=0.005; E=np.exp(-kap*K*dt); E2=np.exp(-kap*K*dt/2); t=0; t0=time.time()
iy=int(round(0.5/h)); ix=int(round(0.06/h))
for m in range(701):
    if m%100==0:
        ty=iF(1j*ky*tf); th=iF(tf); nn=np.abs(psi)<0.012
        print("t=%.1f slope at O=%.3f  slope*exp(-lam t)=%.3f slope at O'=%.3f th(0.06,0.5)=%.4f th(0.06,0.1)=%.4f  L2 dev=%.4f (%.0fs)"%(t,ty[0,0],ty[0,0]*np.exp(-lam*t),ty[0,n//2],th[ix,iy],th[ix,int(round(.1/h))],np.sqrt(I((th-thb)**2)),time.time()-t0),flush=True)
    k1=rhs(tf); k2=rhs(E2*(tf+dt/2*k1)); k3=rhs(E2*tf+dt/2*k2); k4=rhs(E*tf+dt*E2*k3)
    tf=E*tf+dt/6*(E*k1+2*E2*(k2+k3)+k4); t+=dt
print('lam',lam)
