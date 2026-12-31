# Curated by Paata Ivanisvili
# number of growth scales of S with A(h) > p^M h, p = T^{2d} (d = grid), M = 4/(1-omS); range of scales T^-4 .. T^4 (exponents x > 1 included)
from loop import run
import numpy as np
for nm,oS,oG,mode in (("(12.2): .5,.5",.5,.5,'sig'),("(MS'): 0,0",0,0,'sig'),("0,.9",0,.9,'sig'),(".9,.1",.9,.1,'sig'),(".7,.3",.7,.3,'sig'),(".5,.6",.5,.6,'sig'),(".7,.7",.7,.7,'sig'),(".5,.5 with Sigma_{p/h}",.5,.5,'h'),("0,.3 with Sigma_{p/h}",0,.3,'h')):
    out=[]
    for n in (641,2561):
        it,bad,a,b,xs=run(oS,oG,n=n,mode=mode); d=xs[1]-xs[0]; M=4/(1-oS)
        m=max([a[i]+xs[i] for i in range(n-1) if a[i]-a[i+1]>d/2]); k=sum(1 for i in range(n-1) if a[i]-a[i+1]>d/2 and a[i]+xs[i]>M*2*d)
        out.append(f"d={d:.4f}: max exponent of A(h)/h at growth scales {m:.3f} (allowed {M*2*d:.3f}), bad scales {k}")
    print(f"{nm:24s}",' | '.join(out),flush=True)
