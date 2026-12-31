# Curated by Paata Ivanisvili
# Data files for the blind reader's solver lpub2.cpp: (a) S = 0, (b) S = t log2(1/t), (c) the function Phi of the constructors (phi.bin, the datum of upper_inner.cpp)
import numpy as np, math
P='/tmp/n27D/blind2/'; M=64; lev=15; v=np.array([2.0**-lev*(0.5+k/(2.0*M)) for k in range(M+1)]); lk=-np.log2(v)
def out(fn,cells):
    with open(P+fn,'w') as G:
        G.write('%d %d %d\n'%(M,lev,len(cells)))
        for ca,cb,a,b,bb in cells:
            G.write('%.17g %.17g\n'%(ca,cb))
            for r in (a,b,bb): G.write(' '.join('%.17g'%q for q in r)+'\n')
A=lambda t:t*(1-t)
g=[1.0]
while g[-1]>2.0**-13*1.0000001:
    q=len(g)-1; e=q//64; r=q%64; r+=1
    if r==64: e+=1; r=0
    g.append(2.0**-e*(1-r/128.0))
S0=[]; S1=[]; L=lambda t: t*math.log2(1/t) if t<1 else 0.0
for hi,lo in zip(g[:-1],g[1:]):
    S0.append((lo,hi,A(lo)*lk,A(hi)*lk,lk)); S1.append((lo,hi,L(lo)+A(lo)*lk,L(hi)+A(hi)*lk,lk+1/(2*lo*math.log(2))))
out('d_S0.txt',S0); out('d_S1.txt',S1)
f=open('/tmp/n27D/strict/phi.bin','rb'); N=int(np.fromfile(f,dtype=np.int32,count=1)[0]); ld=np.longdouble
y=np.fromfile(f,dtype=ld,count=N); B=np.fromfile(f,dtype=ld,count=N*N).reshape(N,N); V=np.fromfile(f,dtype=ld,count=N); f.close()
idx=[int(np.argmin(abs(y-w))) for w in v]; assert max(abs(float(y[i]-w)) for i,w in zip(idx,v))==0
def lV(W,t):
    if W<=0 or t>=W or t<=0: return 0.0
    add=0.0; m=1.0
    while 2*t<=W: add+=t*m; t*=2; m/=2
    return add+m*(W-t)
cs=int(np.argmax(V>0)); mg=1/(4.0*M*M)
def Es(t): return -t*math.log2(t)+t*(1-t)*lk-2.76*max(0.0,t-2.0**-15)+10*max(0.0,t-2.0**-7)**2
C=[]
for c in range(N-2,cs-1,-1):
    a=np.array([float(B[c,j]) for j in idx])/v; b=np.array([float(B[c+1,j]) for j in idx])/v
    if c==cs: a=Es(float(y[c]))+float(y[c])*mg
    C.append((float(y[c]),float(y[c+1]),a,b,np.array([lV(float(V[c]),w)/w for w in v])))
t=float(y[cs]); T=[t]+[2.0**-q*(1-i/128.0) for q in range(7,13) for i in range(64) if 2.0**-q*(1-i/128.0)<t]+[2.0**-13]
for hi,lo in zip(T[:-1],T[1:]): C.append((lo,hi,Es(lo)+lo*mg,Es(hi)+hi*mg,lk+1/(2*lo*math.log(2))))
out('d_phi.txt',C); print('N',N,'t*',t,'cells',len(C),len(S0))
