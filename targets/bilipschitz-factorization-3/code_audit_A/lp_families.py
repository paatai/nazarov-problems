# Curated by Paata Ivanisvili
# Audit of N082 (constructor A): LP attack, families of harmonic polynomials.
import numpy as np, sys, time
from lp_linear_theorem import Grid, worst, poly
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
g=Grid(int(sys.argv[1])); t0=time.time(); print('nodes',g.N,'h',g.h)
def val(c,it=3):
    F,Fx,Fy=poly(np.array(c,complex),g.z); m=np.abs(F).max(); return np.nanmax(worst(g,F/m,Fx/m,Fy/m,it))
def shift(c,z0,d):  # q(z)=p((z-z0)/d)
    out=np.zeros(1,complex)
    for a in np.array(c,complex)[::-1]:
        out=np.convolve(out,[-z0/d,1/d]); out[0]+=a
    return out
mode=sys.argv[3] if len(sys.argv)>3 else 'ring'
if mode=='ring':
    for N in (2,3,4,6,8,10):
        res=[]
        for al in (0,np.pi/4,np.pi/2,np.pi):
            c=np.zeros(N+1,complex); c[1:]=np.exp(1j*al)/np.arange(1,N+1)
            for K in (0.0,0.3,-0.3): 
                c[0]=K; res.append(val(shift(c,-0.45,0.5)))
        print('ring N=%d'%N,'max over phases and constants of worst C: %.4f'%max(res),round(time.time()-t0,1),flush=True)
if mode=='random':
    for deg in (3,5,8,12):
        res=[]
        for k in range(12):
            c=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))*rng.choice([1.0,0.7,1.4])**np.arange(deg+1); res.append(val(c,2))
        print('random deg',deg,'max %.4f mean %.4f'%(max(res),np.mean(res)),round(time.time()-t0,1),flush=True)
if mode=='climb':
    for deg in (4,8):
        best=-1
        for start in range(3):
            c=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)); v=val(c,2); st=0.5
            for k in range(60):
                d=c+st*(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))*np.abs(c).max()*rng.choice([0.1,0.3,1.0]); u=val(d,2)
                if u>v: c,v=d,u
                else: st=max(st*0.95,0.05)
            best=max(best,v); print('climb deg',deg,'start',start,'C=%.4f'%v,'|c|/max',np.round(np.abs(c)/np.abs(c).max(),3),round(time.time()-t0,1),flush=True)
