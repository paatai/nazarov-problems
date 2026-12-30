# Curated by Paata Ivanisvili
# Concrete numbers for A = 1, 2: gain of a layer (worst S found: one site left), decay a per layer, resulting asymptotic exponents
#   (2-log X)/a  (true size of delta_k at 0: r_0 M^{-C})   and   2/a-2  (the cruder bound log delta_k >= -2 log N of the text).
import numpy as np
exec(open('corridor.py').read().split('print("   p')[0])
for p,P0,M,na,ns in [(400,64,8,70,12),(400,64,12,70,12),(1600,64,10,80,12),(2500,64,10,80,12),(2500,64,14,80,12),(4900,64,14,80,10),(10000,64,14,80,10)]:
    X,al,r,mu,lab,g=solve(p,P0,M,na,ns); G=np.log(g(r*1.0)); d=np.diff(G); a=d[2:-4].mean(); spread=d[2:-4].max()-d[2:-4].min(); b=np.cos(al/2); th=np.pi*(np.arange(p)+.5)/p; t=2*np.arccos(b*np.cos(th)); dmax=(np.sin(th)/(p*np.sin(t/2))).max(); gain=np.log(b**(p-1)/dmax*(X-1))
    print("p=%5d P0=%d M=%2d X=%.4f alpha=%.3f | gain (one site left) %.2f > 2 | a=%.4f (spread %.4f), a*sqrt(p)/P0=%.3f (pi/4=0.785) | (2-log X)/a=%.2f | 2/a-2=%.2f"%(p,P0,M,X,al,gain,a,spread,a*np.sqrt(p)/P0,(2-np.log(X))/a,2/a-2),flush=True)
