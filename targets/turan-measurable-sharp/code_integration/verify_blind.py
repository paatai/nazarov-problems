# Curated by Paata Ivanisvili
# integrator's check of the blind proof: (a) Lemma 3 (one factor, cut coordinate) with the chi of the proof, all hL<=2pi; (b) Lemma 4 (circle);
# (c) the logarithmic mean inequality in cyclic order with the density 1/(pi sqrt(v(beta-v))) at v = position of t in E; (d) the claim m(r)<=2Lr/r0 for the 2e theorem
import numpy as np
rng=np.random.default_rng(12)
bad=0; mn=9
for k in range(120000):
    L=1.0; h=2*np.pi*rng.choice([1.0,rng.random(),1-10**rng.uniform(-8,-1)]); t0=rng.choice([0,1,rng.random()]); r=rng.choice([1,1,abs(rng.normal())]); phi=h*(rng.random()*1.4-.2) if rng.random()<.7 else rng.random()*2*np.pi
    S=lambda t: np.abs(np.sin((h*t-phi)/2)); f=lambda t: np.sqrt((1-r)**2+4*r*S(t)**2)
    if f(t0)<1e-9: continue
    t=np.concatenate([np.linspace(0,1,301),[t0+1e-7,t0-1e-7]]); t=t[(t>=0)&(t<=1)&(abs(t-t0)>1e-12)]; c=np.where(t>t0,t-t0,t-t0+1)
    zs=[x for j in range(-3,4) for x in [(phi+2*np.pi*j)/h] if -1e-15<=x<=1+1e-15]; zs=[x for x in zs if abs(x-t0)>1e-12]
    if S(t0)<1e-12: chi=0
    elif zs: x=min(zs,key=lambda x:abs(x-.5)); chi=x-t0 if x>t0 else x-t0+1
    else: chi=1-t0
    m=np.min(f(t)-f(t0)*np.abs(c-chi)); mn=min(mn,m); bad+=m<-1e-9
print('(a) violations',bad,'min',mn)
bad=0; mn=9
for k in range(40000):
    q=rng.integers(1,5); p=np.sort(rng.random(2*q))*2*np.pi; iv=[(p[2*i],p[2*i+1]) for i in range(q)]; u=lambda t: sum(np.clip(t-a,0,b-a) for a,b in iv); phi=rng.random()*2*np.pi; r=rng.choice([1,abs(rng.normal())]); z=r*np.exp(1j*phi)
    t=np.linspace(1e-6,2*np.pi-1e-6,400); m=np.min(abs(np.exp(1j*t)-z)-abs(1-z)*np.sin(abs(u(t)-u(phi))/2)); mn=min(mn,m); bad+=m<-1e-9
print('(b) violations',bad,'min',mn)
G=20000; mn=9
for k in range(3000):
    N=int(rng.integers(1,6)); q=int(rng.integers(1,5)); p=np.sort(rng.random(2*q)); s=(np.arange(G)+.5)/G; hs=2*np.pi*rng.random(N)**.3; hs[rng.random(N)<.3]=2*np.pi; z=rng.random(N)*1.2-.1; im=np.where(rng.random(N)<.6,0,rng.normal(size=N)*.1)
    if k%4==0: N=1; hs=np.array([2*np.pi]); z=np.array([0.0]); im=np.array([0.0]); d=rng.random(); p=np.array([0,d/2,1-d/2,1]); q=2
    lg=lambda t: sum(.5*np.log(np.sin(a*(t-b)/2)**2+np.sinh(a*c/2)**2+1e-300) for a,b,c in zip(hs,z,im)); grid=np.linspace(0,1,4001); v=lg(grid); t0=grid[np.argmax(v)]; M=v.max()
    iv=[(p[2*i],p[2*i+1]) for i in range(q)]; pieces=[(max(a,t0),b) for a,b in iv if b>t0]+[(a,min(b,t0)) for a,b in iv if a<t0]; beta=sum(b-a for a,b in pieces)
    w=beta*np.sin(np.pi*s/2)**2; pos=np.empty(G); acc=0
    for a,b in pieces: sel=(w>=acc)&(w<acc+b-a+1e-15); pos[sel]=a+w[sel]-acc; acc+=b-a
    I=np.mean(lg(pos)); mn=min(mn,N*np.log(4/beta)+I-M)
print('(c) min of N log(4|I|/|E|)+int log|p| dmu - log sup =',mn)
mn=9
for k in range(4000):
    h=10**rng.uniform(-1,2.3); d=2*np.pi/h; z0=rng.random()*d; t0=rng.random(); dist=lambda t: np.abs((t-z0+d/2)%d-d/2); r0=dist(t0)
    if r0<1e-6: continue
    t=(np.arange(200000)+.5)/200000; D=dist(t)
    for r in r0*np.array([.02,.1,.3,.7,1]): mn=min(mn,2*r/r0-np.mean(D<r)+2e-5)
print('(d) min of 2r/r0-m(r) (grid 5e-6):',mn)
