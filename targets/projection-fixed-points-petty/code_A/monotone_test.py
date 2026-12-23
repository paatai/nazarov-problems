# Property (M) for an unconditional body K in R^3: h_K(r cos t, r sin t, n3) is nonincreasing in t in [0,pi/2]  <=>  n1*y2 <= n2*y1 (y = boundary point with normal n).
# Claim U (to be tested): (M) for K implies (M) for Pi^2 K. Test bodies: Minkowski sums of unconditional ellipsoids with a1 >= a2 (each has (M)).
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def fK(n,A):           # n: (...,3) unit, A: (J,3) squared semi-axes; det of D^2 h on the tangent plane
    H=np.zeros(n.shape[:-1]+(3,3))
    for a in A:
        h=np.sqrt((n*n*a).sum(-1)); An=n*a
        H-= (An[...,:,None]*An[...,None,:])/h[...,None,None]**3
        for i in range(3): H[...,i,i]+=a[i]/h
    t=np.trace(H,axis1=-2,axis2=-1); return 0.5*(t*t-(H*H).sum((-1,-2)))
nt,nph,M=80,96,240
x,wx=np.polynomial.legendre.leggauss(nt); x=(x+1)/2; wx=wx/2; p,wp=np.polynomial.legendre.leggauss(nph); p=(p+1)*np.pi/4; wp=wp*np.pi/4   # octant grid for w
W=np.array([[np.sqrt(1-z*z)*np.cos(q),np.sqrt(1-z*z)*np.sin(q),z] for z in x for q in p]); wW=np.outer(wx,wp).ravel()
e1=np.cross(W,[[0.3,0.5,0.8]]); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(W,e1); an=np.pi*(np.arange(M)+0.5)/M
V=np.cos(an)[None,:,None]*e1[:,None,:]+np.sin(an)[None,:,None]*e2[:,None,:]
signs=np.array([[a,b,1] for a in (1,-1) for b in (1,-1)])
tt=np.linspace(0.05,0.95,13)*np.pi/2; X=np.array([[np.sin(u)*np.cos(t),np.sin(u)*np.sin(t),np.cos(u)] for u in tt for t in tt])
def defect(A):
    f=fK(V,A); w=2*np.pi/M; E11=(f*np.cos(an)**2).sum(1)*w; E22=(f*np.sin(an)**2).sum(1)*w; E12=(f*np.sin(an)*np.cos(an)).sum(1)*w
    F=E11*E22-E12**2; y=np.zeros((len(X),3))
    for s in signs:
        Ws=W*s; S=np.sign(X@Ws.T); y+=S@(Ws*(F*wW)[:,None])   # factor irrelevant
    h=(X*y).sum(1); return (X[:,0]*y[:,1]-X[:,1]*y[:,0])/h     # should be <= 0
worst=-9
for tr in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
    J=rng.integers(2,5); a=np.exp(rng.uniform(-2.2,2.2,(J,3))); a[:,:2]=np.sort(a[:,:2],axis=1)[:,::-1]
    if rng.random()<0.6: a[1:,1]=a[1:,0]                          # most summands of revolution about e3
    A=a*a*np.exp(rng.uniform(-3,3,(J,1))); d=defect(A); 
    if d.max()>worst: worst=d.max(); arg=(np.sqrt(A).round(4).tolist(), X[d.argmax()].round(3).tolist(), float(d.min()))
print('max of (x1 y2 - x2 y1)/h over all tests:',worst,'at',arg)
