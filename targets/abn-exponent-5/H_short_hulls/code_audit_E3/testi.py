# Curated by Paata Ivanisvili : test of the interval levels against lev3.h and exact cases
import ctypes,numpy as np,time,subprocess,os
if not os.path.exists('their/lib3.so'):
    open('their/lib3.c','w').write('#include "lev3.h"\ndouble lv(int n,const double*L,const double*G,int i){double w[4];lev(n,L,G,w);return w[i];}\n'); subprocess.run('gcc -O2 -shared -fPIC -o lib3.so lib3.c -lm',shell=True,cwd='their')
A=ctypes.CDLL('./libilev.so').ilev; B=ctypes.CDLL('./their/lib3.so').lv
for f in (A,B): f.restype=ctypes.c_double
def call(f,L,G,i): return f(len(L),(ctypes.c_double*len(L))(*L),(ctypes.c_double*max(1,len(G)))(*(G or [0.])),i)
print('one interval (exact 1):',repr(call(A,[1.],[],0)))
rng=np.random.default_rng(1); worst=[-9,9]; t=0; N=4000
for _ in range(N):
    n=rng.integers(2,4); L=np.exp(rng.uniform(np.log(1e-4),0,n)); L/=L.sum(); G=np.exp(rng.uniform(np.log(1e-7),np.log(1.),n-1)); i=int(rng.integers(0,n)); t0=time.time(); a=call(A,list(L),list(G),i); t+=time.time()-t0; b=call(B,list(L),list(G),i); r=a/b-1; worst=[max(worst[0],r),min(worst[1],r)]
print('relative excess of the rigorous upper bound over lev3.h: max %.2e min %.2e ; %.0f us per call'%(worst[0],worst[1],t/N*1e6))
