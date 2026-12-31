# Curated by Paata Ivanisvili
# Exploration: flat cells with m = trigonometric polynomial (classes FlatM, LM from the repository, targets/constant-maximal-sections-2/code_A/flat_cell*.py); continuation in the cut-off K.
import numpy as np, sys, time
from flat_cell_m import FlatM
from flat_cell import LM
from multiprocessing import Pool
CACHE={}
def getF(N,lat,J,sigma):
    k2=(0,1) if lat=='sq' else (-0.5,np.sqrt(3)/2); key=(N,lat,J,sigma)
    if key not in CACHE: CACHE[key]=FlatM(N,(1,0),k2,sigma,J)
    return CACHE[key]
def job(a):
    lat,J,sd,sigma,Ns=a; F=getF(Ns[0],lat,J,sigma); rng=np.random.default_rng(sd)
    c=rng.normal(size=F.n)*np.exp(-F.hl/(1+2*rng.random()))/F.hl; c/=np.sqrt(2*np.sum(F.hl**2*c**2)); fs=[]
    try:
        c,f,m,E=LM(F,c,it=400); fs.append(f)
        for N in Ns[1:]:
            if fs[-1]>CUT.get(N,1e9): return (fs[-1],sd,fs,None,None)
            G=getF(N,lat,J,sigma); d=np.zeros(G.n); pos={tuple(h):i for i,h in enumerate(F.H)}
            for i,h in enumerate(G.H):
                j=pos.get(tuple(h)); 
                if j is not None: d[i]=c[j]
            c,f,m,E=LM(G,d,it=400); F=G; fs.append(f)
    except Exception as e: return (np.inf,sd,fs,None,None)
    F.resid(c); spec=[np.sqrt(2*np.sum((F.hl**2*c**2)[(F.hl>q)&(F.hl<=q+1)])) for q in range(Ns[-1])]
    return (f,sd,fs,spec,F.mu.copy())
if __name__=="__main__":
    lat=sys.argv[1]; D=int(sys.argv[2]); seeds=int(sys.argv[3]); Ns=[int(x) for x in sys.argv[4].split(',')]; J=(D-1)//2; s0=int(sys.argv[5]) if len(sys.argv)>5 else 0
    CUT={}; t=time.time()
    with Pool(8) as p: res=p.map(job,[(lat,J,sd,1.0,Ns[:2]) for sd in range(s0,s0+seeds)],chunksize=1)
    res.sort(key=lambda r:r[0]); best=[r[1] for r in res[:8]]; print(lat,"deg m",D,"first stage best:",[("%.1e"%r[0],r[1]) for r in res[:8]],"%.0fs"%(time.time()-t),flush=True)
    with Pool(8) as p: res=p.map(job,[(lat,J,sd,1.0,Ns) for sd in best],chunksize=1)
    res.sort(key=lambda r:r[0])
    for r in res[:4]: print("  seed",r[1],"K=",Ns,"f=",["%.1e"%x for x in r[2]],"\n     |grad g| by shells:"," ".join("%.0e"%x for x in (r[3] or [])),"\n     m coefficients (cos,sin):",None if r[4] is None else np.round(r[4],3).tolist(),flush=True)
    print("  time %.0fs"%(time.time()-t),flush=True)
