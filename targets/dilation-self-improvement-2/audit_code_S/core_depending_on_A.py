# Curated by Paata Ivanisvili
# Example with a core that depends on A, in the plane (delta' = delta).
# K = {|x|<=1, angle <= th0}; v = unit vector inside the cone; K' = {h nu + z v : h in U, z < top(h)}, top(h) = sqrt(u^2-h^2)+l, density exp(kappa z).
# Claim: K' \ A_0' = {G <= l} and (A_0')_delta' = {G >= l/delta'}, G = top(h)-z.
import numpy as np
rng=np.random.default_rng(5)
de,s=.4,.3; u=1-de+de*s; th0=1.2; l=.15; dp=de
a=.35; v=np.array([np.cos(a),np.sin(a)]); nu=np.array([np.sin(a),-np.cos(a)]); U=(-.15,.25)
top=lambda h:np.sqrt(u*u-h*h)+l
def pt(h,z): return np.asarray(h)[...,None]*nu+np.asarray(z)[...,None]*v
def comp(X):  # K\A_0
    r=np.hypot(X[...,0],X[...,1]); return (r<=1)&(X[...,0]>=r*np.cos(th0))&(r>=u)
bad=0
for h in np.linspace(*U,81):
    z=np.linspace(-3,top(h)-1e-9,30001); B=comp(pt(np.full_like(z,h),z)); bad+=int(np.any(B!=(z>=top(h)-l)))
print('u = %.3f, lines on which K\'\\A_0\' differs from {G<=l}: %d of 81'%(u,bad))
M=6001; t=(np.arange(M)+.5)/M
def frac(p,q): return comp(p+t[:,None]*(q-p)).mean()
w1=0.; w2=1.; far=0
for _ in range(6000):
    h=rng.uniform(*U); g=l/dp*(1+rng.exponential(.7)); p=pt(h,top(h)-g); h2=rng.uniform(*U); q=pt(h2,top(h2)-(rng.exponential(.1) if rng.random()<.7 else rng.exponential(1.))-1e-6); w1=max(w1,frac(p,q))
for _ in range(500):
    h=rng.uniform(*U); g=l/dp*rng.uniform(.4,.985); w2=min(w2,frac(pt(h,top(h)-g),pt(h,top(h)-1e-9)))
print('core points G>=l/d\': largest share of the complement on 6000 segments = %.4f (limit %.2f)'%(w1,dp))
print('points G<l/d\': share on the vertical segment >= %.4f (limit %.2f)'%(w2,dp))
h=np.linspace(*U,9); z=top(h)-l/dp; r=np.hypot(*pt(h,z).T); print('radius of the lower points of the core (s = %.2f):'%s,np.round(r,3))
kap=3.
print('mu(A)=%.6f, mu(core)^delta=%.6f'%(np.exp(-kap*l),np.exp(-kap*l/dp)**dp))
