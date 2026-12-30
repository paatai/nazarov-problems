# Curated by Paata Ivanisvili
# monotonicity of arg R_{k,max}(x) in real x : Im( p~_k'/p~_k - q'/q ) <= 0 ?  real T, real Lambda, finite m
import numpy as np, sys, time, mpmath as mp
sys.path.insert(0,'.'); from vform import Rk
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); st={}
while time.time()-t0<T0:
    m=int(rng.integers(2,8)); s=rng.uniform(.1,3.); S=s*m; k0=int(rng.integers(0,4))
    lam=[rng.random(m+1),np.concatenate([rng.random((m+1)//2)*.05,1-.05*rng.random(m+1-(m+1)//2)]),np.append(.05*rng.random(m),1.),np.append(1-.05*rng.random(m),0.)][k0]
    lam=np.sort(lam); lam=(lam-lam[0])/(lam[-1]-lam[0])*S
    for i in range(1,m+1):
        if lam[i]-lam[i-1]<1e-3: lam[i]=lam[i-1]+1e-3
    c=rng.random(); T=np.sort(np.clip(c+rng.choice([.02,.3,1.])*(rng.random(m)-.5),0,1))
    if rng.random()<.3: T=np.sort(np.where(rng.random(m)<.5,0,1)+.02*rng.random(m))
    for i in range(1,m):
        if T[i]-T[i-1]<2e-3: T[i]=T[i-1]+2e-3
    xs=np.linspace(-.0013,1.0217,15); h=1e-8; X=np.concatenate([xs,xs+h])
    o=Rk([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in X]); n=len(xs)
    d=np.array([[float(mp.im(mp.log(o[i+n][k]/o[i][k])))/h for k in range(m)] for i in range(n)])
    key=round(s*2)/2; a=st.setdefault(key,[0,0,-9,None]); a[0]+=1; a[1]+=int(d.max()>1e-6)
    if d.max()/S>a[2]: a[2]=d.max()/S; i=np.unravel_index(np.argmax(d),d.shape); a[3]=(m,round(float(xs[i[0]]),3),int(i[1]),np.round(T,3).tolist(),np.round(lam,2).tolist())
for k in sorted(st): print(k,'cases',st[k][0],'violations',st[k][1],'max d arg/S %.4f'%st[k][2],st[k][3])
