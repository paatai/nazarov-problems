"""Additive planar field F(x,y) = g1(x)+g2(y), g_i stationary Gaussian moving averages (variance 1).
For many independent realizations and random starting points the exploration of the nodal domain is carried out; printed are
P(max(|I|,|J|) > R)*R^eta with standard errors taken over realizations, and local exponents.  Evidence only."""
import numpy as np, subprocess, tempfile, ctypes, sys
kind=sys.argv[1]; NREAL=int(sys.argv[2]); seed=int(sys.argv[3])
dt=0.1; n=2**19; cap=int(1.2e4/dt); NP=100
K={'pos':(lambda t:np.exp(-t**2/2),lambda t:np.exp(-t**2/4.5)),
   'neg':(lambda t:np.cos(1.7*t)*np.exp(-t**2/2),lambda t:(1-t**2)*np.exp(-t**2/2.5))}[kind]
t=(np.arange(n)-n//2)*dt
def ft(q):
    k=q(t); k=k/np.sqrt((k**2).sum()); return np.fft.rfft(np.fft.ifftshift(k))
k1,k2=ft(K[0]),ft(K[1]); rng=np.random.default_rng(seed)
src=r'''
#include <algorithm>
extern "C" void run(const float*a,const float*b,const long*xs,const long*ys,long N,long cap,double*out){
 for(long s=0;s<N;s++){long x=xs[s],y=ys[s];float M=a[x],m=b[y];if(M<=m){out[s]=-1;continue;}
  long xl=x,xr=x,yl=y,yr=y;bool stop=false;
  while(!stop){float M0=M;long c=0;
   while(xr-x<cap&&a[xr+1]>m){xr++;M=std::max(M,a[xr]);}while(x-xl<cap&&a[xl-1]>m){xl--;M=std::max(M,a[xl]);}
   float m0=m;while(yr-y<cap&&b[yr+1]<M){yr++;m=std::min(m,b[yr]);}while(y-yl<cap&&b[yl-1]<M){yl--;m=std::min(m,b[yl]);}
   stop=(m==m0)||(xr-xl>=cap)||(yr-yl>=cap);}
  out[s]=(double)std::max(xr-xl,yr-yl);}}
'''
d=tempfile.mkdtemp(); open(d+'/e.cpp','w').write(src); subprocess.check_call(['g++','-O2','-shared','-fPIC','-o',d+'/e.so',d+'/e.cpp'])
lib=ctypes.CDLL(d+'/e.so'); P=ctypes.c_void_p
eta=(5-np.sqrt(13+4*np.sqrt(5)))/2; RS=10**np.arange(0.5,4.01,0.25); acc=[]
for r in range(NREAL):
    g=[np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*k,n).astype(np.float32) for k in (k1,k2)]
    xs=rng.integers(2*cap,n-2*cap,NP); ys=rng.integers(2*cap,n-2*cap,NP)
    for s1 in (1,-1):                       # F and -F at the same points; exactly one of them is positive
        a=np.ascontiguousarray(s1*g[0]); b=np.ascontiguousarray(-s1*g[1]); out=np.empty(NP)
        lib.run(a.ctypes.data_as(P),b.ctypes.data_as(P),xs.ctypes.data_as(P),ys.ctypes.data_as(P),ctypes.c_long(NP),ctypes.c_long(cap),out.ctypes.data_as(P))
        if s1==1: h=(out[:,None]*dt>RS[None,:]).sum(0).astype(float)
        else: h+=(out[:,None]*dt>RS[None,:]).sum(0)
    acc.append(h/NP)                        # sum over both signs = P(diam G_0 > R)
acc=np.array(acc); p=acc.mean(0); se=acc.std(0)/np.sqrt(NREAL)
print(kind,"realizations",NREAL)
for i in range(0,len(RS)-2,2):
    dl=np.log10(acc[:,i].mean()/acc[:,i+2].mean())/0.5
    J=[np.log10(np.delete(acc[:,i],np.arange(b,NREAL,20)).mean()/np.delete(acc[:,i+2],np.arange(b,NREAL,20)).mean())/0.5 for b in range(20)]
    print(f"R=10^{np.log10(RS[i]):.2f}  P={p[i]:.4f}+-{se[i]:.4f}  P*R^eta={p[i]*RS[i]**eta:.4f}  local exponent to next line {dl:.4f}+-{np.std(J)*np.sqrt(19):.4f}")
print(f"R=10^{np.log10(RS[-1]):.2f}  P={p[-1]:.4f}+-{se[-1]:.4f}  P*R^eta={p[-1]*RS[-1]**eta:.4f}")
