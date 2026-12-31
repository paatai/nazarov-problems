# Curated by Paata Ivanisvili
# The function F~ of (3.1) of the level 2 input (file h64.bin) as data for lpub2.cpp, with V(u) = f * 2^(-q-3) for 2^(-q-1) < u <= 2^(-q); below 2^-7(1+1/64) the explicit function E_*.
import numpy as np, math, sys
P='/tmp/n27D/blind2/'; M=64; lev=15; v=np.array([2.0**-lev*(0.5+k/(2.0*M)) for k in range(M+1)]); lk=-np.log2(v); fac=float(sys.argv[1])
f=open('/tmp/n27D/un/h64.bin','rb'); n,m=np.fromfile(f,dtype=np.int32,count=2); x=np.fromfile(f,dtype=np.float64,count=n); F=np.fromfile(f,dtype=np.float64,count=n*n).reshape(n,n); f.close()
F=np.maximum(F,F.T); D=np.zeros(n); D[1:]=x[1:]-x[:-1]; D[1:-1]=np.maximum(D[1:-1],x[2:]-x[1:-1]); e=1.0001*D*D/4; g=x*(1-x)+e
pos={float(w):i for i,w in enumerate(x)}
def val(i,w):      # F(x_i,w)/w for small w: halving with the exact growth (F2)
    k=0; q=-math.floor(math.log2(x[i])) if x[i]<1 else 0
    q=0
    while x[i]<=2.0**-(q+1): q+=1
    V=2.0**-(q+3) if x[i]<1 else 2.0**-6
    z=w
    while 2*z<=V: z*=2; k+=1
    return F[i,pos[z]]/z+k*g[i]
def lV(W,t):
    if t>=W: return 0.0
    add=0.0; mm=1.0
    while 2*t<=W: add+=t*mm; t*=2; mm/=2
    return add+mm*(W-t)
C=[]; i0=pos[2.0**-7*(1+1/64.)]
for i in range(n-2,i0-1,-1):
    q=0
    while x[i+1]<=2.0**-(q+1): q+=1
    V=fac*2.0**-(q+3); l=np.array([lV(V,w)/w for w in v])
    C.append((x[i],x[i+1],np.array([val(i,w) for w in v])-e[i]*l,np.array([val(i+1,w) for w in v])-e[i+1]*l,l))
mg=1/(4.0*M*M); Es=lambda t:-t*math.log2(t)+t*(1-t)*lk-2.76*max(0.0,t-2.0**-15)+10*max(0.0,t-2.0**-7)**2
t=float(x[i0]); T=[t]+[2.0**-q*(1-i/128.0) for q in range(7,13) for i in range(64) if 2.0**-q*(1-i/128.0)<t]+[2.0**-13]
for hi,lo in zip(T[:-1],T[1:]): C.append((lo,hi,Es(lo)+lo*mg,Es(hi)+hi*mg,lk+1/(2*lo*math.log(2))))
with open(P+'d_F%g.txt'%fac,'w') as G:
    G.write('%d %d %d\n'%(M,lev,len(C)))
    for ca,cb,a,b,bb in C:
        G.write('%.17g %.17g\n'%(ca,cb))
        for r in (a,b,bb): G.write(' '.join('%.17g'%w for w in r)+'\n')
