# Curated by Paata Ivanisvili
# explicit two-level (m=1) form of sum q_{j+1} E R_j, compared with the direct value (props12.py), n = 1 and n = 2; explicit c_p
import sys; sys.argv=['x','3']; exec(open('props12.py').read().split('if __name__')[0])
import numpy as np, itertools
for (n,r,N,s,lam) in ((1,1.7,60,.3,1.3),(1,1.9,60,.1,6.),(2,1.75,22,.3,2.)):
    m=1; a=r-1; D=4 if n==1 else 3; L=.7; rho=[(1+L)*lam**j for j in range(2)]
    c={k:rng.normal(size=2)/sqrt(np.prod([factorial(i) for i in k])) for k in itertools.product(range(D+1),repeat=n) if 1<=sum(k)<=D}
    f=Poly(c,n); out=run(f,n,D,m,r,rho,L,.1,.5,s,N)
    # recover x_jj and x_01 from the same tree: recompute by calling run with the pieces
    om=((1-a)/r-a)*rho[0]
    xx=out['xx']; x01=out['x01'] if 'x01' in out else None
    print("SR",out['SR'],"xx",xx)
    val=0
    for k in (0,1):
        x00,x11,x_01=xx[0][k],xx[1][k],x01[k]
        val+=r*rho[0]**2*(2*a*(1-a)*x00+a*(1-3*a)*x_01-a*a*x11)+a*(2*(1-a)*rho[1]**2+4*rho[1]*om+om**2)*x11
    val+=a*(1-a)**2*rho[0]**2/r*(xx[1][1]-r*x01[1])
    print("   explicit two-level formula",val,"  x01^(1) = x11^(1)/r:",x01[0],xx[1][0]/r)
