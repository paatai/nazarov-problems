# Curated by Paata Ivanisvili
"""Random plane wave: probability that the nodal domain of a point near the origin reaches distance R
   (a) in the plane, (b) in the plane cut along the ray {y = 0, x >= 0}, (c) in the half-plane {y > 0}.
Floating point, illustration only.  Theorem 2 says that (b) tends to 0; for (a) this is the open question.
For comparison: critical percolation has the exponents 5/48 (plane), 1/6 (slit plane), 1/3 (half-plane)."""
import ctypes, subprocess, sys, time
import numpy as np
SRC = r"""
#include <stdlib.h>
/* breadth first search in the grid n x n (row j, column i), sign s; cut between rows m-1 and m for i>=m if cut=1; only rows >= m if half=1 */
double reach(const signed char*s,long n,double h,long i0,long j0,int cut,int half,int*q,unsigned char*seen){
  long m=n/2,a=0,b=0;for(long k=0;k<n*n;k++)seen[k]=0;
  signed char c=s[j0*n+i0];q[b++]=j0*n+i0;seen[j0*n+i0]=1;double best=0;
  while(a<b){long k=q[a++],i=k%n,j=k/n;double x=(i-m+0.5)*h,y=(j-m+0.5)*h,r=x*x+y*y;if(r>best)best=r;
    for(int d=0;d<4;d++){long i2=i+(d==0)-(d==1),j2=j+(d==2)-(d==3);if(i2<0||j2<0||i2>=n||j2>=n)continue;
      if(half&&j2<m)continue;
      if(cut&&i>=m&&((j==m-1&&j2==m)||(j==m&&j2==m-1)))continue;
      long k2=j2*n+i2;if(!seen[k2]&&s[k2]==c){seen[k2]=1;q[b++]=k2;}}}
  return best;}
"""
open('/tmp/slit.c', 'w').write(SRC)
subprocess.check_call(['cc', '-O3', '-march=native', '-shared', '-fPIC', '-o', '/tmp/slit.so', '/tmp/slit.c'])
lib = ctypes.CDLL('/tmp/slit.so'); lib.reach.restype = ctypes.c_double
S = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
RM, h, K = 100.0, 0.5, 420
n = int(round(2 * RM / h)); m = n // 2
x = (np.arange(n) - m + 0.5) * h
th = 2 * np.pi * (np.arange(K) + 0.37) / K                      # K > 2 pi RM is not needed: aliasing is J_K(|x|), |x| <= 2 sqrt2 RM
X, Y = np.exp(1j * np.outer(x, np.cos(th))), np.exp(1j * np.outer(x, np.sin(th)))
rng = np.random.default_rng(20261222)
q = np.zeros(n * n, np.int32); seen = np.zeros(n * n, np.uint8)
ptr = lambda a, t: a.ctypes.data_as(ctypes.POINTER(t))
Rs = np.array([5, 10, 20, 40, 80.0]); hit = np.zeros((3, len(Rs))); t0 = time.time(); var = 0
for k in range(S):
    a = rng.standard_normal(K) + 1j * rng.standard_normal(K)
    F = ((Y * a) @ X.T).real / np.sqrt(K)
    var += (F[::17, ::17]**2).mean()
    s = np.ascontiguousarray(np.where(F > 0, 1, -1).astype(np.int8))
    for c, (i0, j0, cut, half) in enumerate(((m - 3, m, 0, 0), (m - 3, m, 1, 0), (m - 1, m, 0, 1))):
        r = lib.reach(ptr(s, ctypes.c_byte), ctypes.c_long(n), ctypes.c_double(h), ctypes.c_long(i0), ctypes.c_long(j0), cut, half, ptr(q, ctypes.c_int), ptr(seen, ctypes.c_ubyte))
        hit[c] += np.sqrt(r) >= Rs
print('samples %d, mean of F^2 = %.3f, %.0f s' % (S, var / S, time.time() - t0))
print('R           ', '  '.join('%7d' % r for r in Rs), '   slope of log P in log R between 10 and 80')
for name, p in zip(('plane', 'slit plane', 'half-plane'), hit / S):
    print('%-12s' % name, '  '.join('%7.3f' % v for v in p), '   %.3f' % (np.log(p[1] / p[4]) / np.log(8)))
