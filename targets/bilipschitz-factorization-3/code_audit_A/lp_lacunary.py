# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): LP attack with several scales. F = Re p, p' = exp(i a) exp(g) (Taylor polynomial),
# g = sum_j c_j z^(n_j), n_j = 2,6,18 (lacunary), plus a constant; also F = Re sum c_j z^(n_j).
import numpy as np, sys, time
from lp_linear_theorem import Grid, worst, poly
rng=np.random.default_rng(int(sys.argv[2])); g=Grid(int(sys.argv[1]),K=60); t0=time.time(); print('nodes',g.N,flush=True)
def expser(c,D):   # Taylor coefficients of exp(sum c_n z^n) up to degree D
    e=np.zeros(D+1,complex); e[0]=1
    for m in range(1,D+1): e[m]=sum(k*c[k]*e[m-k] for k in range(1,m+1) if c[k]!=0)/m
    return e
ref=max(worst(g,np.ones(g.N),np.zeros(g.N),np.zeros(g.N),1)); print('F=1: %.4f'%ref,flush=True)
D=44
for k in range(int(sys.argv[3])):
    if k%2==0:
        c=np.zeros(D+1,complex); amp=rng.choice([0.7,1.2,1.8])
        for n in (2,6,18): c[n]=amp*np.exp(2j*np.pi*rng.random())
        e=expser(c,D)*np.exp(2j*np.pi*rng.random()); p=np.zeros(D+2,complex); p[1:]=e/np.arange(1,D+2)
        p[0]=rng.choice([0,0.05,-0.2,0.5]); tag='exp-lacunary amp %.1f const %.2f'%(amp,p[0].real)
    else:
        p=np.zeros(28,complex)
        for j,n in enumerate((0,1,3,9,27)): p[n]=rng.choice([0.3,1.0,3.0])*np.exp(2j*np.pi*rng.random())
        tag='lacunary sum'
    F,Fx,Fy=poly(p,g.z); m=np.abs(F).max(); r=worst(g,F/m,Fx/m,Fy/m,2)
    print(tag,' C=%.4f'%np.nanmax(r),round(time.time()-t0,1),flush=True)
