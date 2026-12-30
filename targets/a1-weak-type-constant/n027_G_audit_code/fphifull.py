# Curated by Paata Ivanisvili
# F_phi of the taut string (triangle version, Theorem E) against g on the whole grid. usage: fphi.py file Q
import numpy as np, sys
f=open(sys.argv[1],'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n); Q=float(sys.argv[2])
K=np.load(sys.argv[1]+'.full.npy'); t=K[:,0]; ph=K[:,1]; sg=K[:,2]; q=K[:,3]; c=t[-1]+ph[-1]/q[-1]
def PH(a): i=np.clip(np.searchsorted(t,a,side='right')-1,0,len(t)-1); return ph[i]-q[i]*(a-t[i]), sg[i]-q[i]**2*(a-t[i]), q[i]
def F(a,b):
    p,s,qq=PH(a); 
    if a<c and b<=a+p/qq: return p*p-(b-a)*s,'b'
    # zone a: largest max point of phi/(b-a) at a node
    r=ph/(b-t); k=np.flatnonzero(r>=r.max()*(1-1e-13)).max(); lam=sg[k]-ph[k]**2/(b-t[k]); return -lam*(b-a),'a'
D=np.diag(g); C=max(x[i] for i in range(n) if D[i]>1e-10)
wb=(-9,);wa=(-9,);wt=(-9,)
for i in range(1,n):
    for j in range(i,n):
        a,b=x[i],x[j]
        v,z=F(a,b); d=g[i,j]-v
        if a<b and b>2*c: continue
        if b<=c: wt=max(wt,(d,a,b))
        elif z=='b': wb=max(wb,(d,a,b))
        else: wa=max(wa,(d,a,b))
print("c %.5f C(grid) %.5f  max(g-F): triangle %.2e at (%.3f,%.3f); zone b, b>c: %.2e at (%.3f,%.3f); zone a: %.2e at (%.3f,%.3f)"%((c,C)+wt+wb+wa))
