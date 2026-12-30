# Curated by Paata Ivanisvili
# Test of the rule of constructor_B9, Section 5, on the unit disc (K_0 = disc) with a prescribed landscape B = Re H.
# Zeros x_l of q-1, q = exp(N log z + H(z) - m); first visits at unvisited zeros with |w_t| >= tau max|w_t|, otherwise a second visit.
import numpy as np, sys
N=int(sys.argv[1]); a=float(sys.argv[2]); tau=float(sys.argv[3]); seed=int(sys.argv[4]); nsec=int(sys.argv[5])
rng=np.random.default_rng(seed)
m=30.0
H=lambda z: a*(1-z)+0.35*a*(1-z**3)        # Re H on the circle: a(1-cos t)+0.35a(1-cos 3t), minimum 0 at z=1
dH=lambda z: -a-1.05*a*z**2
def solve(target,z):
    for _ in range(60):
        f=N*np.log(z)+H(z)-target
        f=f.real+1j*((f.imag+np.pi)%(2*np.pi)-np.pi)
        dz=-f/(N/z+dH(z)); z=z+dz
        if np.max(np.abs(dz))<1e-14: break
    return z
# the closed curve |q|=1: parametrize by theta, solve N log|z|+Re H = m, then find Im log q
sub=8
L=N*sub
def curve(th):
    r=np.full(th.shape,np.exp(m/N))
    for _ in range(100):
        z=r*np.exp(1j*th); f=N*np.log(r)+H(z).real-m
        r=r-f/(N/r+(dH(z)*np.exp(1j*th)).real)
    return r*np.exp(1j*th)
th=np.linspace(0,2*np.pi,40*N,endpoint=False); z=curve(th); phase=N*th+H(z).imag
assert np.all(np.diff(phase)>0)
targets=2*np.pi*np.arange(L)/sub+phase[0]*0
t0=phase[0]; ph=np.append(phase,t0+2*np.pi*N); tt=np.append(th,2*np.pi)
T=t0+((2*np.pi*np.arange(L)/sub-t0)%(2*np.pi*N))
grid=curve(np.interp(T,ph,tt))           # phase of q = 2 pi j/sub at grid[j]
zeros=grid[::sub]; q=np.exp(1j*2*np.pi*np.arange(L)/sub)
B=H(grid).real
# check: log|prod(z-x_l)| = -B + log|q-1| + const
i=np.arange(sub//2,L,sub*37)
lw=np.array([np.sum(np.log(np.abs(g-zeros))) for g in grid[i]])
c=lw+B[i]-np.log(np.abs(q[i]-1)); print("polynomial identity: oscillation of the constant",c.max()-c.min())
logw=np.zeros(L); unvis=np.ones(N,bool); iszero=np.zeros(L,bool); iszero[::sub]=True
sec=0; t=0; worst=0; out=[]
while sec<nsec:
    M=logw.max(); lz=logw[::sub]
    ok=np.where(unvis&(lz>=M+np.log(tau)))[0]
    if len(ok):
        j=rng.choice(ok)*sub; unvis[j//sub]=False
    else:
        j0=int(np.argmax(logw)); j=(j0//sub)*sub+sub//2     # point with q=-1 next to the maximum
        left=np.sum(unvis)
        # distance (in spacings) from the maximum point to the next unvisited zero
        d=np.abs(np.arange(N)-j0/sub); d=np.minimum(d,N-d); dist=d[unvis].min() if left else np.inf
        out.append((t,sec,round(np.angle(grid[j0]),3),int(left),round(float(dist),1),round(float(M-logw[j]),3))); sec+=1
    with np.errstate(divide='ignore'): logw=logw+np.log(np.abs(grid-grid[j]))
    t+=1
for o in out: print("time %d second visit %d at angle %.3f unvisited %d dist to next unvisited (spacings) %.1f loss at q=-1 point %.3f"%o)
