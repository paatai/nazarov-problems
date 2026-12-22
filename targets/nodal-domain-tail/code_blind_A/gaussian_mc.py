"""Additive planar field F(x,y)=g1(x)+g2(y), stationary Gaussian moving averages with oscillating covariances and different second
spectral moments. Exploration from random points; P(max(|I|,|J|)>R) and local exponents. Evidence only (slow logarithmic convergence)."""
import numpy as np, subprocess, os, tempfile
rng=np.random.default_rng(11)
dt=0.1; n=2**23                      # length 8.4e5 per axis; the search stops at distance 3e4
def field(q,seed):
    r=np.random.default_rng(seed); t=(np.arange(n)-n//2)*dt
    k=q(t); k/=np.sqrt((k**2).sum())
    w=r.standard_normal(n)
    return np.fft.irfft(np.fft.rfft(w)*np.fft.rfft(np.fft.ifftshift(k)),n).astype(np.float32)
q1=lambda t:np.cos(1.7*t)*np.exp(-t**2/2); q2=lambda t:(1-t**2)*np.exp(-t**2/2.5)
src=r'''
#include <cstdio>
#include <vector>
#include <random>
#include <cmath>
int main(int c,char**v){long n=atol(v[1]);long N=atol(v[2]);std::vector<float>a(n),b(n);FILE*f=fopen(v[3],"rb");if(fread(a.data(),4,n,f)!=(size_t)n)return 1;fclose(f);
f=fopen(v[4],"rb");if(fread(b.data(),4,n,f)!=(size_t)n)return 1;fclose(f);std::mt19937_64 g(atol(v[5]));long lo=n/4,cap=300000;
std::vector<long>cnt(64,0);long tot=0;
for(long s=0;s<N;s++){long x=lo+g()%(n/2),y=lo+g()%(n/2);float M=a[x],m=-b[y];if(M<=m){M=b[y];m=-a[x];/* use -F */
  long xl=x,xr=x,yl=y,yr=y;for(;;){long o1=xl+0,o2=xr,o3=yl,o4=yr;while(yr-y<cap&&b[yr+1]>m){yr++;M=std::max(M,b[yr]);}while(y-yl<cap&&b[yl-1]>m){yl--;M=std::max(M,b[yl]);}
  while(xr-x<cap&&-a[xr+1]<M){xr++;m=std::min(m,-a[xr]);}while(x-xl<cap&&-a[xl-1]<M){xl--;m=std::min(m,-a[xl]);}if(o1==xl&&o2==xr&&o3==yl&&o4==yr)break;}
  double d=std::max(xr-xl,yr-yl)*0.1;tot++;for(int k=0;k<40;k++)if(d>std::pow(10.0,k*0.25))cnt[k]++;}
 else{long xl=x,xr=x,yl=y,yr=y;for(;;){long o1=xl,o2=xr,o3=yl,o4=yr;while(xr-x<cap&&a[xr+1]>m){xr++;M=std::max(M,a[xr]);}while(x-xl<cap&&a[xl-1]>m){xl--;M=std::max(M,a[xl]);}
  while(yr-y<cap&&-b[yr+1]<M){yr++;m=std::min(m,-b[yr]);}while(y-yl<cap&&-b[yl-1]<M){yl--;m=std::min(m,-b[yl]);}if(o1==xl&&o2==xr&&o3==yl&&o4==yr)break;}
  double d=std::max(xr-xl,yr-yl)*0.1;tot++;for(int k=0;k<40;k++)if(d>std::pow(10.0,k*0.25))cnt[k]++;}}
for(int k=0;k<22;k++)printf("%d %ld %ld\n",k,cnt[k],tot);}
'''
d=tempfile.mkdtemp(); open(d+'/e.cpp','w').write(src); subprocess.check_call(['g++','-O2','-o',d+'/e',d+'/e.cpp'])
C=np.zeros(22); T=0
for rep in range(6):
    field(q1,100+rep).tofile(d+'/a.bin'); field(q2,200+rep).tofile(d+'/b.bin')
    out=subprocess.check_output([d+'/e',str(n),'20000',d+'/a.bin',d+'/b.bin',str(rep)]).decode().split('\n')
    for l in out:
        if l: k,c,t=map(int,l.split()); C[k]+=c
    T+=t
p=C/T
for k in range(2,16,2): print(f"R=10^{k*0.25:.2f}: P={p[k]:.5f}  local exponent {-(np.log10(p[k+2])-np.log10(p[k]))/0.5:.3f}")
