# Curated by Paata Ivanisvili
# decisive comparison: certified upper function F (constructor E, h32.bin, h64.bin) against my lower bound of h (full.cpp, mode 1)
import numpy as np,struct,sys
P=sys.argv[1]+'/'   # folder targets/a1-weak-type-definability
def their(fn):
    b=open(fn,'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); return M,x,F
def mine(fn):
    f=open(fn); n,R,L=f.readline().split(); n=int(n);R=int(R); d=np.array([float(z) for z in f]).reshape(n+1,n+1); return n,R,d
A=lambda u:u*(1-u)
for fF in ('code_E/h32.bin','code_E/h64.bin','code_A/h96.bin'):
    M,x,F=their(P+fF)
    for fm in ('outer_R16.txt','outer_R32.txt'):
        n,R,d=mine(fm); u=2.0**(-np.arange(n+1)/R)
        # my h at my nodes; F bilinear between its nodes
        h=np.array([[ (d[i,j]+A(u[i])*j/R)*u[j] for j in range(n+1)] for i in range(n+1)])
        ii=[i for i in range(1,min(n,8*R)) ]
        FI=np.zeros((n+1,n+1)); rows=np.array([[np.interp(v,x,F[a]) for v in u] for a in range(len(x))])
        for j in range(n+1): FI[:,j]=np.interp(u,x,rows[:,j])
        D=(FI-h)/(u[:,None]*u[None,:]); sub=D[1:8*R,1:8*R]; k=np.unravel_index(sub.argmin(),sub.shape)
        print(fF,'M=%d'%M,fm,"min (F-h)/(uv) = %.3e at u=%.4f v=%.4f"%(sub.min(),u[k[0]+1],u[k[1]+1]),"; S at (2^-i,2^-6), F / mine:"," ".join("%.5f/%.5f"%(FI[i*R,6*R]*64-A(2.0**-i)*6,d[i*R,6*R]) for i in (1,2,3,4)))
