# Curated by Paata Ivanisvili
# As comb_leja.py, but the teeth are wedges {z = 2 pi i l - s + i y, |y| <= theta0 s, 0 <= s <= a} (boundary points y = +- theta0 s are added).
# usage: N amp a seed nsec theta0
# Records: at which times the maximum point is NOT an unvisited tip, and the distance to the next unvisited tip.
import numpy as np, sys
N=int(sys.argv[1]); amp=float(sys.argv[2]); a=float(sys.argv[3]); seed=int(sys.argv[4]); nsec=int(sys.argv[5])
m=30.0
H=lambda z: amp*(1-z)+0.35*amp*(1-z**3)
dH=lambda z: -amp-1.05*amp*z**2
def solve(target,z):               # solve N log z + H(z) - m = target (complex, continuous branch near z)
    for _ in range(50):
        f=N*np.log(z)+H(z)-m-target
        f=f.real+1j*((f.imag+np.pi*N)%(2*np.pi*N)-np.pi*N)
        dz=-f/(N/z+dH(z)); z=z+dz
        if np.max(np.abs(dz))<1e-15: break
    return z
def curve(th):
    r=np.full(th.shape,np.exp(m/N))
    for _ in range(100):
        z=r*np.exp(1j*th); f=N*np.log(r)+H(z).real-m; r=r-f/(N/r+(dH(z)*np.exp(1j*th)).real)
    return r*np.exp(1j*th)
th=np.linspace(0,2*np.pi,40*N,endpoint=False); z=curve(th); ph=N*th+H(z).imag
assert np.all(np.diff(ph)>0)
t0=ph[0]; P=np.append(ph,t0+2*np.pi*N); tt=np.append(th,2*np.pi)
def bd(phase): return curve(np.interp(t0+((phase-t0)%(2*np.pi*N)),P,tt))
l=np.arange(N); tips=bd(2*np.pi*l)
dep=np.array([0,0.02,0.05,0.1,0.2,0.4,0.7,1.0,1.4,1.8,2.3]+list(np.linspace(2.6,a,4))) if a>2.7 else np.array([0,0.02,0.05,0.1,0.2,0.4,0.7,1.0,1.4,a])
th0=float(sys.argv[6]); dep3=np.concatenate([dep,dep[1:],dep[1:]]); off=np.concatenate([0*dep,th0*dep[1:],-th0*dep[1:]])
teeth=np.array([solve(-d+1j*o+2j*np.pi*l,tips*np.exp((-d+1j*o)/N)) for d,o in zip(dep3,off)])
label=np.concatenate([np.arange(len(dep)),100+np.arange(1,len(dep)),200+np.arange(1,len(dep))])
nph=10; pp=2*np.pi*(np.arange(N*nph))/nph; base=solve(-a+1j*pp,bd(pp)*np.exp(-a/N))
pts=np.concatenate([teeth.ravel(),base]); kind=np.concatenate([np.repeat(label,N),np.full(base.size,99)])
idx=np.concatenate([np.tile(l,len(dep3)),np.arange(base.size)/nph])
logw=np.zeros(pts.size); unv=np.ones(N,bool); rng=np.random.default_rng(seed)
j=int(rng.integers(N)); t=0; sec=0; out=[]; margin=[]
while sec<nsec:
    if t>0:
        j=int(np.argmax(logw))
    if j<N and unv[j]:
        unv[j]=False
        if t>0:
            oth=np.where(np.append(unv,np.zeros(pts.size-N,bool)),-np.inf,logw).max(); margin.append(logw[j]-oth)
    else:
        d=np.abs(np.arange(N)-idx[j]); d=np.minimum(d,N-d)
        out.append((t,int(kind[j]),round(float(np.angle(pts[j])),3),int(unv.sum()),float(d[unv].min()) if unv.any() else np.inf)); sec+=1
    with np.errstate(divide='ignore'): logw=logw+np.log(np.abs(pts-pts[j]))
    t+=1
print("N",N,"amp",amp,"a",a,"first visits before the first second visit:",out[0][0],"min margin tip against non-tips before it: %.4f"%min(margin[:max(1,out[0][0]-1)]))
for o in out[:8]+out[-2:]: print("  time %d kind(depth index or 99=base) %d angle %.3f unvisited %d distance to next unvisited tip %.1f"%o)
