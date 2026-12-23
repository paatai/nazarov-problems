# Check of the sum rule Lambda_A(J) = H_A(J) for finite perturbations (signs, F_A, a, Phi).
import numpy as np
from common import *
rng=np.random.default_rng(1)
weights={'1':[1.0],'x^4':[0,0,0,0,1.0],'(4-x^2)^2':pmul([4,0,-1],[4,0,-1]),
 'x^4(4-x^2)^2':pmul([0,0,0,0,1.0],[4,0,-1],[4,0,-1]),'(x-2)^2(x+1)^2(1+x^2)':pmul([-2,1],[-2,1],[1,1],[1,1],[1,0,1])}
for name,A in weights.items():
    for t in range(3):
        n=6; p=np.concatenate([[1.0],1+rng.uniform(-.4,.7,n-1)]); q=rng.uniform(-1,1,n)
        Lam,a1,a2=Lambda_spec(A,p,q)
        M=n+40; P=np.ones(M);P[:n]=p;Q=np.zeros(M);Q[:n]=q
        H=H_partial(A,P,Q)[-1]
        print(f'{name:24s} spectral {Lam:14.8f}  coefficients {H:14.8f}  diff {Lam-H:9.1e}  eigenvalues >2: {a1}, <-2: {a2}')
