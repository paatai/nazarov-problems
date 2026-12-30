# Curated by Paata Ivanisvili
import sys, numpy as np, test_B8 as T
def cantor(l,r):
    x=np.array([0.0])
    for _ in range(l): x=np.concatenate([x/r,x/r+1-1/r])
    X,Y=np.meshgrid(x,x); return (X+1j*Y).ravel()/np.sqrt(2)
N=int(sys.argv[2]); seeds=int(sys.argv[3]); T.rng=np.random.default_rng(int(sys.argv[1])); g=T.rng
z=g.normal(size=1200)+1j*g.normal(size=1200); geo=np.concatenate([[0],*[2.0**-k*np.exp(2j*np.pi*np.arange(7)/7) for k in range(1,40)]]); geo5=np.concatenate([[0],*[10.0**(-5*k)/2*np.exp(2j*np.pi*(np.arange(9)+.3*k)/9) for k in range(0,30)]])
sets={"circle":np.exp(2j*np.pi*np.arange(3000)/3000)/2,"segment":np.linspace(0,1,3000)+0j,"cantor3":cantor(5,3.),"cantor20":cantor(5,20.),"random":z/(2*np.abs(z).max()),"geometric":geo,"geo5":geo5}
W={}; PARS={'text':dict(),'small':dict(A=2000.,MM=20.),'clusters':dict(A=400.,MM=4.,clust=True)}
for name,K in sets.items():
    for tau,mode in [(1.0,"max"),(0.3,"rand"),(0.05,"near")]:
        for _ in range(seeds):
            x,M=T.leja(K,N,tau,mode); j=int(g.integers(0,max(1,N//2)))
            for par in [PARS[sys.argv[4]]]:
                r=T.run(x,M,-np.log(tau),j,**par)
                for k,v in r.items(): W[k]=v if k not in W else (min if k=='s3' else max)(W[k],v)
print("%s N=%d runs=%d "%(sys.argv[4],N,seeds*len(sets)*3)+" ".join("%s=%.3g"%kv for kv in W.items()))
