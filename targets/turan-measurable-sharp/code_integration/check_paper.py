# Curated by Paata Ivanisvili
# integrator's checks of statements of paper/turan-measurable-progressions, version 1.1, exactly as printed (numpy, one core, N <= 4):
# (1) Theorem 1.3(a), logarithmic form of Theorem Q: N log(4|I|/|E|) + int log|p| dmu - log max|p| >= 0, mu = arcsine laws of E_-, E_+ with weights |E_-|/|E|, |E_+|/|E|; arbitrary real h_k
# (2) Remark 7.1, cyclic order, |h_k| <= 2 pi/|I|;  (3) Proposition 1.4 (geometric mean, 2e);  (4) (4.3): max_R|p| <= (1/2)(2d/beta_1)^N sup_E|p| for |I|>d
import numpy as np
rng=np.random.default_rng(2026); G=4000; s=(np.arange(G)+.5)/G; q=np.sin(np.pi*s/2)**2
def lgp(t,h,z,im): return sum(.5*np.log(np.sin(a*(t-b)/2)**2+np.sinh(a*c/2)**2+1e-300) for a,b,c in zip(h,z,im))
def arcs(pieces):                      # quadrature nodes of the arcsine law of a union of intervals listed in order
    b=sum(y-x for x,y in pieces); w=q*b; pos=np.empty(G); acc=0
    for x,y in pieces: sel=(w>=acc)&(w<=acc+y-x); pos[sel]=x+w[sel]-acc; acc+=y-x
    return pos,b
m=[9.,9.,9.,9.]
for k in range(6000):
    N=int(rng.integers(1,5)); r=int(rng.integers(1,5)); p=np.sort(rng.random(2*r)); 
    if k%6==0: d=rng.random(); p=np.array([0,d/2,1-d/2,1.0]); r=2
    iv=[(p[2*i],p[2*i+1]) for i in range(r) if p[2*i+1]-p[2*i]>1e-4]
    if not iv: continue
    h=2*np.pi*10**rng.uniform(-1.3,1.2,N); z=rng.random(N)*1.4-.2; im=np.where(rng.random(N)<.6,0,rng.normal(size=N)*.05); g=np.linspace(0,1,6001); v=lgp(g,h,z,im); t0=g[np.argmax(v)]; M=v.max(); be=sum(y-x for x,y in iv)
    A=[(x,min(y,t0)) for x,y in iv if x<t0]; B=[(max(x,t0),y) for x,y in iv if y>t0]; tot=0
    for P in (A,B):
        if P: pos,b=arcs(P); tot+=b/be*np.mean(lgp(pos,h,z,im))
    m[0]=min(m[0],(N*np.log(4/be)+tot-M)/N)
    pos=np.concatenate([x+(y-x)*(np.arange(400)+.5)/400 for x,y in iv]); w=np.concatenate([np.full(400,(y-x)/400) for x,y in iv]); m[2]=min(m[2],(N*np.log(2*np.e/be)+np.sum(w*lgp(pos,h,z,im))/be-M)/N)
    h2=2*np.pi*rng.random(N)**.3
    if k%6==0: h2[:]=2*np.pi; z=np.zeros(N); im=np.zeros(N)
    v=lgp(g,h2,z,im); t0=g[np.argmax(v)]; M=v.max(); pos,b=arcs([(max(x,t0),y) for x,y in iv if y>t0]+[(x,min(y,t0)) for x,y in iv if x<t0]); m[1]=min(m[1],(N*np.log(4/be)+np.mean(lgp(pos,h2,z,im))-M)/N)
    d=rng.uniform(.05,.999); H=2*np.pi/d; hh=np.full(N,H); gg=np.linspace(0,d,3001); M=lgp(gg,hh,z,im).max(); K=int(np.ceil(1/d)); b1=min(be/K,d/2); sE=lgp(np.concatenate([np.linspace(x,y,1500) for x,y in iv]),hh,z,im).max(); m[3]=min(m[3],(np.log(.5)+N*np.log(2*d/b1)+sE-M)/N)
print('min slack per factor (1),(2),(3),(4):',[round(float(x),5) for x in m])
