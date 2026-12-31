# Curated by Paata Ivanisvili
# F of outE8.cpp -> input of certup.cpp (upper_certificate_E.md, 5.1). t>=2^-7: F~=F-e(u)l1(v) (Step 2), V_i = 2^-KV times the dyadic number q with x_i in (q/2,q]; last cell V=2^-8;
# t<=2^-7: E* = E1-c1 v(t-u1)_+ (Step 3), with margins for the polygon in v and in t.
# convH2.py in.bin out.bin Mrows Mp [KV]
import numpy as np,struct,sys
b=open(sys.argv[1],'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); R=M; Mr=int(sys.argv[3]); Mp=int(sys.argv[4]); KV=int(sys.argv[5]) if len(sys.argv)>5 else 5; c1=2.76; u1=2.0**-15; nr=Mr*R+1; s=2.0**-7
def node(v):
    j=np.searchsorted(x,v*(1-1e-12)); assert abs(x[j]-v)<1e-13*v; return j
cols=[node(2.0**-Mp*(1+r/R)) for r in range(R+1)]; xd=np.array([2.0**(-(i//R))*(1-(i%R)/(2*R)) for i in range(nr)])
def lam(V,v):
    if v>=V: return 0.0
    if v>=V/2: return (V-v)/v
    return lam(V,2*v)+1
def Vc(i): return 2.0**-8 if i==0 else 2.0**-(int(np.floor(-np.log2(xd[i])+1e-12))+KV)   # cell [xd[i+1],xd[i]]
Vcell=[Vc(i) for i in range(nr-1)]; D=[xd[i]-xd[i+1] for i in range(nr-1)]; vs=x[cols]
W=np.zeros((nr,R+1)); ell=np.zeros((nr-1,R+1)); worst=1e9
for i in range(nr):
    t=xd[i]; Wx=np.array([t*(1-t)*(-np.log2(v))+t*(-np.log2(t))-c1*max(0.,t-u1) for v in vs])+0.25*t/M**2   # polygon error in v: (D_v^2/8)/(v ln2) <= v/(8 M^2 ln2)
    if t>=s*(1-1e-12):
        a=node(t); d=max(D[i-1] if i>0 else 0, D[i] if i<nr-1 else D[-1]); e=1.0001*d*d/4; V=min([Vcell[k] for k in (i-1,i) if 0<=k<nr-1]); w=F[a,cols]/vs-e*np.array([lam(V,v) for v in vs])
        if t<=2*s: worst=min(worst,np.min((Wx-w)/t))
        W[i]=w if t>s*(1+1e-12) else np.maximum(w,Wx)
    else: W[i]=Wx
for i in range(nr-1):
    if xd[i+1]>=s*(1-1e-12): ell[i]=[lam(Vcell[i],v) for v in vs]
    else: ell[i]=[-np.log2(v)+1/(2*xd[i+1]*np.log(2)) for v in vs]
W=W*(1+1e-15)+1e-15; ell*=1+1e-14
f=open(sys.argv[2],'wb'); W.tofile(f); np.zeros(nr-1).tofile(f); ell.tofile(f); f.close(); print("rows",nr,"R",R,"KV",KV,"ring margin (E*-F~)/(uv) min %.4f"%worst)
