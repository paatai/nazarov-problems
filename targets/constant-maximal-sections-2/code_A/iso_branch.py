# Curated by Paata Ivanisvili
# Galerkin branch: solve V_0=1, V_k=0 for k=4,...,J+1 with (J+1)/2 unknowns; monitor V_2/|R_2| as a function of the (real) multiplicity m.
import numpy as np, sys
from iso_lm import prob, lm
def solve(m,J,y=None,ns=30,seed=0):
    js,ks,A,mu,R,S=prob(m,J,0.0); n=len(js); idx=[0]+[i for i,k in enumerate(ks) if 4<=k<=J+1]; A2=A[idx]; rng=np.random.default_rng(seed); sols=[]
    starts=[y] if y is not None else [rng.normal(size=n)*js**(-rng.uniform(0,2.0)) for _ in range(ns)]
    for y0 in starts:
        q=y0 @ A2[0] @ y0; y0=y0/np.sqrt(abs(q)); y1,f=lm(y0,A2,it=200,big=1.0)
        if f<1e-18:
            y1=y1*np.sign(y1[0]); v=np.einsum('kij,i,j->k',A,y1,y1)
            if not any(np.abs(y1-t[0]).max()<1e-6 for t in sols): sols.append((y1,v[1],np.linalg.norm(v[1:])))
    sols.sort(key=lambda t:abs(t[1])); return js,sols
if __name__=="__main__":
    J=int(sys.argv[1])
    for m in [float(a) for a in sys.argv[2:]]:
        js,s=solve(m,J,ns=60)
        print(f"m={m} J={J}: {len(s)} solutions; V2/|R2| =", " ".join(f"{t[1]:.3f}" for t in s[:8]))
        for t in s[:3]: print("    y=",np.array2string(t[0][:8],precision=3,suppress_small=True,max_line_width=200),"res",f"{t[2]:.2e}")
