# Curated by Paata Ivanisvili
# N058 blind 2: simple cases for Theorem 1 in the plane.  For discrete approximations nu (N points, resolution h) compare
#   I_A = int int_{4h}^{8} max_k |t^{-s} int k((y-x)/t) dnu(y)|^2 dt/t dnu(x)   (max over 5 kernels with radial cancellation)
#   I_S = int int_{4h}^{8} |R_t nu|^2 dt/t dnu ,   G = Lambda^2 nu(R^2)
import numpy as np
rng=np.random.default_rng(3)
def bump(r):                                   # smooth, support (0,1)
    out=np.zeros_like(r); m=(r>1e-9)&(r<1-1e-9); out[m]=np.exp(4-1/(r[m]*(1-r[m]))); return out
def phi(r):                                    # smooth cut-off: 1 on [0,1), 0 for r>=1.9
    x=np.clip((r-1)/0.9,1e-9,1-1e-9); a=np.exp(-1/x); b=np.exp(-1/(1-x)); return np.where(r<=1,1.0,np.where(r>=1.9,0.0,b/(a+b)))
def energies(P,s,h,tmax=8.0,nt=22):
    n=len(P); w=1.0/n; X=P[:,0][None,:]-P[:,0][:,None]; Y=P[:,1][None,:]-P[:,1][:,None]; D=np.hypot(X,Y); th=np.arctan2(Y,X); C=[np.cos(l*th) for l in range(5)]; Sn=[np.sin(l*th) for l in range(5)]
    g=np.linspace(0,1,4001)[1:]; d1=np.trapezoid(bump(g)*g**(s-1),g); d2=np.trapezoid(bump(g)*g**2*g**(s-1),g)
    eta=lambda r:bump(r)*(1-d1/d2*r**2)         # int eta r^{s-1} dr = 0
    ts=np.geomspace(4*h,tmax,nt); dl=np.log(ts[1]/ts[0]); IA=IS=0; Lam=0
    for t in ts:
        r=D/t; e=eta(r); vals=[np.abs((e*C[l]).sum(1))+np.abs((e*Sn[l]).sum(1)) for l in range(5)]
        A=np.max(vals,axis=0)*w*t**(-s); IA+=(A**2).sum()*w*dl
        f=phi(r)/t**(s+1); R2=(f*X).sum(1)**2+(f*Y).sum(1)**2; IS+=R2.sum()*w*w*w*dl
        Lam=max(Lam,((D<t).sum(1)*w*t**(-s)).max())
    return IA,IS,Lam**2
def cantor(m,ratio,corners):
    P=np.zeros((1,2))
    for _ in range(m): P=np.concatenate([c+ratio*P for c in corners])
    return P-P.mean(0)
sq=[np.array(c,float) for c in [(0,0),(1,0),(0,1),(1,1)]]
def line(n): return np.stack([np.linspace(-1,1,n),np.zeros(n)],1)
print("case                              s      I_A        I_S      Lambda^2*nu   I_A/(I_S+Lambda^2 nu)")
def show(name,P,s,h):
    a,b,c=energies(P,s,h); print(f"{name:32s} {s:4.2f} {a:10.4f} {b:10.4f} {c:12.4f} {a/(b+c):10.4f}",flush=True)
show("segment",line(800),1.0,2.5e-3)
show("two crossing segments",np.concatenate([line(400),line(400)[:,::-1]]),1.0,5e-3)
for K,dist in ((8,0.25),(24,0.08)):
    show(f"{K} parallel segments",np.concatenate([line(960//K)+[0,dist*(i-(K-1)/2)] for i in range(K)]),1.0,K/480)
x=np.linspace(-1,1,800); show("graph with 6 dyadic zigzags",np.stack([x,sum(0.12*2.0**-i*np.sin(np.pi*2.0**i*x) for i in range(1,7))],1),1.0,2.5e-3)
for m in (3,4,5): show(f"4-corner Cantor, {m} generations",cantor(m,0.25,sq),1.0,0.25**m)
for m in (4,5): show(f"Cantor ratio 0.4, {m} gen.",cantor(m,0.4,sq),np.log(4)/np.log(2.5),0.4**m)
show("segment, s=1.5 (n<s)",line(800),1.5,2.5e-3)
show("square, s=1.5 (n>s)",rng.uniform(-1,1,(1000,2)),1.5,3e-2)
