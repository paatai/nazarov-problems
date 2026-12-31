# Curated by Paata Ivanisvili
# pointwise inequalities behind 5.4 and 5.5 (partition refined, theta=0), random parameters incl. extreme ones
import numpy as np
rng=np.random.default_rng(9); n=4000000
M=10**rng.uniform(-2,2,n); g=10**rng.uniform(-3,3,n); wa=np.inf; wb=np.inf
# (a): sigma_j<=r d_j, sigma_j<=M, X_j>=d_j, e>=0, 0<=T<=sigma_j ; claim T<= r*gam+ r*min(e,s)
r=10**rng.uniform(-3,3,n); sj=M*rng.uniform(0,1,n)**rng.integers(1,4,n); dj=sj/r*(1+rng.exponential(1,n)*(rng.random(n)<.7)); Xj=dj*(1+rng.exponential(1,n)*(rng.random(n)<.7)); e=10**rng.uniform(-4,4,n)*(rng.random(n)<.9); T=sj*np.where(rng.random(n)<.6,1,rng.uniform(0,1,n))
gam=np.maximum(np.minimum(dj,Xj-e),-M); s=(1+r)*M/r; v=(r*gam+r*np.minimum(e,s)-T)/M; print('(a) min of (right-left)/M:',v.min())
# (b)
c=np.minimum(10**rng.uniform(-3,2,n),M/g); big=rng.random(n)<.5
dj=np.where(big,g*(1+rng.exponential(1,n)*(rng.random(n)<.7)),g*10**rng.uniform(-3,1,n)); cap=np.where(big,M,np.minimum(M,c*np.minimum(dj,g))); sj=cap*np.where(rng.random(n)<.6,1,rng.uniform(0,1,n)); Xj=dj*(1+rng.exponential(1,n)*(rng.random(n)<.7)); T=sj*np.where(rng.random(n)<.6,1,rng.uniform(0,1,n))
gam=np.maximum(np.minimum(dj,Xj-e),-M); N=c+np.log((g+M)/(g+c*g)); mass=np.where(T>0,c+np.where(T>c*g,np.log((g+np.maximum(T,c*g))/(g+c*g)),0),0); mom=np.where(T>c*g,(T-c*g)-g*np.log((g+np.maximum(T,c*g))/(g+c*g)),0)
v=(mom+mass*gam+N*np.minimum(e,M+g)-T)/M; print('(b) min of (right-left)/M:',v.min())
