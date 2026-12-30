# Curated by Paata Ivanisvili
# Audit of N133 (constructor B): attack on Theorem LF1 with structured spectra (see lf1_attack.py). Output: best V=log sup per family.
import numpy as np, sys, time, itertools
from lf1_attack import basis, attack
seed=int(sys.argv[1]); rho=float(sys.argv[2]); N=int(sys.argv[3]); rng=np.random.default_rng(seed); x=(np.arange(N)+0.5)/N*2-1; t0=time.time()
fmax=N/2/8     # at least 8 grid points per period
def sums(gens,mult):   # symmetric set {sum e_k g_k, |e_k|<=mult_k}, returns nonnegative frequencies
    S={0.0}
    for g,m in zip(gens,mult): S={round(s+e*g,9) for s in S for e in range(-m,m+1)}
    return sorted(s for s in S if s>=0)
fam=[]
for n in (27,45,81):
    fam.append(('poly %d'%n,'poly',n))
    h=(n-1)//2
    for c in (0.1,0.25,0.4): fam.append(('AP %d step %.2f'%(n,c),'freq',[k*c for k in range(h+1)]))
    fam.append(('random %d'%n,'freq',[0]+sorted(rng.uniform(0,fmax,h))))
    fam.append(('random low %d'%n,'freq',[0]+sorted(rng.uniform(0,n/3,h))))
    fam.append(('lacunary %d'%n,'freq',[0]+list(np.geomspace(0.05,fmax,h))))
for g0 in (0.1,0.3,1.0):
    fam.append(('cantor3 27 g0=%.1f'%g0,'freq',sums([g0*3**k*1.0 for k in range(3)],[1,1,1])))
    fam.append(('cantor5 27 g0=%.1f'%g0,'freq',sums([g0*5**k for k in range(3)],[1,1,1])))
    fam.append(('cantor4 81 g0=%.1f'%g0,'freq',sums([g0*4**k for k in range(4)],[1,1,1,1])))
    fam.append(('two scale 45 g0=%.1f'%g0,'freq',sums([g0,g0*17],[2,4])))
    fam.append(('two scale 45b g0=%.1f'%g0,'freq',sums([g0,g0*30],[4,2])))
    fam.append(('two scale 81 g0=%.1f'%g0,'freq',sums([g0,g0*25],[4,4])))
for d,cs in ((3,[0,10,20,30,40]),(9,[0,20,40]),(5,[0,7,15,31,60]),(3,[0]+list(np.sort(rng.uniform(5,80,7)))),(9,[0,11,37,70]),(15,[0,40]),(27,[0,40])): 
    cs=[c for c in cs if c<fmax]; fam.append(('blocks d=%d K=%d'%(d,2*len(cs)-1),'blocks',(cs,d)))
best={}
for name,kind,par in fam:
    if kind=='freq' and max(par)>fmax*1.6: continue
    B=basis(kind,par,x,rng); n=B.shape[1]
    if n>0.5*N: continue
    r=attack(B,N,rho,rng,it=30)
    if not r: print(name,'LP failed',flush=True); continue
    s=max(r,key=r.get); V=r[s]; print('%-26s n=%3d n rho=%.2f V=%.3f (%s) V/(n rho+1)=%.3f V/(n rho)=%.3f  %.0fs'%(name,n,n*rho,V,s,V/(n*rho+1),V/(n*rho),time.time()-t0),flush=True)
