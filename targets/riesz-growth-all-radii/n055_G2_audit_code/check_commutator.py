# Curated by Paata Ivanisvili
# Lemma 14.2 of constructor_G2.md on a torus, k = 2: quotient |B(u,v)| / right side for u << v,
# and the trivial bound g(u)^2 g(v) for comparison (the gain is (u/v)^{1/2}).
import numpy as np
N=1024; k=np.fft.fftfreq(N,1.0/N); KX,KY=np.meshgrid(k,k,indexing='ij'); A=np.sqrt(KX**2+KY**2); A0=A.copy(); A0[0,0]=1
KK=[KX,KY]; dx=(2*np.pi/N)**2
ift=lambda h: np.real(np.fft.ifft2(h))
n3=lambda F: (np.sum(sum(f*f for f in F)**1.5)*dx)**(1/3)
rng=np.random.default_rng(3)
def density(kind):
    x=np.arange(N)*2*np.pi/N; X,Y=np.meshgrid(x,x,indexing='ij')
    if kind=='random phases':       # nonnegative, all scales with n_xi ~ 1/|xi|
        h=np.fft.fft2(rng.normal(size=(N,N)))*np.where(A>0,1/A0,0); f=ift(h); return f-f.min()
    if kind=='cascade':
        f=np.ones_like(X)
        for j in range(0,8): f=f*(1+0.8*np.cos(2**j*X+rng.uniform(0,6))*np.cos(2**j*Y+rng.uniform(0,6)))
        return f
    if kind=='points':
        f=np.zeros_like(X); idx=rng.integers(0,N,(400,2)); w=rng.pareto(1.5,400)+.1
        for (i,j),a in zip(idx,w): f[i,j]+=a
        return f
for kind in ['random phases','cascade','points']:
    q=np.fft.fft2(density(kind))
    g=lambda s: n3([ift(1j*K*np.exp(-s*A**2)*q) for K in KK])
    b=lambda s: s**.5*g(s)
    print(kind)
    for v in [0.05,0.01]:
        Xj=[ift(1j*K*np.exp(-v*A**2)*q) for K in KK]
        for r in [1,1/4,1/16,1/64,1/256]:
            u=v*r; e=np.exp(-u*A**2)*q
            if u<2e-5: continue
            B=sum(np.sum(ift(1j*KK[i]*e)*ift(1j*KK[i]*1j*KK[j]/A0*e)*Xj[j])*dx for i in range(2) for j in range(2))
            ys=np.exp(np.linspace(np.log(u/2),np.log(v),25)); integral=np.trapz([b(y) for y in ys],np.log(ys))
            rhs=(u**-.5*b(u)+v**-.5*b(v/2))/v*b(v/2)*(b(v/2)+integral)
            print('  v=%.3g u/v=%.4g |B|/right side=%.3g   |B|/(g(u)^2 g(v))=%.3g'%(v,r,abs(B)/rhs,abs(B)/(g(u)**2*g(v))))
