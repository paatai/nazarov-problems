# Curated by Paata Ivanisvili
# (1) The kink psi_* of Proposition 2.1 on the torus with periods 2D, 2D2 (kink at x2=0, antikink at x2=D2), F with dead zone.
# (2) Lemma 3.1 with rho=1: J(h)=1/2<h,Lh>-int[Phi(psi+h)-Phi(psi)-F(psi)h] >= 0 for h odd in x1, supported in |x2|<X0
#     (so that the kinks cannot annihilate): value on random h and after descent.
import numpy as np, sys
def run(D,D2,n1,n2,seed=0,tests=12):
    x1=-D+2*D*np.arange(n1)/n1; x2=-D2+2*D2*np.arange(n2)/n2; X1,X2=np.meshgrid(x1,x2,indexing='ij'); dA=4*D*D2/(n1*n2)
    k1=np.pi/D*np.fft.fftfreq(n1,1/n1); k2=np.pi/D2*np.fft.fftfreq(n2,1/n2); K=np.sqrt(k1[:,None]**2+k2[None,:]**2); Ki=np.zeros_like(K); Ki[K>0]=1/K[K>0]
    L=lambda f:np.real(np.fft.ifft2(K*np.fft.fft2(f))); Li=lambda f:np.real(np.fft.ifft2(Ki*np.fft.fft2(f)))
    F=lambda s:np.sign(s)*np.minimum(1,np.maximum(np.abs(s)-1,0))
    def Phi(s):
        s=np.abs(s); return np.where(s<=1,0,np.where(s<=2,.5*(s-1)**2,s-1.5))
    S=np.sign(np.round(np.sin(np.pi*X1/D),12))*np.sign(np.round(np.sin(np.pi*X2/D2),12))
    psi=Li(S)
    r1=lambda f:np.roll(f[::-1,:],1,axis=0); r2=lambda f:np.roll(f[:,::-1],1,axis=1)
    sym=lambda f:.25*(f-r1(f)-r2(f)+r1(r2(f)))
    for it in range(20000):
        q=sym(Li(F(psi))); e=np.abs(q-psi).max(); psi=q
        if e<1e-12: break
    H=(X1>0)&(X1<D)&(np.abs(X2)<D2/2)
    d1=np.real(np.fft.ifft2(1j*k1[:,None]*np.fft.fft2(psi))); d2=np.real(np.fft.ifft2(1j*k2[None,:]*np.fft.fft2(psi)))
    d12=np.real(np.fft.ifft2(-k1[:,None]*k2[None,:]*np.fft.fft2(psi)))
    i0,j0=n1//2,n2//2
    Q=(X1>0)&(X1<D/2)&(X2>0)&(X2<D2/2)
    print('D=%g D2=%g grid %dx%d: iterations %d, max psi=%.3f, strain=%.3f, min d2psi on H=%.1e, min d1psi=%.1e, max speed %.2f'%(D,D2,n1,n2,it,psi.max(),d12[i0,j0],d2[H].min(),d1[Q].min(),np.hypot(d1,d2).max()))
    print('   phi_*(x2)=u2(0,x2) at x2=.5,1,2,4:',' '.join('%.2f'%np.interp(v,x2,d1[i0]) for v in (.5,1,2,4)),'  U0(x1) at .5,1,2,4:',' '.join('%.2f'%np.interp(v,x1,d2[:,j0]) for v in (.5,1,2,4)),'  Theta=1 for x1=x2>=%.2f'%min([x for x in x1 if x>0 and np.interp(x,x2,F(psi)[np.argmin(abs(x1-x))])>.999]+[99]))
    if tests==0: return
    rng=np.random.default_rng(seed); X0=.6*D2; mask=(np.abs(X2)<X0)
    J=lambda h: .5*np.sum(h*L(h))*dA-np.sum(Phi(psi+h)-Phi(psi)-F(psi)*h)*dA
    odd=lambda f:.5*(f-np.roll(f[::-1,:],1,axis=0))
    lo=1e9; res=[]
    for t in range(tests):
        kind=t%4
        if kind==0:   # smooth random field
            g=np.fft.fft2(rng.normal(size=psi.shape))*np.exp(-(K*rng.uniform(.3,3))**2); h=odd(np.real(np.fft.ifft2(g))); h*=rng.uniform(.5,12)/np.abs(h).max()
        elif kind==1: # shifted kink, x1-dependent shift
            sh=rng.uniform(-1,1)*D2/4*np.cos(np.pi*X1/D*rng.integers(0,3)); f=np.empty_like(psi)
            for i in range(n1): f[i]=np.interp(x2+sh[i,0],np.r_[x2,x2+2*D2,x2-2*D2][np.argsort(np.r_[x2,x2+2*D2,x2-2*D2])],np.r_[psi[i],psi[i],psi[i]][np.argsort(np.r_[x2,x2+2*D2,x2-2*D2])])
            h=odd(f)-psi
        elif kind==2: # flip a block to the opposite shear state
            c=rng.uniform(-.3,.3)*D2; w=rng.uniform(.5,D2/4); h=-2*psi*np.exp(-((X2-c)/w)**8)
        else: h=-psi*np.exp(-((X2-rng.uniform(-3,3))/rng.uniform(1,5))**2)*rng.uniform(.3,1)
        h=h*np.where(mask,1,0)*np.clip((X0-np.abs(X2)),0,1); J0=J(h); 
        for it in range(400):   # preconditioned descent with h supported in |x2|<X0
            g=L(h)-F(psi+h)+F(psi); s=.7*np.real(np.fft.ifft2(np.fft.fft2(g*mask)/(K+.5))); h=(h-odd(s))*mask
        J1=J(h); res.append((J0,J1)); lo=min(lo,J0,J1)
    print('   J(h) at start / after descent:',' '.join('%.2f/%.1e'%r for r in res)); print('   minimum of J found: %.2e (cell area element %.1e)'%(lo,dA))
import sys
if len(sys.argv)>1:
    a=[int(v) for v in sys.argv[1:6]]; run(*a[:4],tests=a[4])
