import numpy as np
import skel
from skel import *
N=7; seed=99; it=2
rng=np.random.default_rng([seed,it]); A=random_config(N,rng)
# instrument: replicate critical_points internals once
best=None; bestd=-1
for _ in range(20):
    c=rng.standard_normal(3); c/=np.linalg.norm(c)
    d=np.min(np.linalg.norm(A-c,axis=1))
    if d>bestd: best,bestd=c,d
Qr=rot_to_north(best); B=A@Qr.T; a=to_plane(B)
print('|a|',np.round(np.abs(a),3))
p=np.poly(a); dp=np.polyder(p); zp=np.concatenate([dp,[0.0]]); Qp=np.trim_zeros(np.polysub(N*p,zp),'f'); P=dp
print('deg P',len(P)-1,'deg Q',len(Qp)-1)
n=N-1
Pc=np.conj(P)[::-1]; Qc=np.conj(Qp)[::-1]
powP=[np.array([1.0+0j])]; powQ=[np.array([1.0+0j])]
for k in range(n+1):
    powP.append(np.polymul(powP[-1],P)); powQ.append(np.polymul(powQ[-1],Qp))
S1=np.array([0j]); S2=np.array([0j])
for k in range(n+1):
    term=np.polymul(powP[k],powQ[n-k])
    if k<len(Pc): S1=np.polyadd(S1,Pc[k]*term)
    if k<len(Qc): S2=np.polyadd(S2,Qc[k]*term)
F=np.polysub(S1,np.polymul([1.0,0.0],S2))
print('deg F',len(F)-1, 'lead', abs(F[0]), 'max coef', np.abs(F).max())
roots=np.roots(F)
res=[]
for z in roots:
    R=np.polyval(P,z)/np.polyval(Qp,z)
    res.append(abs(R-np.conj(z)))
res=np.array(res)
print('sorted residuals', np.sort(res)[:20])
