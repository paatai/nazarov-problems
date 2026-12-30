# Curated by Paata Ivanisvili
# Steady flow of Section 3 on a long cylinder (periods 2D, 2D2, antiperiodic pair of kinks) and test of Lemma 4.1 with weight 1
# for perturbations h supported near one kink: J(h) >= 0 is claimed (up to the exponentially small effect of the other kink).
import numpy as np
from numpy.fft import rfft2,irfft2,fftfreq,rfftfreq
rng=np.random.default_rng(3)
D,D2,dx=20.,100.,.25; n1,n2=int(2*D/dx),int(2*D2/dx)
x1=(np.arange(n1)+.5)*dx-D; x2=(np.arange(n2)+.5)*dx-D2; X1,X2=np.meshgrid(x1,x2,indexing='ij')
k1=2*np.pi*fftfreq(n1,dx)[:,None]; k2=2*np.pi*rfftfreq(n2,dx)[None,:]; K=np.hypot(k1,k2); Ki=np.where(K>0,1/np.where(K>0,K,1),0)
L=lambda f: irfft2(K*rfft2(f),s=f.shape); Li=lambda f: irfft2(Ki*rfft2(f),s=f.shape)
F=lambda s: np.sign(s)*np.minimum(1,np.maximum(np.abs(s)-1,0)); Phi=lambda s: np.where(np.abs(s)<=1,0,np.where(np.abs(s)<=2,.5*(np.abs(s)-1)**2,.5+np.abs(s)-2))
S=np.sign(X1)*np.where(np.abs(X2)<D2,np.sign(X2),0)
psi=Li(S)
for it in range(4000):
    new=Li(F(psi)); new=.5*(new-new[::-1,:]); new=.5*(new-new[:,::-1]); dlt=np.abs(new-psi).max(); mono=(np.sign(X1)*np.sign(X2)*(psi-new)).min(); psi=new
    if it<3: print('iteration',it,'min of psi_n-psi_{n+1} on Q: %.2e'%mono)
    if dlt<1e-12: break
print('iterations',it,'residual %.1e'%dlt,'max psi/D %.3f'%(psi.max()/D))
i0=n1//2; j0=n2//2
sig=psi[i0,j0]/(dx/2)**2; print('sigma = d1 d2 psi(0) ~ %.3f'%sig,'; Theta_*=1 region starts at (diagonal) x =',x1[i0+np.argmax(np.diag(psi[i0:,j0:j0+n1//2])>=2)])
q=psi[i0:i0+n1//4,j0:j0+n2//4]; print('monotone in x1, x2 on (0,D/2)x(0,D2/2): %.1e %.1e'%(np.diff(q,axis=0).min(),np.diff(q,axis=1).min()))
c=(q/np.minimum(1,X1[i0:i0+n1//4,j0:j0+n2//4])/np.minimum(1,X2[i0:i0+n1//4,j0:j0+n2//4])).min(); print('min psi/(min(1,x1)min(1,x2)) = %.3f'%c)
w=dx*dx; J=lambda h: w*np.sum(.5*h*L(h)-(Phi(psi+h)-Phi(psi)-F(psi)*h)); gJ=lambda h: L(h)-(F(psi+h)-F(psi))
odd=lambda h: .5*(h-h[::-1,:]); cut=np.clip((60-np.abs(X2))/10,0,1); vals=[]
for tr in range(36):
    amp=10**rng.uniform(-1,1.3); f=rng.normal(size=psi.shape); s=10**rng.uniform(-.3,1); f=irfft2(rfft2(f)*np.exp(-(K*s)**2/2),s=f.shape); h=odd(f/np.abs(f).max()*amp)*cut
    if tr%3==0: sh=rng.uniform(-25,25); h=(irfft2(rfft2(psi)*np.exp(1j*k2*sh),s=psi.shape)-psi)*cut+.1*h     # near a translate of the kink
    v0=J(h)
    for k in range(500): h=h-.05*odd(gJ(h))*(np.abs(X2)<60)
    vals.append((J(h),v0))
v=np.array(vals); print('J: min at start %.3f, min after descent %.4f (36 starts); number negative below -1e-3:'%(v[:,1].min(),v[:,0].min()),(v<-1e-3).sum())

# second test: the leaves (4.2) and the energy of translates
for sh in (.5,2,8,30):
    h=(irfft2(rfft2(psi)*np.exp(1j*k2*sh),s=psi.shape)-psi)*cut; print('translate by',sh,': J = %.4f'%J(h))
# strain on the axes, signs used in Lemma 7.2
u1x=-irfft2(1j*k1*1j*k2*rfft2(psi),s=psi.shape); print('max of d1 u1 on |x1|<dx: %.4f, on |x2|<dx, |x1|<D/2: %.4f'%(u1x[i0].max() if False else u1x[i0,np.abs(x2)<D2/2].max(),u1x[np.abs(x1)<D/2,j0].max()))
