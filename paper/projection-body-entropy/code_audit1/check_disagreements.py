# Curated by Paata Ivanisvili
# Points on which the two paper audits of projection-body-entropy differ. Evidence only, floating point.
import numpy as np, itertools
from scipy import integrate
# (1) Remark 3.2: limit of I(N) for uniform measures on small caps around the axes, d = 3.
#     In the limit E Lambda -> 0, so I(N) -> Ent(a_1) - Ent(X_1); the two coordinates of a_1/eps are independent copies of a marginal of the cap.
def H(p,a,b): return -integrate.quad(lambda x: p(x)*np.log(p(x)) if p(x)>0 else 0,a,b,limit=400)[0]
sq=2*H(lambda x:.5,-1,1)-np.log(4)
rd=2*H(lambda x:2/np.pi*np.sqrt(max(0,1-x*x)),-1,1)-np.log(np.pi)
print('square caps: limit of I(N) = %.6f;  round caps: %.6f, log(pi)-1 = %.6f'%(sq,rd,np.log(np.pi)-1))
# Monte Carlo at finite eps for round caps: a_1 = X_2 x X_3 in the chart at e_1, kernel-free check of independence and of the marginal
rng=np.random.default_rng(4); n=400000; e=1e-3
def disc(m): r=np.sqrt(rng.random(m)); t=2*np.pi*rng.random(m); return e*r*np.cos(t),e*r*np.sin(t)
u,v=disc(n); s,t=disc(n); X2=np.stack([u,np.ones(n),v],1); X3=np.stack([s,t,np.ones(n)],1); a=np.cross(X2,X3); x=a[:,1]/a[:,0]/e; y=a[:,2]/a[:,0]/e
h,ed=np.histogram(x,bins=20,range=(-1,1),density=True); c=(ed[1:]+ed[:-1])/2
print('  marginal of a_1/eps against the semicircle law: max deviation %.4f; correlation of squares %.4f; share outside the unit disc %.3f'%(np.abs(h-2/np.pi*np.sqrt(1-c**2)).max(),np.corrcoef(x**2,y**2)[0,1],np.mean(x*x+y*y>1)))
# (2) Proof of Corollary 1.4(b): can h_{Pi^2 K}(u) = 8|K| h_K(u) hold for some u if K is not a prism?  K = sum of four segments in general position.
v4=np.random.default_rng(5).normal(size=(4,3))
hK=lambda V,u: np.abs(V @ u).sum()
vol=lambda V: 8*sum(abs(np.linalg.det(V[list(t)])) for t in itertools.combinations(range(len(V)),3))
Pi=lambda V: np.array([4*np.cross(V[i],V[j]) for i,j in itertools.combinations(range(len(V)),2)])
P2=Pi(Pi(v4)); U=np.random.default_rng(6).normal(size=(4000,3)); r=np.array([hK(P2,u)/(hK(v4,u)*vol(v4)) for u in U])
print('smallest 3x3 minor of the four vectors: %.3f (general position)'%min(abs(np.linalg.det(v4[list(t)])) for t in itertools.combinations(range(4),3)))
print('ratio h_{Pi^2K}/(8|K|h_K): max-1 = %.1e, share of directions with ratio 1: %.3f, min %.4f'%(r.max()/8-1,np.mean(np.abs(r-8)<1e-9),r.min()/8))
