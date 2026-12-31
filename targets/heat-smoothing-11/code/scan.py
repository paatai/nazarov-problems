# Curated by Paata Ivanisvili
import sys;sys.path.insert(0,'.')
from drift2 import run
import numpy as np
p=float(sys.argv[1]);fr=float(sys.argv[2])
for M in [int(x) for x in sys.argv[3].split(',')]:
    K=max(int(round(fr*(M+1)))-1,0);out=[]
    for kq in [float(x) for x in sys.argv[4].split(',')]:
        (v,x),d,L=run(M,kq,p,K,tr=4);a=np.sqrt(kq)+1/np.sqrt(kq);lam_p=a-(kq**(.5-1/p)+kq**(1/p-.5));out.append((v,kq,lam_p/d,d))
    o=min(out);print(f"p={p} M={M} levels {M-K}: best over drift: kq={o[1]} min I_p/d={o[0]:.4f} (Lp bottom/d {o[2]:.4f}); all: "+" ".join(f"{t[1]}:{t[0]:.3f}" for t in out)+f"   1/logL={1/np.log(M-K):.3f} 1/log^2={1/np.log(M-K)**2:.3f}",flush=True)
