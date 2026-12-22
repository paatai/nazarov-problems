# Curated by Paata Ivanisvili
# Audit: test of the splitting formula used in the supplement. Base: a=-0.6 and 0.35+-0.18i, weights 1: symmetric in the real axis, with a saddle connection t -> s on it.
# Add a point b of weight delta: predicted side = -sign( int kappa(x) d/dy log|x-b| dtau ), kappa = exp(int U_yy).
import numpy as np, subprocess
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
A=np.array([-.6,.35+.18j,.35-.18j]); n=3.
Ux=lambda x: np.sum((1/(x-A)).real)-n*x/(1+x*x)
Uyy=lambda x: -np.sum((1/(x-A)**2).real)*-1-n/(1+x*x)          # d2/dy2 log|z-a| = +Re 1/(z-a)^2 ; spherical part -n/(1+x^2)
g=np.linspace(-.55,3,20001); v=np.array([Ux(x) for x in g]); z=[brentq(Ux,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0]
print('critical points on the axis',[(round(x,6),'Uyy=%.3f'%Uyy(x)) for x in z])
t,s=[x for x in z][:2]; print('t=%.6f s=%.6f'%(t,s)) 
rng=np.random.default_rng(3); inp=[]; pred=[]; B=[]
x=np.concatenate([t+(s-t)*np.geomspace(1e-7,.5,6000),s-(s-t)*np.geomspace(.5,1e-7,6000)[1:]]); ux=np.array([Ux(q) for q in x]); uyy=np.array([Uyy(q) for q in x]); dt=1/(-ux)     # dtau = dx/(-Ux)
I=cumulative_trapezoid(uyy*dt,x,initial=0); I-=I[len(I)//2]; kap=np.exp(I)
for i in range(60):
    b=complex(rng.normal(),rng.normal()); 
    if min(abs(b-A))<.05: continue
    M=np.trapezoid(kap*(-b.imag)/np.abs(x-b)**2*dt,x); B.append(b); pred.append(-np.sign(M)); d=1e-5; inp.append('4\n'+'\n'.join(f'{float(a.real)!r} {float(a.imag)!r} 1' for a in A.astype(complex))+f'\n{float(b.real)!r} {float(b.imag)!r} {d}\n')
out=subprocess.run(['./cf2'],input=''.join(inp),capture_output=True,text=True).stdout.strip().split('\n'); ok=bad=fail=0
for b,p,l in zip(B,pred,out):
    f=l.split()
    if f[0]!='1': fail+=1; continue
    q=[f[4+4*i:8+4*i] for i in range(int(f[3]))]; e=[r for r in q if abs(float(r[0])-t)<1e-2 and abs(float(r[1]))<1e-2][0]; ends={int(e[2]),int(e[3])}; side=1 if 1 in ends else (-1 if 2 in ends else 0)
    if side==p: ok+=1
    else: bad+=1; print('mismatch',b,p,e)
print(f'{len(B)} random points b, delta=1e-5: Morse-Smale and side as predicted {ok}, other side {bad}, not classified {fail}')
