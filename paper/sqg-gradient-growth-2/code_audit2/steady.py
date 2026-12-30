# Curated by Paata Ivanisvili
# N165 paper audit 2: the steady flow of Section 3 on the torus (2D) x (2 D2), D2 = 3 D, by the monotone iteration psi -> Lambda^{-1} F(psi).
# Tests: Proposition 3.1 (a)-(c), Lemma 3.2 (limit), J(h) >= 0 (Lemma 4.1 without weight, h localized near the kink), inequality (dual).
import numpy as np, sys
D=float(sys.argv[1]); N1=int(sys.argv[2]); D2=3*D; N2=3*N1; dx=2*D/N1
x1=np.arange(N1)*dx; x2=(np.arange(N2)-N2//2)*dx
k1=np.fft.fftfreq(N1,1/N1)*np.pi/D; k2=np.fft.rfftfreq(N2,1/N2)*np.pi/D2; K=np.hypot(k1[:,None],k2[None,:]); Ki=np.where(K>0,1/np.maximum(K,1e-300),0.)
F=lambda s:np.sign(s)*np.minimum(1,np.maximum(np.abs(s)-1,0)); Phi=lambda s:np.where(np.abs(s)<1,0,np.where(np.abs(s)<2,.5*(np.abs(s)-1)**2,np.abs(s)-1.5))
Li=lambda f:np.fft.irfft2(np.fft.rfft2(f)*Ki,s=f.shape); La=lambda f:np.fft.irfft2(np.fft.rfft2(f)*K,s=f.shape); d=lambda f,j:np.fft.irfft2(np.fft.rfft2(f)*1j*(k1[:,None] if j==1 else k2[None,:]),s=f.shape)
S=np.sign(np.round(np.sin(np.pi*x1/D),12))[:,None]*np.sign(np.round(np.sin(np.pi*x2/D2),12))[None,:]
I1=(-np.arange(N1))%N1; I2=(-np.arange(N2))%N2     # reflections x1->-x1 and x2->-x2 (x2=0 has the index N2/2)
odd=lambda f:(f-f[I1]-f[:,I2]+f[I1][:,I2])/4    # rounding errors that are not odd would grow: outside this class the iteration is unstable
psi=odd(Li(S)); dec=0
for it in range(4000):
    new=odd(Li(F(psi))); q=(slice(1,N1//2),slice(N2//2+1,N2)); dec=max(dec,(new-psi)[q].max()); e=np.abs(new-psi).max(); psi=new
    if e<1e-11: break
i=lambda a:int(round(a/dx)); o=N2//2; H=slice(1,N1//2); print("D=%g dx=%.3f iterations %d, last step %.1e, largest increase on Q in the iteration %.1e, max psi %.3f"%(D,dx,it,e,dec,psi.max()))
p1,p2=d(psi,1),d(psi,2); phs=p1[0,o:]; U0=p2[:,o]; mid=slice(o-i(D2/2)+1,o+i(D2/2))
print("(a) min d2 psi on H, |x2|<D2/2: %.2e;  min d1 psi for 0<x1<D/2, 0<x2<D2/2: %.2e;  symmetry %.1e"%(p2[H][:,mid].min(),p1[1:i(D/2),o+1:o+i(D2/2)].min(),np.abs(psi[1:N1//2]-psi[1:N1//2][::-1]).max()))
big=psi>=2; A=min(a for a in np.arange(dx,D/2,dx) if big[i(a):N1//2-i(a)+1,o+i(a):o+i(D2/2)].all()); print("(b) psi>=2 on E with A = %.2f; psi/(min(1,x1)min(1,x2)) >= %.3f"%(A,(psi[1:i(D/2),o+1:o+i(D2/2)]/(np.minimum(1,x1[1:i(D/2)])[:,None]*np.minimum(1,x2[o+1:o+i(D2/2)])[None,:])).min()))
dphi=np.gradient(p1[0],dx); dU=np.gradient(U0,dx); print("(c) sigma=phi*'(0)=%.4f, min phi*' on [-1,1] %.4f, min phi*' on |x2|<D2/2 %.2e; min U0' on [0,1] %.4f, min U0' on (0,D/2) %.2e; max|grad psi| %.3f"%(dphi[o],dphi[o-i(1):o+i(1)+1].min(),dphi[mid].min(),dU[1:i(1)+1].min(),dU[1:i(D/2)-1].min(),max(np.abs(p1).max(),np.abs(p2).max())))
rng=np.random.default_rng(1); worst=9; X1,X2=np.meshgrid(x1,x2,indexing='ij'); Fp=F(psi); P0=Phi(psi)
def J(h): return (.5*h*La(h)-(Phi(psi+h)-P0-Fp*h)).sum()*dx*dx
for t in range(400):
    h=np.zeros_like(psi)
    for m in range(rng.integers(1,5)):
        a=rng.uniform(-1,1)*10**rng.uniform(-2,1.3); c1=rng.uniform(0,D); c2=rng.normal()*D/3; w1=10**rng.uniform(-.2,1.)*1.; w2=10**rng.uniform(-.2,1.2)
        for s in (-1,0,1,2): h+=a*(np.exp(-((X1-c1+2*D*(s-0))/w1)**2)-np.exp(-((X1+c1-2*D*s)/w1)**2))*np.exp(-((X2-c2)/w2)**2)
    v=J(h)/(np.abs(h).sum()*dx*dx); worst=min(worst,v)
sh=[J(np.where(np.abs(X2)<D,1,0)*0+ (np.roll(psi,-s,axis=1)-psi)*np.exp(-(X2/D)**8))/(dx*dx*np.abs(np.roll(psi,-s,axis=1)-psi).sum()) for s in (1,3,8,20)]
print("J(h)/int|h|: smallest over 400 random h %.3e; for cut-off translates by s*dx, s=1,3,8,20:"%worst,["%.2e"%v for v in sh])
th=rng.uniform(-1,1,10**6); s=rng.normal(size=10**6)*3; r=np.abs(th)+th**2/2+Phi(s)-th*s; print("(dual): min r-(th-F)^2/2 = %.1e, max r-(2+|s|)|th-F| = %.1e"%((r-.5*(th-F(s))**2).min(),(r-(2+np.abs(s))*np.abs(th-F(s))).max())); np.savez('/tmp/n165/psi_%g.npz'%D,psi=psi,D=D,dx=dx)
