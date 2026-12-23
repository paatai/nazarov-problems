"""Theorem 6(c): number of admissible lattice points v_k = pi*delta*k (sum k_i even) in B(0,r/2) with -1/2 <= l(v_k)/(sigma delta^2) <= -1/4, for the affine function
l = l0 + a.v, |a| in [c1/2,c1]*sigma*delta, |l0| <= |a| r/8, and the largest value of l + h on the boundary of the cubes (must be < 0).  The number divided by (r/delta)^(m-1)
must stay bounded below as delta -> 0 (uniformly over the choice of l)."""
import numpy as np, itertools
rng=np.random.default_rng(2)
for m,Ns in ((3,(60,120,240)),(4,(60,90,130))):
    c1=.45/(np.pi*np.sqrt(m))
    for rho in Ns:                                      # rho = r/delta; units delta = 1, sigma = 1
        q=int(rho/2/np.pi)+1; g=np.arange(-q,q+1); k=np.stack(np.meshgrid(*[g]*m,indexing='ij'),-1).reshape(-1,m); k=k[k.sum(1)%2==0]; v=np.pi*k; v=v[(v**2).sum(1)<=(rho/2-np.pi*np.sqrt(m)/2)**2]
        c=[]; wmax=-9
        for _ in range(40):
            a=rng.normal(size=m); a*=rng.uniform(.5,1)*c1/np.linalg.norm(a); l0=rng.uniform(-1,1)*np.linalg.norm(a)*rho/8
            l=l0+v@a; s=(l>=-.5)&(l<=-.25); c.append(s.sum()/rho**(m-1)); wmax=max(wmax,-.25+np.abs(a).sum()*np.pi/2)
        print("m=%d r/delta=%d: count/(r/delta)^(m-1): min %.4f mean %.4f; max of l+h on the cube boundaries %.3f"%(m,rho,min(c),np.mean(c),wmax))
