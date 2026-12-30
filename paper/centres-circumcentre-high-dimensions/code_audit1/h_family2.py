# Curated by Paata Ivanisvili
# Paper audit 1 of N121: numerical lower bounds for h_{m,d} on the larger family T = min(T_eta, min_j w_j/c) (two parameters eta, c).
import sys
src=open('h_family1.py').read().split("c={2:")[0]; exec(src)
from scipy.optimize import minimize
def run(d,m,logn=16):
    k=d-m; D2=2+2/m; w=samples(m,logn,1); mn=w.min(1)*math.sqrt(D2)
    def neg(x):
        eta,c=x
        if not(0.2<eta<0.995) or c<0: return 0
        f=np.minimum(F(w,eta,D2),mn/max(c,1e-9)); return -(k/(k+1))*(f**(k+1)).mean()/(f**k).mean()/math.sqrt(D2)
    best=(0,)
    for e0 in (0.8,0.9):
        for c0 in (0.02,0.1,0.2,0.3):
            r=minimize(neg,[e0,c0],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-8,maxiter=120))
            if r.fun<best[0]: best=(r.fun,r.x)
    w=samples(m,18,7); mn=w.min(1)*math.sqrt(D2); return -neg(best[1]),best[1]
for d,ms in ((5,(2,)),(6,(2,3)),(7,(2,3,4)),(8,(3,4)),(9,(3,4,5)),(10,(4,5)),(11,(4,5,6)),(12,(5,6)),(13,(5,6,7))):
    print("d=%d  "%d+"   ".join("m=%d: %.5f (eta %.3f, c %.3f)"%((m,)+(lambda r:(r[0],r[1][0],r[1][1]))(run(d,m,14))) for m in ms),flush=True)
