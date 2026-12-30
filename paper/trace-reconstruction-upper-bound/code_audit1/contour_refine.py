# Curated by Paata Ivanisvili
# N203, paper audit 1: the error of (5.10), m = 2, under refinement of the grid (it has to fall like h^2 because of the kink at Omega = 0).
import numpy as np
rho=1/2.002; sig=3.; b=.1/sig; t=[1.3,-1.3+.02]; j=[-3,4]; L=27/sig
for N in (901,1801,3601,7201):
    u1=np.linspace(-L,L,N)[::1 if N<3000 else (N-1)//1800]; x=(np.arange(N)-N//2)*(2*L/(N-1)); U1,X=np.meshgrid(u1,x,indexing='ij'); U2=X-U1-t[0]-t[1]
    Om=U1+U2+t[0]+t[1]; v1=b+1j*U1; v2=-2*b-rho*abs(Om)+1j*U2; w=(sig/np.sqrt(2*np.pi))**2*np.exp(sig**2/2*(v1*v1+v2*v2)); s=b+rho*abs(Om)
    f=np.exp((-s+1j*Om)*j[1])*np.exp(-b-1j*(U1+t[0]))**(j[1]-j[0])*w; h=N//2
    val=np.trapezoid(np.trapezoid(f[:,:h+1]*(1-1j*rho),x[:h+1],axis=1)+np.trapezoid(f[:,h:]*(1+1j*rho),x[h:],axis=1),u1)
    print(N,'error %.2e'%abs(val-np.exp(-(j[0]**2+j[1]**2)/(2*sig**2)+1j*(t[0]*j[0]+t[1]*j[1]))))
