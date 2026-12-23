import numpy as np
from scipy.special import ndtri
rng=np.random.default_rng(3); w=29/32; s2=2**.5
ph=lambda t: np.exp(-t*t/2)/np.sqrt(2*np.pi); I0=ph(ndtri(1/(2*w)))
J=lambda x: ph(ndtri((1-x)/w))/(2*I0)
Q=lambda x: 2/3*x*(1-x)*(4*s2-3+(12-8*s2)*x)
n=200000
a=np.sort(rng.uniform(.25,.5,(n,2)),1); b=np.sort(rng.uniform(33/64,.75,(n,2)),1)
sc=10**rng.uniform(-3,0,n); a[:,1]=a[:,0]+(a[:,1]-a[:,0])*sc; b[:,1]=b[:,0]+(b[:,1]-b[:,0])*sc
x1,x2,y1,y2=a[:,0],a[:,1],b[:,0],b[:,1]
low=(y1-x2)**2+np.minimum(J(y1),J(y2))**2-(2*Q((x1+y2)/2)-Q(x1))**2
g=np.linspace(0,1,9); m=np.full(n,np.inf)
for u in g:
    for v in g:
        x=x1+(x2-x1)*u; y=y1+(y2-y1)*v; m=np.minimum(m,(y-x)**2+J(y)**2-(2*Q((x+y)/2)-Q(x))**2)
print("printed bound minus sampled minimum: max",(low-m).max()," (positive would be a violation)")
wrong=(2*Q((x1+y2)/2)-Q(x1))<np.max([2*Q((x1+y1+(y2-y1)*v)/2)-Q(x1) for v in g],axis=0)-1e-12
print("sub-rectangles in which 2Q((x1+y2)/2)-Q(x1) is NOT the maximum of 2Q(c)-Q(x):",wrong.sum(),"of",n,"; smallest x2+y2 among them",(x2+y2)[wrong].min())
