# Curated by Paata Ivanisvili
"""Check of Lemma A (Section 7B) for random discrete measures in R^3: P(t)-P(2t) <= 2 int q_t dnu, the linear terms are <= 0,
and q_t(0) = int int k_t dT dT + (linear terms) with T = nu - c H^2_L (plane integral by a fine grid)."""
import numpy as np
rng=np.random.default_rng(0)
def chi(v2,t): return np.exp(-v2/4/t)/(4*np.pi*t)
def test():
    n=rng.integers(3,40); X=rng.normal(size=(n,3))*np.array([1,1,rng.uniform(0,1)]); w=rng.exponential(size=n); t=np.exp(rng.uniform(-2,2))
    D2=((X[:,None]-X[None])**2).sum(-1)
    Xt=chi(D2,t)@w; X2=chi(D2,2*t)@w
    P1=(w*Xt**2).sum(); P2=(w*X2**2).sum()
    q=chi(D2,t)@(w*Xt)-Xt*X2     # q_t[x]
    a=2*(w*q).sum()-(P1-P2)
    # plane L through x: exact plane terms
    i=rng.integers(n); Y=X-X[i]; e=rng.normal(size=3); e/=np.linalg.norm(e); h2=(Y@e)**2; r2=(Y**2).sum(1)-h2; c=rng.exponential()
    lin=c*(w*chi(r2+h2,t)*(np.exp(-h2/4/t)-1)).sum()+c*(w*np.exp(-r2/8/t)/(8*np.pi*t)*(np.exp(-h2/4/t)-np.exp(-h2/8/t))).sum()
    # numerically verify  int k dT dT = q - lin  using a fine grid on the plane
    return a,lin,q[i],(Y,w,e,c,t)
res=[test() for _ in range(2000)]
print("min of 2 int q - (P(t)-P(2t)) :",min(r[0] for r in res)," max linear term:",max(r[1] for r in res))
# grid check of the identity for one sample
a,lin,qi,(Y,w,e,c,t)=res[5]
u=np.linalg.svd(e[None])[2][1:]; g=np.linspace(-14,14,281)*np.sqrt(t); h=g[1]-g[0]; G=np.array([x*u[0]+y*u[1] for x in g for y in g]); W=-c*h*h*np.ones(len(G))
Z=np.vstack([Y,G]); ww=np.concatenate([w,W]); r2=(Z**2).sum(1)
tot=0.0; f=ww*chi(r2,t); 
conv=np.zeros(len(Z))
for k in range(0,len(Z),2000):
    d=((Z[k:k+2000,None,:]-Y[None])**2).sum(-1); conv[k:k+2000]=chi(d,t)@w
# plane part of the convolution is explicit
hh=(Z@e)**2; conv-=c*np.exp(-hh/4/t)
tot=(f*conv).sum()-f.sum()*((ww*chi(r2,2*t)).sum())
print("int k dT dT = %.8g ; q - linear terms = %.8g"%(tot,qi-lin))
