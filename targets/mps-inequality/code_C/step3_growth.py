"""Growth check for step3_check.py: S(y)/kappa at y = 2^k and y = 1.5*2^k, k = 8..20 (eps = 0.0845).
The sum over x is split: exact for x <= 50 y, plus the analytic tail bound."""
import numpy as np
eps = 0.0845
L = np.log(1/eps)
for k in range(8, 21, 2):
    row = []
    for y in [2**k, int(1.5*2**k)]:
        Xmax = 50*y
        x = np.arange(1, Xmax+1, dtype=float); x = x[x != y]
        J = int(np.floor(np.log2(y)))
        lg = np.abs(np.log(y/x)); d = np.abs(x-y)
        K = np.where(x >= 2**J, lg/d, lg*np.minimum(1/d, x/(eps**2*d**2)))
        S = np.sum((y/x)*K) + 2*y*(np.log(Xmax/y)+1)/Xmax
        row.append(S)
    print("k=%2d  S(2^k)=%.4f  S(1.5*2^k)=%.4f" % (k, row[0], row[1]))
print("limit predictions: x>y part -> pi^2/6 = %.4f; lower-block part <= 2L^2+2L+1 = %.4f" % (np.pi**2/6, 2*L*L+2*L+1))
