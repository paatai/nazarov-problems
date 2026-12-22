# Curated by Paata Ivanisvili
import sys, numpy as np, subprocess
from formulas import *
d=int(sys.argv[1]); N=sys.argv[2]; seed=sys.argv[3]; th=[float(x) for x in sys.argv[4:]]; J=len(th)
out=subprocess.run(['./first_phase_sim',str(d),N,seed]+[str(x) for x in th],capture_output=True,text=True).stdout.split('\n')
M=Model(d,3,th); print('density: simulation',out[0].split()[1],' formula %.6f'%(1-M.R0))
Y=np.loadtxt('y.txt'); lab=lambda k:'e' if k==4*J else 'rbcs'[k%4]+str(k//4+1)
def pos(k): return 4*J if k==4*J else (k%4)*J+k//4
h=M.h1; worst=0; wf=0
for line in out[1:4*J+2]:
    f=line.split(); k=int(f[0]); c=float(f[1]); fr=float(f[2]); n=k//4
    if k==4*J: pr=h['e']**2
    else:
        r,b,cc,s=(h[z][n] for z in 'rbcs'); pr={0:r*(r+b+s),1:b*(r+s),2:cc*cc,3:s*(r+b)}[k%4]
    if c<2000: continue
    sd=np.sqrt(pr/(float(N)*d))
    ph=[]
    for r in range(3):
        y=np.array([Y[r][4*(i%J)+i//J] if i<4*J else Y[r][4*J] for i in range(4*J+1)]); ph.append(M.Phi(y)[pos(k)])
    sim=[float(x) for x in f[3:6]]; z=[(a-b)*np.sqrt(c)/0.35 for a,b in zip(sim,ph)]
    worst=max(worst,max(abs(x) for x in z)); wf=max(wf,abs(fr-pr)/sd)
    print('%-4s count %9.0f  freq %.6f formula %.6f | '%(lab(k),c,fr,pr)+' '.join('%.5f/%.5f'%(a,b) for a,b in zip(sim,ph)))
print('largest deviation in units of the standard error (upper estimate): laws %.1f, frequencies %.1f'%(worst,wf))
