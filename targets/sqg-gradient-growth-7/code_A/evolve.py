# Curated by Paata Ivanisvili
# Evolution of (SQG_kappa) from Theta_0=(1-2a)Theta_*+a*(2/pi)arctan(sin-type front) near the kink. Checks (illustration only):
# L2 distance to the background (|x2|<D2/4), strain at O, sup|Theta| in the dead zone {|psi_*|<=1/2}, width of the front at x2=0 against r*exp(-int strain).
import numpy as np, sys
D,D2,n1,n2=16.,48.,512,1536; a=float(sys.argv[1]); kap=float(sys.argv[2]); Tend=float(sys.argv[3]); r=float(sys.argv[4])
x1=-D+2*D*np.arange(n1)/n1; x2=-D2+2*D2*np.arange(n2)/n2; X1,X2=np.meshgrid(x1,x2,indexing='ij')
k1=np.pi/D*np.fft.fftfreq(n1,1/n1); k2=np.pi/D2*np.fft.rfftfreq(n2,1/n2); K1,K2=np.meshgrid(k1,k2,indexing='ij'); K=np.hypot(K1,K2); Ki=np.zeros_like(K); Ki[K>0]=1/K[K>0]
F2=np.fft.rfft2; I2=lambda f:np.fft.irfft2(f,s=(n1,n2)); mask=(np.abs(K1)<2/3*np.abs(k1).max())*(K2<2/3*k2.max())
F=lambda s:np.sign(s)*np.minimum(1,np.maximum(np.abs(s)-1,0))
r1=lambda f:np.roll(f[::-1,:],1,axis=0); r2=lambda f:np.roll(f[:,::-1],1,axis=1); sym=lambda f:.25*(f-r1(f)-r2(f)+r1(r2(f)))
S=np.sign(np.round(np.sin(np.pi*X1/D),12))*np.sign(np.round(np.sin(np.pi*X2/D2),12)); psi=I2(Ki*F2(S))
for it in range(3000):
    q=sym(I2(Ki*F2(F(psi)))); e=np.abs(q-psi).max(); psi=q
    if e<1e-12: break
Ts=F(psi); front=2/np.pi*np.arctan(np.sin(np.pi*X1/D)*D/np.pi/r)
th=F2((1-2*a)*Ts+a*front)*mask*np.exp(-(K*.06)**2)
def rhs(t):
    u1=I2(-1j*K2*Ki*t); u2=I2(1j*K1*Ki*t); return -1.0*mask*F2(u1*I2(1j*K1*t)+u2*I2(1j*K2*t)),u1,u2
dt=.02; E=np.exp(-kap*K*dt/2); dead=(np.abs(psi)<=.5); near=np.abs(X2)<D2/4; i0,j0=n1//2,n2//2; dA=4*D*D2/n1/n2
A=0; t=0; nst=int(Tend/dt); out=[]
for s in range(nst+1):
    if s%int(round(Tend/8/dt))==0:
        f=I2(th); h=I2(Ki*th)-psi; st=I2(-K1*K2*Ki*th)[i0,j0]; prof=f[i0:,j0]; w=np.interp(a/2,prof[:n1//8],x1[i0:i0+n1//8]) if prof[:n1//8].max()>a/2 else np.nan
        print('t=%5.1f  |Th-Th*|_2=%.3f  |psi-psi*|_2=%.3f  strain(O)=%.3f  sup dead zone=%.4f (a=%.3f)  half width at x2=0: %.3f  (r e^-A=%.3f)  sup|grad|=%.2f'%(t,np.sqrt(np.sum(((f-Ts)**2)[near])*dA),np.sqrt(np.sum((h**2)[near])*dA),st,np.abs(f[dead]).max(),a,w,r*np.exp(-A),np.hypot(I2(1j*K1*th),I2(1j*K2*th)).max()))
    k_1,u1,u2=rhs(th); A+=dt*I2(-K1*K2*Ki*th)[i0,j0]
    a2=E*(th+dt/2*k_1); k_2=rhs(a2)[0]; a3=E*th+dt/2*k_2; k_3=rhs(a3)[0]; a4=E*E*th+dt*E*k_3; k_4=rhs(a4)[0]
    th=E*E*th+dt/6*(E*E*k_1+2*E*(k_2+k_3)+k_4); t+=dt
