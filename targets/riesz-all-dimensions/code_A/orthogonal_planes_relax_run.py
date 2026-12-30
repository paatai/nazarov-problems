# Curated by Paata Ivanisvili
import numpy as np, sys, subprocess
from relax import table
k=int(sys.argv[1]);N=int(sys.argv[2]);M=sys.argv[3];st=sys.argv[4]
for T in [float(x) for x in sys.argv[5:]]:
    c0,z,r=table(k,N,T,8001); o=subprocess.run(['./relax',M,st],input='%d %.15g %.15g\n'%(len(r),T,c0)+' '.join('%.10g'%x for x in r),capture_output=True,text=True).stdout.strip()
    print('k=%d N=%d T=%.2f c0=%.3g'%(k,N,T,c0),o,flush=True)
