# floating-point test of Lemma 9.4 for random origin-symmetric polygons
import numpy as np
rng=np.random.default_rng(1)
n=20000; th=2*np.pi*(np.arange(n)+.5)/n; d=2*np.pi/n
E=np.stack([np.cos(th),np.sin(th)]); Ep=np.stack([-np.sin(th),np.cos(th)])
worst=-9; cnt=0
for trial in range(1500):
    m=rng.integers(2,12); k=rng.uniform(.6,1.6); P=rng.normal(size=(m,2))*np.array([1,k])
    if rng.random()<.6: P/=np.linalg.norm(P,axis=1)[:,None]**rng.uniform(.5,1)
    P=np.vstack([P,-P]); S=P@E; i=S.argmax(0); h=S.max(0); hp=(P[i]*Ep.T).sum(1)
    per=h.sum()*d; h=h*2*np.pi/per; hp=hp*2*np.pi/per
    if h.min()<.57: continue
    cnt+=1
    A=((hp/h)**2).sum()*d; pol=(np.sqrt(h*h+hp*hp)/h**2).sum()*d
    worst=max(worst,(pol-2*np.pi)/A)
print(cnt,'polygons with h>=0.57; largest quotient (per(M°)-2pi)/int (h\'/h)^2 =',worst)
