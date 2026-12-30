# Curated by Paata Ivanisvili
# test of (4.1): Theta odd in y; velocity along the wall by FFT on a large box against the polar formula
import numpy as np
N=1024; Lb=40.; x=(np.arange(N)-N//2)*Lb/N; X,Y=np.meshgrid(x,x,indexing='ij')
Th=lambda X,Y: Y*np.exp(-(X-0.7)**2-0.8*Y**2)*(1+0.5*X)-0.6*Y*np.exp(-((X+1.2)**2+Y**2)/0.7)
k=2*np.pi*np.fft.fftfreq(N,Lb/N); KX,KY=np.meshgrid(k,k,indexing='ij'); K=np.hypot(KX,KY); K[0,0]=1
u1=np.real(np.fft.ifft2(-1j*KY/K*np.fft.fft2(Th(X,Y))))
r=np.exp(np.linspace(np.log(1e-6),np.log(20),4000)); ph=(np.arange(400)+.5)*np.pi/400
for x0 in (-1.0,0.0,0.5,1.5):
    i=np.argmin(abs(x-x0)); a=x[i]
    tb=(Th(a+r[:,None]*np.cos(ph),r[:,None]*np.sin(ph))*np.sin(ph)).sum(1)*np.pi/400
    print("x=%.2f  FFT %.5f   formula %.5f"%(a,u1[i,N//2],-(1/np.pi)*np.trapezoid(tb,np.log(r))))
