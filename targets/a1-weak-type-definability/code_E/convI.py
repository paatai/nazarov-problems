# Curated by Paata Ivanisvili
# outE.cpp with INFL=1 -> input of certup.cpp: F~ = F-e(u)l1(v) for v<=u (exact growth, LEMMA_exact_growth_S.md). convI.py in.bin out.bin Mrows Mp
import numpy as np,struct,sys
b=open(sys.argv[1],'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); R=M; Mr=int(sys.argv[3]); Mp=int(sys.argv[4]); nr=Mr*R+1
def node(v):
    j=np.searchsorted(x,v*(1-1e-12)); assert abs(x[j]-v)<1e-13*v; return j
cols=[node(2.0**-Mp*(1+r/R)) for r in range(R+1)]; rows=[n-1-i for i in range(nr)]
def lam(V,v):
    if v>=V: return 0.0
    if v>=V/2: return (V-v)/v
    return lam(V,2*v)+1
def Vc(uh): return 2.0**-(int(np.floor(-np.log2(uh)+1e-12))+3)
Vcell=[Vc(x[rows[i]]) for i in range(nr-1)]
D=[x[rows[i]]-x[rows[i+1]] for i in range(nr-1)]
W=F[np.ix_(rows,cols)]/x[cols][None,:]; ell=np.zeros((nr-1,R+1)); vs=x[cols]
for i in range(nr):
    d=max(D[i-1] if i>0 else 0, D[i] if i<nr-1 else D[-1]); e=1.0001*d*d/4; V=min([Vcell[k] for k in (i-1,i) if 0<=k<nr-1])
    W[i]-=e*np.array([lam(V,v) for v in vs])
for i in range(nr-1): ell[i]=[lam(Vcell[i],v) for v in vs]
W=W*(1+1e-15)+1e-15; ell*=1+1e-14
f=open(sys.argv[2],'wb'); W.tofile(f); np.zeros(nr-1).tofile(f); ell.tofile(f); f.close(); print("rows",nr,"R",R)
