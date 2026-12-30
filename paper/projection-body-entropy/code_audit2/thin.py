# Curated by Paata Ivanisvili
# Thin limit (heights h -> 0) of Delta(N) for d=3: equatorial atoms at e2 (weight 1) and e1 +- delta e2 (weights 1/2), Gaussian heights,
# Gaussian law psi near e3. Delta = 1/3[H(eta)-H(psi)] + 2/3 sum nu^(phi)[H(psi^phi)-H(chi_phi)].  Minimise Delta/delta over all shapes.
import numpy as np
from scipy.optimize import minimize
gx,gw=np.polynomial.hermite_e.hermegauss(100); gw=gw/gw.sum(); GX=np.stack(np.meshgrid(gx,gx,indexing='ij'),-1).reshape(-1,2); GW=np.outer(gw,gw).reshape(-1)
def G1(v): return 0.5*np.log(2*np.pi*np.e*v)
def Delta(par,d):
    if np.max(np.abs(par))>12: return 1e3+np.max(np.abs(par))
    sg=np.exp(par[:3]); a,b=np.exp(par[3:5]); r=np.tanh(par[5])
    om=np.array([[0,1.],[1,d],[1,-d]]); om/=np.linalg.norm(om,axis=1,keepdims=True); w=np.array([1,.5,.5])
    pairs=[(0,1),(0,2),(1,2)]; det=lambda i,j:om[i][0]*om[j][1]-om[i][1]*om[j][0]
    q=np.array([w[i]*w[j]*abs(det(i,j)) for i,j in pairs]); q/=q.sum()
    nu=np.zeros(3)
    for (i,j),x in zip(pairs,q): nu[i]+=x/2;nu[j]+=x/2
    # H(eta), eta = mixture; density of component (i,j) at y: |det| phi(y.om_i/s_i) phi(y.om_j/s_j)/(s_i s_j)
    H=0
    for (i,j),p in zip(pairs,q):
        V=GX*np.array([sg[i],sg[j]]); Y=V @ np.linalg.inv(np.array([om[i],om[j]])).T
        lp=np.stack([np.log(qq)+np.log(abs(det(k,l)))-np.log(2*np.pi*sg[k]*sg[l])-0.5*((Y @ om[k]/sg[k])**2+(Y @ om[l]/sg[l])**2) for (k,l),qq in zip(pairs,q)])
        m=lp.max(0); H-=p*(GW*(m+np.log(np.exp(lp-m).sum(0)))).sum()
    A=(H-(np.log(2*np.pi*np.e*a*b)+0.5*np.log(1-r*r)))/3
    for i in range(3):
        n=(-om[i][1],om[i][0]); v=(n[0]*a)**2+2*r*a*b*n[0]*n[1]+(n[1]*b)**2
        A+=2/3*nu[i]*(G1(v)-G1(sg[i]**2))
    return A
rng=np.random.default_rng(2)
for d in (0.1,0.03,0.01,0.003,0.001):
    best=(9e9,None)
    for t in range(14):
        x0=np.concatenate([rng.normal(size=2)+np.log(d)*rng.uniform(0,1.6)*np.ones(2),rng.normal(size=2)*2,[rng.normal()]])
        r=minimize(lambda p:Delta(np.concatenate([[0],p]),d)/d,x0,method='Nelder-Mead',options=dict(maxiter=700,xatol=1e-3,fatol=1e-5))
        if r.fun<best[0]: best=(r.fun,r.x)
    print('delta %.3f  min Delta/delta = %.4f   log-parameters'%(d,best[0]),np.round(best[1],2),flush=True)
