# Curated by Paata Ivanisvili : exact resampling of an LP data file (W, js, ell) on a k times finer lattice (rows: chord+d*ell; heights: W*v, ell*v linear)
import numpy as np,sys
R=int(sys.argv[1]);Mr=int(sys.argv[2]);Mp=int(sys.argv[3]);k=int(sys.argv[4]); nr=Mr*R+1
a=np.fromfile(sys.argv[5],float); W=a[:nr*(R+1)].reshape(nr,R+1); ell=a[nr*(R+1)+nr-1:].reshape(nr-1,R+1)
v=1+np.arange(R+1)/R; v2=1+np.arange(k*R+1)/(k*R)
def rs(Z): return np.array([np.interp(v2,v,z*v)/v2 for z in Z])
W=rs(W); ell=rs(ell)
X=np.array([2.0**-(i//R)*(1-(i%R)/(2*R)) for i in range(nr)])
W2=[];e2=[]
for i in range(nr-1):
    for j in range(k):
        t=X[i]+(X[i+1]-X[i])*j/k; w=j/k
        W2.append((1-w)*W[i]+w*W[i+1]+(X[i]-t)*(t-X[i+1])*ell[i]); e2.append(ell[i])
W2.append(W[-1]); W2=np.array(W2)*(1+1e-14); e2=np.array(e2)
f=open(sys.argv[6],'wb'); W2.tofile(f); np.zeros(len(e2)).tofile(f); e2.tofile(f); f.close(); print(W2.shape,e2.shape)
