# Curated by Paata Ivanisvili
# Numerical check of Lemma 1 of constructor_B14: on the comb of comb_leja.py (disc with teeth, prescribed landscape) the point which is
# farthest from a centre R_0, or extremal for a linear functional, is always a tip.  usage: N amp a seed trials
import numpy as np, sys
N=int(sys.argv[1]); amp=float(sys.argv[2]); a=float(sys.argv[3]); seed=int(sys.argv[4]); trials=int(sys.argv[5])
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
teeth=np.array([solve(-d+2j*np.pi*l,tips*np.exp(-d/N)) for d in dep])           # depth x tooth
nph=10; pp=2*np.pi*(np.arange(N*nph))/nph; base=solve(-a+1j*pp,bd(pp)*np.exp(-a/N))
pts=np.concatenate([teeth.ravel(),base]); kind=np.concatenate([np.repeat(np.arange(len(dep)),N),np.full(base.size,99)])
idx=np.concatenate([np.tile(l,len(dep)),np.arange(base.size)/nph])
rng=np.random.default_rng(seed); bad=0; gap=np.inf
nt=pts.size
for i in range(trials):
    if i%4==0: v=(pts*np.exp(-1j*rng.uniform(0,2*np.pi))).real
    else:
        R=rng.uniform(0,[0.05,1.0,5.0][i%4-1])*np.exp(1j*rng.uniform(0,2*np.pi)); v=np.abs(pts-R)
    j=int(np.argmax(v)); bad+=int(kind[j]!=0); gap=min(gap,v[:N].max()-v[N:].max())
print("N",N,"amp",amp,"a",a,"trials",trials,"extremal point not a tip:",bad,"; min (max over tips - max over other points) = %.2e"%gap)
