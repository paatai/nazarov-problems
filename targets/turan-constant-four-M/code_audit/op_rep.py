# Curated by Paata Ivanisvili
# (3.1) with repeated real zeros t_s: V = (z-t)^2 <e^{i mu_1 z}, e^{i mu_2 z}> (exponents (2,3), t fourfold), V = (z-t)<...> (double), and mixed cases, k=2,3.
import numpy as np
from numpy.polynomial import polynomial as P
from op_check import C_op, det_norm
from w_test import wron_poly
rng=np.random.default_rng(2)
def run(k,mu,pol,t,n1,n2,name):
    x=np.sort(rng.normal(size=k)); y=np.sort(rng.normal(size=k))
    w=wron_poly(mu,pol)[:len(t)+1]; w=w/w[-1]
    err=np.max(abs(w-P.polyfromroots(t)))
    Cx=C_op(mu,t,x,n1,n2); Cy=C_op(mu,t,y,n1,n2); lx,ly=det_norm(mu,pol,x),det_norm(mu,pol,y)
    N=np.vstack([Cx-lx*np.eye(len(Cx)),Cy-ly*np.eye(len(Cy))]); sv=np.linalg.svd(N)[1]
    print(name,"wronskian error %.1e"%err,"singular values %.2e %.2e"%(sv[-1],sv[-2]))
t0=0.37
sq=np.array([t0*t0,-2*t0,1.0],complex); li=np.array([-t0,1.0],complex)
run(2,np.array([-0.8,1.1]),[li,li],[t0]*2,24,1,"k=2 double zero, V=(z-t)V0:")
run(2,np.array([-0.8,1.1]),[sq,sq],[t0]*4,24,1,"k=2 fourfold zero, V=(z-t)^2V0:")
# double zero with exponents (0,3): f = P1 e^{im1 z}+P2 e^{im2 z} vanishing to order 3 at 0
m1,m2=-0.8,1.1
A=np.array([[1,0,1,0],[1j*m1,1,1j*m2,1],[-m1**2/2,1j*m1,-m2**2/2,1j*m2]],complex)
v=np.linalg.svd(A)[2][-1].conj()
p1=np.array([v[0],v[1]])/v[1]; p2=np.array([v[2],v[3]])/v[3]
run(2,np.array([m1,m2]),[p1,p2],[0.0,0.0],24,1,"k=2 double zero, exponents (0,3):")
run(3,np.array([-1.0,0.3,1.4]),[li,li,li],[t0]*3,12,12,"k=3 threefold zero, V=(z-t)V0:")
