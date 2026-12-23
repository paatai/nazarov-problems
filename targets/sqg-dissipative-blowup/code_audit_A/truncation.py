# Curated by Paata Ivanisvili
# Audit A, Lemma 6.1: W=w0(Y)+eta cos(x) w1(Y) with tails |Y|^{-1-2 alpha}; eta(X)=chi0(X/l), chi=chi0(X/LL)chi0(Y/D).
# Compares the plane quantities of G=chi W(lam X,Y;eta(X)) with chi times the cylinder quantities.
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq,fft,ifft
al,lam=.05,.62
def chi0(t):
    t=np.abs(t); f=lambda u:np.where(u>0,np.exp(-1/np.maximum(u,1e-12)),0.); u=(1-t)/.5
    return np.where(t<=.5,1.,f(u)/(f(u)+f(1-u)))
w0=lambda Y:(1+Y**2)**(-.5-al); w1=lambda Y:.7*(1+(Y/1.3)**2)**(-.5-al)*np.cos(.8*Y)
def line(op,w,h,n=2**21):     # multiplier op(xi) applied to w on a long line
    Y=(np.arange(n)-n//2)*h; xi=2*np.pi*fftfreq(n,h); return Y,np.real(ifft(op(xi)*fft(np.fft.ifftshift(w(Y)))))
def run(D,h=.25,lf=2.,LLf=8.,pad=3):
    l=lf*D; LL=LLf*D
    nx=int(2**np.ceil(np.log2(pad*2*LL/h))); ny=int(2**np.ceil(np.log2(pad*2*D/h)))
    X=(np.arange(nx)-nx//2)*h; Y=(np.arange(ny)-ny//2)*h; XX,YY=np.meshgrid(X,Y,indexing='ij')
    ch=chi0(XX/LL)*chi0(YY/D); et=chi0(XX/l); c=np.cos(lam*XX); s=np.sin(lam*XX)
    G=ch*(w0(YY)+et*c*w1(YY))
    kx=2*np.pi*fftfreq(nx,h)[:,None]; ky=2*np.pi*fftfreq(ny,h)[None,:]; K=np.hypot(kx,ky); K1=np.where(K==0,1,K)
    F=fft2(np.fft.ifftshift(G)); op=lambda m:np.fft.fftshift(np.real(ifft2(m*F)))
    V1=op(-1j*ky/K1); V2=op(1j*kx/K1); GX=op(1j*kx); GY=op(1j*ky); LG=op(K**(2*al))
    # cylinder: k=0 and k=1 parts
    def L(op,w):
        y,v=line(op,w,h); v=np.fft.fftshift(v); i=len(y)//2-ny//2; return v[i:i+ny][None,:]
    q=lambda xi:np.sqrt(lam**2+xi**2); ab=lambda xi:np.where(xi==0,1,np.abs(xi))
    U0=L(lambda xi:-1j*xi/ab(xi),w0); U1=L(lambda xi:-1j*xi/q(xi),w1); P1=L(lambda xi:1/q(xi),w1)
    d0=L(lambda xi:np.abs(xi)**(2*al),w0); d1=L(lambda xi:q(xi)**(2*al),w1); w0y=L(lambda xi:1j*xi,w0); w1y=L(lambda xi:1j*xi,w1)
    cV1=U0+et*c*U1; cV2=-lam*s*et*P1; cWx=-lam*s*et*w1(Y)[None,:]; cWy=w0y+et*c*w1y
    ea=np.abs(V1*GX+V2*GY-ch*(cV1*cWx+cV2*cWy)).max(); eb=np.abs(LG-ch*(d0+et*c*d1)).max()
    i,j=nx//2,ny//2; D0=(V1[i,j+1]-V1[i,j-1])/(2*h); D1=(V2[i+1,j]-V2[i-1,j])/(2*h)
    e0=(cV1[i,j+1]-cV1[i,j-1])/(2*h); e1=(cV2[i+1,j]-cV2[i-1,j])/(2*h)
    return ea,eb,abs(D0-e0)+abs(D1-e1),np.log(LL)
print('D, errors (a),(b),(c), and the same times D/log LL')
for D in (10,20,40,80):
    a,b,c,g=run(D); print(D,'%.2e %.2e %.2e | %.3f %.3f %.3f'%(a,b,c,a*D/g,b*D/g,c*D/g))
