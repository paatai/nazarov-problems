# Curated by Paata Ivanisvili
import numpy as np, math, sys, re, subprocess
# datum for (LP) from H-file and V blocks printed by solve2/dbgz (V per node file)
fn,vfile,out=sys.argv[1:4]; cp=float(sys.argv[4]); 
f=open(fn,'rb'); n,_=np.fromfile(f,dtype=np.int32,count=2); x=np.fromfile(f,dtype=np.float64,count=n); F=np.fromfile(f,dtype=np.float64,count=n*n).reshape(n,n); f.close()
V=dict((round(float(a)*2**40),float(b)) for a,b in (l.split() for l in open(vfile)))
s=2.0**-8; A=x*(1-x); g=np.zeros(n)
for i in range(1,n):
    if x[i]<=s: g[i]=x[i]
    else:
        D=x[i]-x[i-1]
        if i<n-1: D=max(D,x[i+1]-x[i])
        ee=(1+1e-4)*D*D/4
        if i==n-1: ee=0
        if i==n-2: ee=max(ee,(1+1e-4)*(1-x[i])**2)
        g[i]=A[i]+ee
iS=np.where(x==s)[0][0]; i2=np.where(x==2*s)[0][0]
for i in range(iS+1,i2): g[i]=s+(g[i2]-s)*(x[i]-s)/s
import os
e=g-A; is_=i2+int(os.environ.get('ISH','6'))
def lV(VV,v):
    if v>=VV or VV<=0: return 0.0
    m=1.0;t=0.0
    while v<VV/2: t+=m*v; v*=2; m*=0.5
    return t+m*(VV-v)
pos={u:k for k,u in enumerate(x)}; lev=13; j0=pos[2.0**-(lev+1)]; j1=pos[2.0**-lev]; vk=x[j0:j1+1]; M=len(vk)-1; lk=np.log2(1/vk)
Vn=np.zeros(n)
for i in range(is_,n): Vn[i]=V[round(x[i]*2**40)]
print('min V (corrected nodes)',Vn[is_:].min(),' data octave at',vk[-1])
node=lambda i:np.array([(F[i,j0+k]-e[i]*lV(Vn[i],vk[k]))/vk[k] for k in range(M+1)])
u2=float(sys.argv[5]); iu=pos[u2]; cells=[]; cmin=9
for i in range(n-2,iu-1,-1):
    Vc=max(Vn[i],Vn[i+1]); cells.append((x[i],x[i+1],node(i),node(i+1),np.array([lV(Vc,v)/v for v in vk])))
for i in range(iu,n):
    if x[i]>2*u2: break
    S=node(i)-A[i]*lk; cmin=min(cmin,(math.log2(1/x[i])-S/x[i]).min())
print('smallest c on the window [u2,2u2]: %.5f'%cmin); 
if cp<=0: cp=math.floor((cmin-1e-3)*1000)/1000
print('c used',cp)
t=u2
while t>2.0**-13:
    ta=t*2**(-1/64.); ff=lambda u: u*(math.log2(1/u)-cp)+u*(1-u)*lk
    cells.append((ta,t,ff(ta),ff(t),lk+1/(2*ta*math.log(2)))); t=ta
with open(out,'w') as G:
    G.write(f"{M} {lev} {len(cells)}\n")
    for ca,cb,a,b,bb in cells:
        G.write('%.17g %.17g\n'%(ca,cb)); 
        for r in (a,b,bb): G.write(' '.join('%.17g'%q for q in r)+'\n')
