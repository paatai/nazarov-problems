# Curated by Paata Ivanisvili
# Smoothed density S/(pi d) of Section 6, Step 4, on a random example (evidence only, not used in any proof).
# evidence only: smoothed density S(x) = sum rho_{r(t)}(x-t) dnu(t) for the N150 construction
import numpy as np, math
rng=np.random.default_rng(3)
# rho = -H(g1+g2) by FFT, g1=chi' log(4/|x|), g2=(1-chi)/x
def smooth(t):
    t=np.clip(t,0,1); a=np.where(t>0,np.exp(-1/np.maximum(t,1e-9)),0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-9)),0)
    return a/(a+b)
X=500.0; n=2**18; y=(np.arange(n)-n//2)*(2*X/n)
chi=1-smooth(np.abs(y)-1)
dchi=np.gradient(chi,y)
with np.errstate(divide='ignore',invalid='ignore'):
    g=dchi*np.log(4/np.abs(y))+np.where(np.abs(y)<1e-9,0,(1-chi)/y)
g[~np.isfinite(g)]=0
# remove slowly decaying tail: subtract y/(1+y^2), whose Hilbert transform is -1/(1+y^2)
g2=g-y/(1+y*y)
G=np.fft.fft(np.fft.ifftshift(g2)); xi=np.fft.fftfreq(n,d=2*X/n)
Hg=np.real(np.fft.fftshift(np.fft.ifft(-1j*np.sign(xi)*G)))-1/(1+y*y)
rho=-Hg
print("int rho =",np.trapezoid(rho,y)+2*np.trapezoid(np.where(np.abs(y)<=2,chi*np.log(4/np.maximum(np.abs(y),1e-12)),0),y)/math.pi/X, " (pi =",math.pi,")  min,max rho",rho.min(),rho.max())
def rhof(z): return np.interp(z,y,rho,left=0,right=0)
# local test of |S - pi d| << pi d in the regime of the construction (window of a far block; x^2-factor irrelevant)
rng=np.random.default_rng(5)
W=2**15; d=1.0
pts=list(rng.uniform(0,W,size=int(0.5*W)))
for m in (20,10,10,5,5,5): pts+=list(rng.uniform(0.2*W,0.8*W)+rng.uniform(0,0.5,size=m))
pts=np.sort(np.array(pts)); cs=np.concatenate([[0],np.arange(1,len(pts)+1)])
cnt=lambda a,b: np.searchsorted(pts,b)-np.searchsorted(pts,a)
heavy=[]
def rec(a,b):
    k=cnt(a,b)
    if k==0: return
    if k>d*(b-a): heavy.append((a,b)); return
    m=(a+b)/2; rec(a,m); rec(m,b)
rec(0.0,float(W)); heavy=np.array(heavy); lc=heavy[:,1]-heavy[:,0]; xc=heavy.mean(1)
print("points",len(pts),"heavy",len(lc),"largest",np.sort(lc)[-8:])
def ell(x,e1):
    x=np.atleast_1d(x); out=np.ones_like(x)
    for L0 in np.unique(lc[lc>0.5]):
        q=np.sort(xc[lc==L0]); i=np.clip(np.searchsorted(q,x),1,len(q)-1) if len(q)>1 else None
        dist=np.abs(x-q[0]) if i is None else np.minimum(np.abs(x-q[i-1]),np.abs(x-q[i]))
        out=np.maximum(out,2*L0*(1+e1*dist/L0)**-1.5)
    return out
for L,e1 in ((4,0.03),(4,0.01),(4,0.003),(8,0.01),(8,0.003),(8,0.001),(16,0.001)):
    cells=[]
    def part(a,b):
        if (b-a)<=4*ell(np.linspace(a,b,9),e1).min(): cells.append((a,b)); return
        m=(a+b)/2; part(a,m); part(m,b)
    part(0.0,float(W)); t=[];w=[];bad=0
    for a,b in cells:
        k=cnt(a,b); fill=d*(b-a)-k; bad+=fill<-1e-9
        lam=pts[np.searchsorted(pts,a):np.searchsorted(pts,b)]; t+=list(lam); w+=[1.0]*len(lam)
        q=8; t+=list(a+(np.arange(q)+.5)*(b-a)/q); w+=[fill/q]*q
    for a,b in ((-3*W,0),(W,4*W)):
        q=b-a; t+=list(a+np.arange(q)+.5); w+=[d]*q
    t=np.array(t); w=np.array(w); r=L*ell(t,e1)
    xs=np.concatenate([rng.uniform(0.1*W,0.9*W,size=150),xc[np.argsort(-lc)[:25]],xc[np.argsort(-lc)[:25]]+rng.uniform(-100,100,25)])
    S=np.array([np.sum(w*rhof((x-t)/r)/r) for x in xs])/math.pi/d
    print("L=%2d e1=%.3f cells=%d bad=%d ell max %.0f  S/(pi d): min %.3f max %.3f mean %.3f"%(L,e1,len(cells),bad,ell(xc,e1).max(),S.min(),S.max(),S.mean()),flush=True)
