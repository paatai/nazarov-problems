# Curated by Paata Ivanisvili : make the far zone of a HOM file exact by lifting the base octave (V/2,V]
import numpy as np,struct,sys
b=open(sys.argv[1],'rb'); n,M=struct.unpack('ii',b.read(8)); x=np.fromfile(b,float,n); F=np.fromfile(b,float,n*n).reshape(n,n); QO=(n-2)//M; uo=8; js=1+(QO-uo)*M
d=np.diff(x); e=np.zeros(n)
for i in range(1,n):
    D=d[i-1] if i>1 else d[1]
    if i+1<n: D=max(D,d[i])
    e[i]=1.0001*D*D/4
s=2.0**-uo; g=x*(1-x)+e; k2=js+M; g2=g[k2]
for i in range(1,k2):
    g[i]=x[i] if x[i]<=s else s+(g2-s)/s*(x[i]-s)
mx=0; old=F.copy()
for i in range(js+1,n):
    q=int(np.floor(-np.log2(x[i])+1e-12)); k=6 if i==n-1 else q+3; jv=1+(QO-k)*M
    J=np.arange(jv-M+1,jv+1); base=F[i,J].copy(); r=1
    while J[-1]-r*M>=1:
        idx=J-r*M; ok=idx>=1; base[ok]=np.maximum(base[ok],2.0**r*F[i,idx[ok]]-r*g[i]*x[J[ok]]); r+=1
    F[i,J]=base; r=1
    while J[-1]-r*M>=1:
        idx=J-r*M; ok=idx>=1; F[i,idx[ok]]=2.0**-r*base[ok]+r*g[i]*x[idx[ok]]; r+=1
    m=(jv); F[:m+1,i]=F[i,:m+1]
print("largest lift (rel. to uv): %.2e, largest decrease %.2e"%(np.max((F-old)[1:,1:]/np.outer(x[1:],x[1:])),np.max((old-F)[1:,1:]/np.outer(x[1:],x[1:]))))
f=open(sys.argv[2],'wb'); f.write(struct.pack('ii',n,M)); x.tofile(f); F.tofile(f); f.close()
