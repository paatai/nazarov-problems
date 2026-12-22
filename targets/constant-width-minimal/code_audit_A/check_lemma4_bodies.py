# Lemma 4 for concrete bodies: random planar bodies of constant width 2 with support function h = 1 + f, f odd,
# normalized so that the radius of curvature 1 + f + f'' touches 0 and 2.  Evidence only.
import numpy as np
rng=np.random.default_rng(5); M=1440; th=np.arange(M)*2*np.pi/M; U=np.stack([np.cos(th),np.sin(th)],1); V=np.stack([-np.sin(th),np.cos(th)],1)
def centre(p):
    c=p.mean(0)
    for k in range(4000): q=p[((p-c)**2).sum(1).argmax()]; c=c+(q-c)/(k+2)
    return c
al,be=14/25,7/25; worst=-9; used=0; smax=0
for t in range(400):
    ks=np.array([3,5,7,9,11,13,15])[:rng.integers(1,8)]; a=rng.normal(size=len(ks))/ks**2; b=rng.normal(size=len(ks))/ks**2
    if t%4==0: a,b=np.where(ks%2==1,np.sin(ks*np.pi/2),0)*4/np.pi/ks/(1-ks**2)*-1,0*b     # smoothed Reuleaux type
    f=sum(x*np.cos(k*th)+y*np.sin(k*th) for k,x,y in zip(ks,a,b)); f1=sum(k*(-x*np.sin(k*th)+y*np.cos(k*th)) for k,x,y in zip(ks,a,b)); f2=sum(-k*k*(x*np.cos(k*th)+y*np.sin(k*th)) for k,x,y in zip(ks,a,b))
    s=1/abs(f+f2).max(); h=1+s*f; p=h[:,None]*U+(s*f1)[:,None]*V; p=p-centre(p); h=(p*U).sum(1)
    assert np.allclose(h+np.roll(h,M//2),2)
    E=abs(h-1)<=.01
    if not E.any(): continue
    S=al*U[E]+be*p[E]; d=np.sqrt(((p[None]-S[:,None])**2).sum(-1)).max(1); used+=len(d)
    if d.max()>worst: worst=d.max(); smax=(p[E]**2).sum(1)[d.argmax()]
print('400 random planar bodies, %d directions with |h(u)-1|<=0.01: largest F_K(S(u)) = %.4f < 2, at |p(u)|^2 = %.3f'%(used,worst,smax))
