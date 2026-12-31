# Curated by Paata Ivanisvili
import numpy as np,struct,sys
# out: format of outup (W, js, ell) for certup; usage conv.py in.bin out.bin Mrows Mp
b=open(sys.argv[1],'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); R=M; Mr=int(sys.argv[3]); Mp=int(sys.argv[4]); nr=Mr*R+1
idx=lambda q,r: n-1-(q*R)+r   # node 2^-q(1+r/R), r=0..R  (r counts upward in steps of the octave above): x=2^-q*(1+r/R)
def node(v):
    j=np.searchsorted(x,v*(1-1e-12)); assert abs(x[j]-v)<1e-13*v; return j
cols=[node(2.0**-Mp*(1+r/R)) for r in range(R+1)]
rows=[n-1-i for i in range(nr)]
W=F[np.ix_(rows,cols)]/x[cols][None,:]*(1+1e-15)
ell=np.zeros((nr-1,R+1))
for i in range(nr-1):
    uh=x[rows[i]]; q=int(np.floor(-np.log2(uh)+1e-12)); V=2.0**-(q+3)
    for r in range(R+1):
        v=x[cols[r]]; k=0; s=0.0; y=v
        # l(x)=l(2x)/2+x
        def L(v):
            if v>=V: return 0.0
            if v>=V/2: return V-v
            return .5*L(2*v)+v
        ell[i,r]=L(v)/v*(1+1e-14)
f=open(sys.argv[2],'wb'); W.tofile(f); np.zeros(nr-1).tofile(f); ell.tofile(f); f.close(); print("rows",nr,"R",R)
