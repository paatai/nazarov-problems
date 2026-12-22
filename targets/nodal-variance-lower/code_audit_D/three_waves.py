# Curated by Paata Ivanisvili
# Side remark of the audit: spectral measure with six equal atoms at the angles k*60 degrees (three plane waves with independent Rayleigh amplitudes).
# exact criterion for contractible nodal loops of F = r1 cos s + r3 cos t + r2 cos(s+t+psi): F=0 iff |rho(t)| cos(s+alpha(t)) = -r3 cos t, rho = r1 + r2 e^{i(t+psi)}.
# h(t) = |rho|^2 - r3^2 cos^2 t. Every maximal interval of {h>0} (if not the whole circle) carries one loop; it is contractible iff cos t has the same sign at both ends.
import numpy as np
rng=np.random.default_rng(3); T=720; t=np.arange(T)*2*np.pi/T; ct=np.cos(t); tot=0; tot2=0; n=0
for b in range(40):
    m=25000; r=np.sqrt(-2*np.log(rng.random((m,3)))); psi=rng.random(m)*2*np.pi
    h=r[:,0:1]**2+r[:,1:2]**2+2*r[:,0:1]*r[:,1:2]*np.cos(t+psi[:,None])-r[:,2:3]**2*ct**2 > 0
    up=(~h)&np.roll(h,-1,1); dn=h&~np.roll(h,-1,1)          # interval begins after 'up', ends at 'dn'
    c=np.zeros(m)
    idx=np.where(up.any(1))[0]
    for i in idx:
        a=np.where(up[i])[0]; d=np.where(dn[i])[0]
        for q in a:
            e=d[d>q]; e=e[0] if len(e) else d[0]
            c[i]+= (ct[q]>0)==(ct[e]>0)
    tot+=c.sum(); tot2+=(c**2).sum(); n+=m
p=tot/n; se=np.sqrt((tot2/n-p*p)/n); k=np.sin(np.pi/3)/np.pi
print(f"contractible loops per cell P = {p:.5f} +- {se:.5f}; 4 pi nu(6 equal atoms) = {k*p:.5f} +- {k*se:.5f}")
