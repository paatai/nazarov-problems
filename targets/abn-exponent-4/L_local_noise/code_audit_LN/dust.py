# Curated by Paata Ivanisvili
# (b): big clusters of length M at mutual distance g, gaps filled with G generations of dust, sigma=c*distance; S=interval, |S|=1
import numpy as np
from mart import solve
def dust(x,y,c,gen,out,g):
    if gen==0: return
    G=y-x; s=min(G/(1+2/c),c*g); d=(G-s)/2; out.append((x+d,x+d+s)); dust(x,x+d,c,gen-1,out,g); dust(x+d+s,y,c,gen-1,out,g)
print("M g c | gens  P  measure of remaining gap | max u: no dust, dust | allowed: no dust, with c | true cost / allowed cost")
for M,g in ((1.,1.),(1.,2.),(1.,.3)):
    for c in (.1,.25,.5,1.0):
        if c*g>M: continue
        big=[(i*(M+g),i*(M+g)+M) for i in range(7)]; a0=np.array(big); u0=solve(a0[:,0],a0[:,1])[0].max(); E=g+M; b0=.5*E*np.log(1+M/g); b1=b0+.5*E*(c-np.log(1+c))
        for gen in (3,5):
            out=list(big)
            for i in range(6): dust(big[i][1],big[i+1][0],c,gen,out,g)
            o=np.array(sorted(out)); u=solve(o[:,0],o[:,1],tol=9)[0].max(); rem=(o[1:,0]-o[:-1,1]).sum()/(6*g)
            print(M,g,c,'|',gen,len(o),f"{rem:.3f}",'|',f"{u0:.4f} {u:.4f} | {b0:.4f} {b1:.4f} | {(u-u0)/(b1-b0):.3f}",flush=True)
