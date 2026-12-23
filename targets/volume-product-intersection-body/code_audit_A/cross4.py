# n=4, cross-polytope (isotropic): L and J of Section 7 by deterministic quadrature on the positive orthant of S^3.
import numpy as np
from math import log,pi
def run(m,nt,T):
    g,w=np.polynomial.legendre.leggauss(m); a=(g+1)*pi/4; w=w*pi/4; x,wx=np.polynomial.legendre.leggauss(nt); t=np.tan((x+1)*pi/4); wt=wx*pi/4*(1+t*t)          # t in (0,inf)
    P,Q,R=np.meshgrid(a,a,a,indexing='ij'); W=np.einsum('i,j,k->ijk',w*np.sin(a)**2,w*np.sin(a),w).ravel(); W/=W.sum(); u=np.stack([np.cos(P),np.sin(P)*np.cos(Q),np.sin(P)*np.sin(Q)*np.cos(R),np.sin(P)*np.sin(Q)*np.sin(R)],-1).reshape(-1,4)
    A=np.concatenate([np.prod(1/(1+(u[i:i+2000,:,None]*t)**2),1)@wt for i in range(0,len(u),2000)]); L=log(16/3/(2*pi**2))-.75*log(2/3/(pi**2/2)); J=log(W@A**5)-1.25*log(W@A**4); return L,J,L/J
for m,nt in ((20,120),(28,200),(36,300)): print('nodes',m,nt,'L,J,L/J =',run(m,nt,None))
