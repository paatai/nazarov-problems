# Curated by Paata Ivanisvili
# exact check of the failure of (PW): th_0 at the centre of S_2 for the split Sigma minus the same for one interval of the same length
import sys
from flint import ctx
from heights2 import heights
al=.1; S=[(-1.,1.),(2.0,2.05)]; x=[2.025]
for lam in map(float,sys.argv[1].split(',')):
    ctx.prec=int(300+22*lam); b=lam; G=[(-b,-al*lam),(al*lam,b)]; I=[(-(1-al)*lam,(1-al)*lam)]; h=heights(S,G,x)[0]; k=heights(S,I,x)[0]
    print('lam %.0f T %.0f th_0(split) %.4f th_0(interval) %.4f diff %.4f predicted slope*lam %.4f'%(lam,lam*1.8*2.05,h[0],k[0],h[0]-k[0],.00227*lam),flush=True)
