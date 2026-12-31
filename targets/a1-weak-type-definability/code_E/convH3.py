# Curated by Paata Ivanisvili
# F of outE8.cpp / outE_parallel.cpp -> input of certup.cpp (upper_certificate_E.md, 5.1).
# t >= t1 := first node above 2^-7: F~ = F-e(u)l_V(v) (Step 2); t <= t1: E* = E1+v[-c1(t-u1)_+ +10(t-2^-7)_+^2] (Step 3), with margins for the polygon in v and in t; at t1 the larger value.
# V: last argument = integer KV (V = 2^-(q+KV) for cells in (2^-q-1,2^-q], last cell 2^-8) or a text file with lines "u_lo u_hi V" (blocks of V(u) of verify_full_S.cpp; in a cell the smallest V that occurs is used).
# convH3.py in.bin out.bin Mrows Mp KV|file
import numpy as np,struct,sys
b=open(sys.argv[1],'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); R=M; Mr=int(sys.argv[3]); Mp=int(sys.argv[4]); arg=sys.argv[5]; c1=2.76; u1=2.0**-15; nr=Mr*R+1; s=2.0**-7; t1=s*(1+1.0/R)
def node(v):
    j=np.searchsorted(x,v*(1-1e-12)); assert abs(x[j]-v)<1e-13*v; return j
cols=[node(2.0**-Mp*(1+r/R)) for r in range(R+1)]; xd=np.array([2.0**(-(i//R))*(1-(i%R)/(2*R)) for i in range(nr)])
def lam(V,v):
    if v>=V: return 0.0
    if v>=V/2: return (V-v)/v
    return lam(V,2*v)+1
blocks=None
if not arg.isdigit(): blocks=[tuple(map(float,l.split()[:3])) for l in open(arg) if l.strip() and l[0] not in '#C']
def Vc(i):   # cell [xd[i+1],xd[i]]
    if blocks is None: return 2.0**-8 if i==0 else 2.0**-(int(np.floor(-np.log2(xd[i])+1e-12))+int(arg))
    lo,hi=xd[i+1],xd[i]; v=[V for a,c,V in blocks if a<hi*(1-1e-13) and c>lo*(1+1e-13)]; cov=sum(max(0,min(hi,c)-max(lo,a)) for a,c,V in blocks); assert v and cov>(hi-lo)*(1-1e-9),("cell not covered",lo,hi); return min(v)
i1=int(np.argmin(abs(xd-t1))); assert abs(xd[i1]-t1)<1e-15
Vcell=[Vc(i) if i<i1 else None for i in range(nr-1)]; D=[xd[i]-xd[i+1] for i in range(nr-1)]; vs=x[cols]; assert min(Vcell[:i1])>=2*vs[0]*(1-1e-12)
W=np.zeros((nr,R+1)); ell=np.zeros((nr-1,R+1)); worst=1e9
for i in range(nr):
    t=xd[i]; Wx=np.array([t*(1-t)*(-np.log2(v))+t*(-np.log2(t))-c1*max(0.,t-u1)+10*max(0.,t-s)**2 for v in vs])+0.25*t/M**2   # polygon error in v: (D_v^2/8)/(v ln2) <= v/(8 M^2 ln2)
    if i<=i1:
        a=node(t); d=max(D[i-1] if i>0 else 0, D[i]); e=1.0001*d*d/4; V=min(Vcell[k] for k in (i-1,i) if 0<=k<i1); w=F[a,cols]/vs-e*np.array([lam(V,v) for v in vs])
        if t<=2*s: worst=min(worst,np.min((Wx-w)/t))
        W[i]=w if i<i1 else np.maximum(w,Wx)
    else: W[i]=Wx
for i in range(nr-1):
    if i<i1: ell[i]=[lam(Vcell[i],v) for v in vs]
    else: ell[i]=[-np.log2(v)+1/(2*xd[i+1]*np.log(2)) for v in vs]
W=W*(1+1e-15)+1e-15; ell*=1+1e-14
f=open(sys.argv[2],'wb'); W.tofile(f); np.zeros(nr-1).tofile(f); ell.tofile(f); f.close(); print("rows",nr,"R",R,"V",arg,"smallest V %.3e"%min(Vcell[:i1]),"ring margin (E*-F~)/(uv) min %.4f"%worst)
