import numpy as np, sys
sys.path.insert(0,'.')
from ccore import *
N=512; j=np.arange(1,N+1.)
h = hardy_profile(N)
for kap in [-1.0, -0.5, 0.0, 0.5, 1.0]:
    lam = j + kap*np.log(j)
    row=[]
    for g in [-6,-4,-2,0,2,4,6]:
        a = h*np.exp(1j*g*np.log(lam))*np.exp(-1j*np.pi*lam)
        row.append(l1_comp(lam,a)/W(a))
    print("kappa=%+.1f tau=2*pi*kappa=%+.2f  rho(gamma=-6..6): %s" % (kap, 2*np.pi*kap, " ".join("%.3f"%x for x in row)), flush=True)
