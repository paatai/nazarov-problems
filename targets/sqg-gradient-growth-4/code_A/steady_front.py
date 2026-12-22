# Curated by Paata Ivanisvili
# Illustration only: steady state of Lemma 4.1 (s = 0.015, b = 0.004) and a front of width h0 = 0.35 in it, kappa = 0.001, grid 480 x 720.
import numpy as np, time
# steady state Lam psi = lam_e mu f(psi) - b sigma(y) in the class (a=3/4), and a simulation of the front in this geometry
a=.75; Lx=2*np.pi/a; Ly=4*np.pi; nx,ny=480,720
x=np.arange(nx)*Lx/nx; y=np.arange(ny)*Ly/ny; X,Y=np.meshgrid(x,y,indexing='ij'); dA=(Lx/nx)*(Ly/ny)
kx=2*np.pi/Lx*np.fft.fftfreq(nx,1/nx)[:,None]; ky=2*np.pi/Ly*np.arange(ny//2+1)[None,:]; K=np.sqrt(kx**2+ky**2); Ki=np.where(K>0,1/np.where(K>0,K,1),0)
Fo=np.fft.rfft2; iF=lambda h: np.fft.irfft2(h,s=(nx,ny)); I=lambda g: g.sum()*dA
s,b=0.015,0.004; lam=1.25; e=np.sin(a*X)*np.sin(Y); sig=np.sign(np.round(np.sin(Y/2),12)); f=lambda r: np.maximum(np.abs(r)-s,0)*np.sign(r); g=lambda r: r-f(r); ne=I(e*e)
phi=0*e
for it in range(1500):
    psi=e+phi; mu=1/(1-I(g(psi)*e)/ne); rhs=-lam*mu*g(psi)-b*sig; rhs=rhs-I(rhs*e)/ne*e
    den=K-lam*mu; den[np.abs(den)<.12]=np.inf; new=iF(Fo(rhs)/den); new=new-I(new*e)/ne*e; d=np.abs(new-phi).max(); phi=.35*new+.65*phi
    if d<1e-11: break
psi=e+phi; Tb=b*sig-lam*mu*f(psi); res=np.abs(iF(K*Fo(psi))+Tb).max()
print('iterations',it,'d',d,'mu',mu,'residual (grid)',res,'|phi|_inf',np.abs(phi).max())
even=.5*(phi+np.roll(phi[::-1,:],1,axis=0)); print('even part of phi / b:',np.abs(even).max()/b)
pxy=iF(-kx*ky*Fo(psi)); print('strain at O, O\'\', P, Q:',pxy[0,0],pxy[0,ny//4],pxy[nx//2,0],pxy[nx//2,ny//4])
kap=0.001; h0=0.35; q=np.tanh(1.5*np.sin(Y/2)*2/h0); th=Tb+b*(q-sig)
mask=(np.abs(kx)<kx.max()*2/3)&(ky<ky.max()*2/3); tf=Fo(th)*mask
def R(tf):
    p=tf*Ki; u1=iF(-1j*ky*p); u2=iF(1j*kx*p); return -Fo(u1*iF(1j*kx*tf)+u2*iF(1j*ky*tf))*mask
dt=.006; E=np.exp(-kap*K*dt); E2=np.exp(-kap*K*dt/2); t=0; t0=time.time(); iy=lambda v:int(round(v/Ly*ny))
for m in range(701):
    if m%100==0:
        th=iF(tf); ty=iF(1j*ky*tf)
        print('t=%.1f slope O %.3f slope*exp(-lam0 t) %.3f | theta/b on axis at y=.2,.5,1,2,pi: %s | L2 dev %.4f (%.0fs)'%(t,ty[0,0],ty[0,0]*np.exp(-pxy[0,0]*t),np.round(th[0,[iy(.2),iy(.5),iy(1.),iy(2.),iy(np.pi)]]/b,3),np.sqrt(I((th-Tb)**2)),time.time()-t0),flush=True)
    k1=R(tf); k2=R(E2*(tf+dt/2*k1)); k3=R(E2*tf+dt/2*k2); k4=R(E*tf+dt*E2*k3); tf=E*tf+dt/6*(E*k1+2*E2*(k2+k3)+k4); t+=dt
