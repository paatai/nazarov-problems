# Curated by Paata Ivanisvili
# Numerical sanity checks on the grid function g (d = 1, Q = 2, output of gn.cpp); no proof depends on them.
import numpy as np, sys
N=int(sys.argv[1]); fn=sys.argv[2]; L=float(sys.argv[3]); h=L/N; Q=2.
g=np.fromfile(fn).reshape(N+1,N+1); x=np.arange(N+1)*h; D=np.diag(g)
j0=int(np.argmax(D<1e-7)); C=x[j0]; print('grid N=%d, vertex C ~ %.3f'%(N,C))
# supermodularity, monotonicity
rng=np.random.default_rng(0)
i=rng.integers(1,120*N//320,200000); j=rng.integers(1,120*N//320,200000); k=rng.integers(1,20,200000); l=rng.integers(1,20,200000)
s=g[i+k,j+l]+g[i,j]-g[i+k,j]-g[i,j+l]; print('supermodularity: min %.1e'%s.min())
s=g[i,j]-g[i+k,j+k]; print('monotone along diagonals: min %.1e'%s.min(), ' D convex: min %.1e'%np.diff(D[1:],2).min())
# profile p above the vertex
b=x[j0+2:]; p=-g[j0,j0+2:]/(b-C); z=1/C-1/b; print('p/zeta nonincreasing: max increase %.1e'%np.diff(p/z).max(), ' p nondecreasing: min %.1e'%np.diff(p).min())
m=0
for q in range(0,len(b),7):
    J=j0+2+q; aa=np.arange(j0,J); m=max(m,np.abs(g[aa,J]+p[q]*(x[J]-x[aa])).max())
print('affine in a on [C,b]: max error %.1e'%m)
# exact grid test of ray-convexity: second differences along multiples m z of grid points z
w=9.; bad=None
for i in range(1,N//3):
    for j in range(i,N//3):
        M=N//j
        if M<3: continue
        ii=i*np.arange(0,M+1); jj=j*np.arange(0,M+1); v=g[ii,jj]; d2=np.diff(v,2).min()
        if d2<w: w=d2; bad=(i*h,j*h)
print('ray-convexity on multiples of grid points: min second difference %.2e at z='%w,bad)
