# Curated by Paata Ivanisvili
"""Evidence only: pseudo-spectral solution of (2.1) with the datum (3.2).  Large-scale quantities of Section 3: psi(O,t), A(t),
|Theta_perp|^2 (Lemma 3.2) and the winding identity along trajectories (Lemma 3.3).  Small scales are not resolved
(sup|Theta| exceeds 1 by the Gibbs phenomenon), so the printed gradients are not reliable.
usage: simulate.py N kappa T rho dt      (simulation.txt: 256 0.0003 24 0.3 0.02)"""
import numpy as np, sys, time
N=int(sys.argv[1]); kap=float(sys.argv[2]); T=float(sys.argv[3]); rho=float(sys.argv[4]); dt=float(sys.argv[5])
x=np.arange(N)*2*np.pi/N; X1,X2=np.meshgrid(x,x,indexing="ij")
k=np.fft.fftfreq(N,1/N); k2=np.fft.rfftfreq(N,1/N); K1,K2=np.meshgrid(k,k2,indexing="ij"); A=np.hypot(K1,K2); iA=np.where(A>0,1/np.where(A>0,A,1),0)
deal=(np.abs(K1)<N/3)&(np.abs(K2)<N/3)
def bump(s):
    s=np.abs(s); t=np.clip(2*s-1,1e-9,1-1e-9); a=np.exp(-1/(1-t)); b=np.exp(-1/t); return np.where(s<=.5,1,np.where(s>=1,0,a/(a+b)))
d0=np.abs((X1+np.pi/2)%np.pi-np.pi/2)          # distance of x1 to pi Z
Th0=(1-bump(d0/rho))*np.cos(X2)
F=np.fft.rfft2; I=lambda h:np.fft.irfft2(h,s=(N,N))
def vel(h): p=h*iA; return I(-1j*K2*p),I(1j*K1*p)
def rhs(h):
    u1,u2=vel(h); return -F(u1*I(1j*K1*h)+u2*I(1j*K2*h))*deal
# trajectories: a uniform sample of S, bilinear interpolation of the velocity
m=48; g1=(np.arange(2*m)+.5)*np.pi/m; g2=-np.pi/2+(np.arange(m)+.5)*np.pi/m; P=np.stack(np.meshgrid(g1,g2,indexing="ij"),-1).reshape(-1,2).copy(); P0=P.copy()
def interp(f,p):
    a=p[:,0]/(2*np.pi)*N; b=p[:,1]/(2*np.pi)*N; i=np.floor(a).astype(int); j=np.floor(b).astype(int); s=a-i; t=b-j
    return (1-s)*(1-t)*f[i%N,j%N]+s*(1-t)*f[(i+1)%N,j%N]+(1-s)*t*f[i%N,(j+1)%N]+s*t*f[(i+1)%N,(j+1)%N]
alpha=lambda p: np.angle(np.sin((p[:,0]+1j*p[:,1])/2))
tot=np.zeros(len(P)); al=alpha(P); h=F(Th0)*deal; psiO=0; mn=9; t=0; t0=time.time(); G0=np.hypot(I(1j*K1*F(Th0)),I(1j*K2*F(Th0))).max(); E=np.exp(-kap*A*dt); E2=np.exp(-kap*A*dt/2)
n=int(round(T/dt)); perpmax=0
for s in range(n+1):
    if s%max(1,n//12)==0:
        th=I(h); grad=np.hypot(I(1j*K1*h),I(1j*K2*h)).max(); a=(th*np.cos(X2)).mean()*2; perp=((th-a*np.cos(X2))**2).mean()*4*np.pi**2
        print("t=%6.2f |grad|=%7.2f ratio=%6.2f  psi(O)=%.4f  A=%.4f  |Tperp|^2=%.4f (8 pi rho=%.2f) sup|Th|=%.3f  -mean winding=%.4f  int psi(O)/pi=%.4f"%(t,grad,grad/G0,I(h*iA)[0,0],a,perp,8*np.pi*rho,np.abs(th).max(),-tot.mean(),psiO/np.pi),"%.0fs"%(time.time()-t0),flush=True)
    if s==n: break
    p0=I(h*iA)[0,0]
    # integrating factor RK4 for the field, RK4 for trajectories with fields at the three stage times (midpoint field from the RK stages)
    k1=rhs(h); h2=E2*(h+dt/2*k1); k2_=rhs(h2); h3=E2*h+dt/2*k2_; k3=rhs(h3); h4=E*h+dt*E2*k3; k4=rhs(h4)
    hn=E*h+dt/6*(E*k1+2*E2*(k2_+k3)+k4)
    U0=vel(h); Um=vel(h3); U1=vel(hn); V=lambda U,p: np.stack([interp(U[0],p),interp(U[1],p)],-1)
    q1=V(U0,P); q2=V(Um,P+dt/2*q1); q3=V(Um,P+dt/2*q2); q4=V(U1,P+dt*q3); P=P+dt/6*(q1+2*q2+2*q3+q4)
    an=alpha(P); d=an-al; d=(d+np.pi/2)%np.pi-np.pi/2; tot+=d; al=an
    h=hn; psiO+=dt*(p0+I(h*iA)[0,0])/2; t+=dt
# identity: -int_S Delta alpha dx = 2 pi int psi(O) dt, |S|=2 pi^2  =>  -mean = int psi(O)/pi
print("winding identity: -mean = %.4f, int psi(O)/pi = %.4f"%(-tot.mean(),psiO/np.pi)); sel=lambda c:(np.abs(P0[:,0]-c)<=np.pi/2-rho)&(np.abs(P0[:,1])<=np.pi/2-rho)
print("max winding in N1, N2: %.3f %.3f  vs T/(2 pi)=%.3f"%(-tot[sel(np.pi/2)].min(),-tot[sel(3*np.pi/2)].min(),T/(2*np.pi)))
