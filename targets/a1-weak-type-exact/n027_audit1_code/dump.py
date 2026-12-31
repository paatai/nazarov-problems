# Curated by Paata Ivanisvili
# writes the table of r (Chebyshev values on the intervals J_k in the variable u) for the C programs
import sys
from rcheck_lib import solveR
import numpy as np
Q=float(sys.argv[1]); n=24
kap,vals,G,_=solveR(Q,n,50,1e-14)
with open(sys.argv[2],'w') as f:
    f.write("%.17g %d %d\n"%(Q,len(vals),n))
    for v in vals: f.write(" ".join("%.17g"%x for x in v)+"\n")
print(Q,len(vals),vals[-1].max())
