# Curated by Paata Ivanisvili
import numpy as np
# identity: int u_pv C_pv dmu = (pi^2/3) int theta^2 e^{-4 i alpha} dmu for a smooth closed curve with smooth density (compact support)
N=600; t=2*np.pi*np.arange(N)/N
for (a,b,c,d) in ((0.3,0.1j,0.2,0.5),(0.15-0.2j,0.05,0.4,-0.3)):
    z=np.exp(1j*t)+a*np.exp(-1j*t)+b*np.exp(2j*t); m=1+c*np.cos(t)+d*np.sin(2*t)*0.8   # mass density in t
    zp=1j*np.exp(1j*t)-1j*a*np.exp(-1j*t)+2j*b*np.exp(2j*t)
    dz=z[:,None]-z[None,:]; i=np.arange(N); odd=((i[:,None]-i[None,:])%2)==1
    K=np.zeros((N,N),complex);C=K.copy(); K[odd]=np.conj(dz[odd])/dz[odd]**2; C[odd]=1/dz[odd]
    w=4*np.pi/N; u=K@m*w; cc=C@m*w
    th=m/np.abs(zp); al=np.angle(zp)
    L=(u*cc*m).sum()*2*np.pi/N; R=np.pi**2/3*(th**2*np.exp(-4j*al)*m).sum()*2*np.pi/N
    print(L,R,abs(L-R))
