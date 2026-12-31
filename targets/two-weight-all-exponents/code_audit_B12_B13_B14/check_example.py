# Curated by Paata Ivanisvili
# n017 B14, issue K1, and remark R2 of the audit: Q0(u)=(u1-u2^2)^2+u2^6 (isolated zero, n=3, coordinates u at theta0=e3).
# (1) not of power type: size s^6 on the curve u1=s^2, u2=s, but s^4 on the line u1=0 (any sum of |L_j u|^m_j that is >= c s^4 on the line has a term |u2|^m, m<=4, and is >= c s^4 on the curve). (2) finite order on every line through 0.
# (3) G(z)=z3^4 (z1 z3-z2^2)^2+z3^2 z2^6+(z1^2+z2^2)^4 is homogeneous of degree 8, >=0, zero only at +-e3, comparable with Q0 near e3: hypothesis (H) of B12 for Omega=G on the sphere.
import numpy as np
rng=np.random.default_rng(1)
Q=lambda a,b:(a-b*b)**2+b**6
s=2.0**-np.arange(1,9)
print('(1) Q0 on the curve / s^6:',np.round(Q(s*s,s)/s**6,3),' Q0 on the line u1=0 / s^4:',np.round(Q(0,s)/s**4,3))
t=np.linspace(0,np.pi,2001); r=2.0**-14; print('(2) order on lines: max over directions of log Q0 / log r at r=2^-14: %.3f'%(np.log(Q(r*np.cos(t),r*np.sin(t)))/np.log(r)).max())
G=lambda z:z[...,2]**4*(z[...,0]*z[...,2]-z[...,1]**2)**2+z[...,2]**2*z[...,1]**6+(z[...,0]**2+z[...,1]**2)**4
z=rng.normal(size=(2000000,3)); z/=np.sqrt((z**2).sum(1))[:,None]; d=np.sqrt(z[:,0]**2+z[:,1]**2); print('(3) min of G on the sphere at distance >= .3 from +-e3: %.2e'%G(z[d>=.3]).min(), end='; ')
u=np.concatenate([rng.normal(size=(500000,2))*np.exp(-6*rng.random((500000,1))),np.stack([(lambda b:np.stack([b*b*(1+b*rng.normal(size=b.shape)),b]))(.4*np.exp(-6*rng.random(500000)))],0)[0].T]); u=u[(u**2).sum(1)<.16]; v=np.concatenate([u,np.ones((len(u),1))],1); q=G(v)/Q(u[:,0],u[:,1]); print('G/Q0 for |u|<.4 between %.3f and %.3f'%(q.min(),q.max()))
