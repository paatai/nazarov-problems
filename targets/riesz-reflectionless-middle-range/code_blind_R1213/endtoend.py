# Curated by Paata Ivanisvili
# usage: endtoend.py datafile E(s_m-h_m) E(s_m) E(s_m+h_m)     (floating point; sanity check of the criteria (D1), (F1) with the data)
# m = sum of c_i (uniform measure of mass 1 on the sphere |y-e_1| = r_i), c_i of arbitrary sign. Such m are limits (in energy) of admissible m, because 3-s' > 0.
# Best constant of this family: min Q[m]/u(e_1)^2 = 1/(v^T Q^-1 v), v_i = r_i^(1-s')/(s'-1); it must be >= gamma_0 = C_0 E/gamma.
import numpy as np, sys
from math import pi, gamma as Ga
sys.path.insert(0,'.'); import num12b as nu
D=nu.load(sys.argv[1]); Es=[float(x) for x in sys.argv[2:5]]; gx,gw=np.polynomial.legendre.leggauss(80)
def run(s,E,r):
    s1,e=D['s1'],D['e']; n0=1-(s1-s)/2; z=(s-D['sm'])/D['hm']; sg=s-D['sm']; k=3-s1; nn=s+1
    H=lambda R,P: sum((c0+c1*z)*R**(l-sg)*P**(j-sg)*((1+P*P)/2)**(g/2+sg) for (t,c,l,j,g,kk,c0,c1) in D['T'] if t=='H')
    h1b=np.zeros_like(r); h0b=np.zeros_like(r)
    for i,R in enumerate(r):
        a,b=abs(1-R),1+R; th=np.concatenate([.5*(p+q)+.5*(q-p)*gx for p,q in ((0,.02),(.02,.2),(.2,1))]); w=np.concatenate([.5*(q-p)*gw for p,q in ((0,.02),(.02,.2),(.2,1))]); P=a+(b-a)*th**2; W=w*2*th*(b-a)*P/(2*R)      # graded near P=|1-R|
        h1b[i]=(W*(n0*R**-nn+H(R,P))).sum(); h0b[i]=(W*P**(e-nn)*(n0*(R/P)**-nn+H(R/P,1/P))).sum()
    R,S=np.meshgrid(r,r,indexing='ij'); d=np.abs(R-S); cst=1/((s1-1)*2*k)
    u=cst*((R+S)**k-d**k)/(R*S)                                  # potential at radius R of the shell S
    with np.errstate(divide='ignore',invalid='ignore'): sing=np.where(d>0,np.sign(R-S)*d**(k-1),0)
    du=cst*k*((R+S)**(k-1)-sing)/(R*S)-u/R                       # derivative in R (the odd singular part cancels after symmetrization)
    v=r**(1-s1)/(s1-1); Q=-R**-s*du+u*h1b[:,None]-h0b[:,None]*v[None,:]
    # diagonal: limit of the symmetrized singular part  cst*k*( R^(-s-1)S^-1 - S^(-s-1)R^-1 ) sgn(R-S) d^(k-1) -> 0
    Q=(Q+Q.T)/2; sc=1/np.sqrt(np.abs(np.diag(Q))); ev=np.linalg.eigvalsh(Q*sc[:,None]*sc[None,:]); best=1/(v @ np.linalg.solve(Q,v)); C0=2*pi/(s1-2); gam=pi**1.5*Ga((s1-2)/2)/Ga((s1+1)/2)
    print('s=%.5f  shells %d: smallest normalized eigenvalue of Q %.3e (must be > 0); best constant %.5f ; gamma_0 = C_0 E/gamma = %.5f ; ok %s'%(s,len(r),ev[0],best,C0*E/gam,ev[0]>0 and best>=C0*E/gam))
for z,E in zip((-1,0,1),Es):
    for n in (40,120): run(D['sm']+z*D['hm'],E,np.exp(np.linspace(-5,5,n)))
