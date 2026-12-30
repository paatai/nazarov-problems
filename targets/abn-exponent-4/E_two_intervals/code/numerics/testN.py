# Curated by Paata Ivanisvili
# sanity test of the transplantation bound (N): th(xi) <= |S| u_{Sigma_1}(xi) + omega(xi) H, xi in Sigma_1, H = max over Sigma_2 of th;  exact heights, units pi, T=|S||Sigma|
import sys, math, numpy as np, time
from flint import ctx
from heights2 import heights
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); s=math.sqrt(T); ctx.prec=int(260+10*T); t0=time.time(); W=[]
while time.time()-t0<float(sys.argv[3]):
    M=int(rng.integers(1,5)); L=rng.dirichlet(np.ones(M)); g=np.exp(rng.uniform(math.log(.02),math.log(1.),M)); x=0; S=[]
    for i in range(M): S.append((x*s,(x+L[i])*s)); x+=L[i]+g[i]
    q=float(np.exp(rng.uniform(math.log(.05),math.log(.95)))); k=float(np.exp(rng.uniform(math.log(.02),math.log(1.)))); G=[(0.,(1-q)*s),((1-q+k)*s,(1+k)*s)]
    a=(1-q)/2; z=a*np.array([-.6,-.3,-.1,0,.1,.2,.35,.5,.7,.9]); y=np.linspace(.08,.92,9)*q; X=list((z+a)*s)+list((1-q+k+y)*s)
    th=heights(G,S,X)[:,0]; H=max(th[len(z):].max(),0); om=(2/math.pi)*np.arctan(np.sqrt((q+k)*(a+z)/((1+k)*(a-z)))); B=T*np.sqrt(a*a-z*z)+om*H; W.append(((th[:len(z)]-B).max(),H,th[:len(z)].max(),q,k,M))
W=np.array(W); i=W[:,0].argmax(); print('T',T,'runs',len(W),'max excess %.3f'%W[i,0],'(H %.2f, top %.2f, q %.2f k %.2f M %d)'%tuple(W[i,1:]),'median excess %.2f'%np.median(W[:,0]))
