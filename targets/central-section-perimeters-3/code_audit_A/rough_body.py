# (7.6) for a convex body that is rough at EVERY point: rotate a regular polygon (edges of angular length h, inscribed in the circle).
# f = rho-1 is of size h^2 and |grad f| of size h everywhere.  Test function: Gaussian of width lam = h at the poles.
# Expected from Lemma 5.2(c):  nonlocal term / lam^2 = O(||f||_inf) = O(h^2), while the terms on the left side are O(1).
import numpy as np
from numpy.polynomial import legendre as L
GX,GW=np.polynomial.legendre.leggauss(12)
def run(M):
    h=np.pi/(2*M); lam=h; N=int(12/lam)//2*2                 # M edges between pole and equator, vertices at multiples of h
    x,wx=np.polynomial.legendre.leggauss(400); pm=min(9*lam,np.pi/2); p=.5*pm*(x+1); wt=.5*pm*wx*np.sin(p); z=np.cos(p); v=np.exp(-np.sin(p)**2/(2*lam**2))
    c=np.zeros(N+1); p0=np.ones_like(z); p1=z.copy(); c[0]=(wt*v).sum(); m=np.pi; b=np.zeros(N+1); b[0]=c[0]/m
    for k in range(1,N+1):
        if k%2==0: c[k]=(2*k+1)*(wt*v*p1).sum(); m*=(1-(k-2))/(k+2); b[k]=c[k]/m
        p0,p1=p1,((2*k+1)*z*p1-k*p0)/(k+1)
    zz=np.linspace(0,1,6001); 
    from numpy import interp
    bt=L.legval(np.linspace(0,1,40001)**2,b); B=lambda t:interp(np.sqrt(np.abs(t)),np.linspace(0,1,40001),bt)
    s=2*np.pi*(np.arange(2400)+.5)/2400; non=0; ann=[]; loc=0
    for j in range(M):
        ph=h*(j+.5)+.5*h*GX; mid=h*(j+.5); rho=np.cos(h/2)/np.cos(ph-mid); d=np.cos(h/2)*np.sin(ph-mid)/np.cos(ph-mid)**2
        e=np.sqrt(rho[:,None]**2+d[:,None]**2*np.cos(s)**2)-1
        val=4*np.pi*.5*h*(GW*np.sin(ph)*(e**2*B(np.sin(ph)[:,None]*np.sin(s))).mean(1)*2*np.pi).sum(); non+=val; ann.append(val)
        f=rho-1; zc=np.cos(ph); w=np.exp(-np.sin(ph)**2/(2*lam**2)); wp=-np.sin(ph)*zc/lam**2*w; wpp=(-(np.cos(2*ph))/lam**2+(np.sin(ph)*zc/lam**2)**2)*w; lap=wpp+wp*zc/np.sin(ph)
        loc+=4*np.pi*.5*h*(GW*np.sin(ph)*((2*f+f*f)*(lap+2*w)+w*d**2+d**2*wp*zc/np.sin(ph))).sum()
    print("h=lam=%.4f  sup|f|=%.2e  left side/lam^2 = %+.5f   nonlocal/lam^2 = %+.3e   ratio to sup|f|: %.3f   far part (r>8 lam)/lam^2: %+.2e"%(h,1-np.cos(h/2),loc/lam**2,non/lam**2,non/lam**2/(1-np.cos(h/2)),sum(ann[8:])/lam**2))
for M in (8,16,32,64): run(M)
