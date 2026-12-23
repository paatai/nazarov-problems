# A = x^4 on all of JJ: alternating p gives the exponent 6, alternating q gives the exponent 4, so no r exists for A=x^4.
import numpy as np
from common import *
from families import slope, local_density
A=[0,0,0,0,1.0]; n=np.arange(1,300001,dtype=float); sg=np.where(np.arange(1,300001)%2==0,1.,-1.)
for g in (.12,.18):
    e1=local_density(A,1+.3*sg*n**-g,0*n); e2=local_density(A,1+0*n,.3*sg*n**-g)
    print(f'g={g}: alternating p: slope {slope(e1,3000,200000):.4f} (predicted {-6*g:.4f});  alternating q: slope {slope(e2,3000,200000):.4f} (predicted {-4*g:.4f})')
    # corrected family: 4 (mean p -1) = -q^2/2
    r=.3*n**-g; e3=local_density(A,1-r**2/8,sg*r); print(f'        alternating q with p = 1 - q^2/8: slope {slope(e3,3000,200000):.4f} (predicted {-6*g:.4f})')
