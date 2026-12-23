# Linearization of Claim U at a body K0 of revolution about e3: the operator D(Pi^2)_{K0} has the kernel kappa(x,n) = D^2h_L(w)[x*w,x*w] D^2h_K(n)[w*n,w*n]/|x*n| , w = x*n/|x*n| (cross products), L = Pi K0.
# On functions odd in n1 and in n2 the folded kernel is positive iff ke(th) = kappa(th)+kappa(th+pi) is nonincreasing in the azimuth difference th in (0,pi/2), for all polar angles of x and n.
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys
R=float(sys.argv[4]); rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3); M=int(sys.argv[3]); an=2*np.pi*(np.arange(M)+0.5)/M
def D2h(n,A):
    H=np.zeros(n.shape[:-1]+(3,3))
    for a in A:
        h=np.sqrt((n*n*a).sum(-1)); An=n*a; H-=(An[...,:,None]*An[...,None,:])/h[...,None,None]**3
        for i in range(3): H[...,i,i]+=a[i]/h
    return H
def fK(n,A):
    H=D2h(n,A); t=np.trace(H,axis1=-2,axis2=-1); return 0.5*(t*t-(H*H).sum((-1,-2)))
def kap(x,n,A):
    c=np.cross(x,n); s=np.linalg.norm(c,axis=1); w=c/s[:,None]; t1=np.cross(x,w); t2=np.cross(w,n)
    V=np.cos(an)[None,:,None]*x[:,None,:]+np.sin(an)[None,:,None]*t1[:,None,:]       # great circle w^perp; (v.t1)^2 = sin^2
    rL=(fK(V,A)*np.sin(an)**2).sum(1)*2*np.pi/M; rK=np.einsum('ij,ijk,ik->i',t2,D2h(n,A),t2); return rL*rK/s
th=np.linspace(0.02,np.pi/2-0.02,40); worst=0; arg=None
for tr in range(int(sys.argv[2]) if len(sys.argv)>2 else 200):
    J=rng.integers(1,4); a=np.exp(rng.uniform(-R,R,(J,2))); A=np.array([[p,p,q] for p,q in a*a])*np.exp(rng.uniform(-3,3,(J,1)))
    for _ in range(12):
        ax,b=rng.uniform(0.03,np.pi/2-0.03,2); x=np.tile([np.sin(ax),0,np.cos(ax)],(len(th),1)); n=np.array([[np.sin(b)*np.cos(t),np.sin(b)*np.sin(t),np.cos(b)] for t in th]); m=n*np.array([-1,-1,1])
        ke=kap(x,n,A)+kap(x,m,A); inc=np.diff(ke).max()/ke.max()
        if inc>worst: worst=inc; arg=(np.sqrt(A).round(4).tolist(),round(ax,3),round(b,3))
print('largest relative increase of ke between neighbouring angles:',worst,arg)
