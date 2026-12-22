# Curated by Paata Ivanisvili
# n = 3. Size of the quartic remainder  Rem = (1/4 pi) int int rho*theta(y_tau) C^{-1}p  relative to D = avg|grad y|^2 for bodies with many small facets (Lemma 4 of constructor_A3.md: Rem/D -> 0).
# Rem = (1/2) avg rho X q(e2,e2) - T(K)/(4 pi), with T(K)/(8 pi) = total - Zstar + (AB - AB) from energy_parts.
import numpy as np
from energy_parts import *
def fib(m):   # m nearly uniform directions on the half sphere
    i=np.arange(m)+.5; z=i/m; ph=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.c_[s*np.cos(ph),s*np.sin(ph),z]
for m,q in [(6,16),(12,24),(20,40),(30,60),(45,90)]:
    V=fib(m)/((np.abs(U@fib(m).T)**q).sum(1)**(1/q)).mean(); r=parts(V,q,1e-9)
    p,g,h=LqH(V,q,1e-9)(U); avg=lambda f:(f*W).sum()/(4*np.pi); gt=g-(g*U).sum(1)[:,None]*U; n=np.linalg.norm(gt,axis=1); e1=np.where(n[:,None]>1e-12,gt/np.maximum(n,1e-12)[:,None],E1); e2=np.cross(U,e1)
    q22=np.einsum('ij,ijk,ik->i',e2,h,e2); q11=np.einsum('ij,ijk,ik->i',e1,h,e1); X=(n/p)**2; Q22=avg(X*q22/p); Q11=avg(X*q11/p); T=2*(r['total']-r['Zstar'])      # T(K)/(4 pi)
    print(f"facets~{2*m} q={q}: D={r['D']:.5f} xmax={r['xmax']:.3f} Q11/D={Q11/r['D']:.3f} Q22/D={Q22/r['D']:.3f} (Q22+3 Q11)/(4D)={(Q22+3*Q11)/4/r['D']:.3f}  T/(4 pi D)={T/r['D']:.4f}  Rem/D={(Q22/2-T)/r['D']:.5f}",flush=True)
