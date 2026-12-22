# Curated by Paata Ivanisvili
# Test of Lemma 5.1 (chain of discs) on random samples: G_i and H_i for all i  ==>  circuit of {F>0}.
# Random plane wave on a grid with triangular-lattice adjacency (6 neighbours), shifted by a level u so that the hypotheses are often satisfied.
# Discrete duality is exact for this adjacency: no crossing of {F<=0} from inside to outside  <=>  circuit of {F>0}.
import numpy as np, sys, time
from scipy.ndimage import label
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
T0=time.time(); budget=float(sys.argv[2]) if len(sys.argv)>2 else 60
st=np.array([[1,1,0],[1,1,1],[0,1,1]])
def crossing_components(S,cy,cx,r,R):
    """number of components of S in the discrete annulus r<=|x-c|<=R that touch the inner and the outer boundary"""
    n=int(np.ceil(R))+2
    y0,x0=int(round(cy))-n,int(round(cx))-n
    sub=S[y0:y0+2*n+1,x0:x0+2*n+1]
    yy,xx=np.mgrid[y0:y0+2*n+1,x0:x0+2*n+1]; d=np.hypot(yy-cy,xx-cx)
    A=(d>=r)&(d<=R)
    L,k=label(sub&A,structure=st)
    if k==0: return 0
    inn=d<r; out=d>R
    def touch(B):
        t=np.zeros_like(B)
        for dy,dx in ((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)):
            t|=np.roll(np.roll(B,dy,0),dx,1)
        return t
    a=np.unique(L[touch(inn)&A]); b=np.unique(L[touch(out)&A])
    return len(set(a[a>0])&set(b[b>0]))
tot={}
while time.time()-T0<budget:
    K=rng.choice([3.4,4.0,5.0,6.0]); R=rng.uniform(10,18); lam=rng.uniform(6,30); u=rng.choice([0.0,0.1,0.2,0.3,0.5,0.8])
    m=int(np.ceil(2*np.pi*(K+1))); half=int(np.ceil((2*K+1)*R))+4; N=2*half+1
    J=300; th=rng.uniform(0,2*np.pi,J); ph=rng.uniform(0,2*np.pi,J); x=np.arange(N)-half; k=2*np.pi/lam
    F=((np.exp(1j*(np.outer(x,k*np.sin(th))+ph))@np.exp(1j*np.outer(k*np.cos(th),x))).real)*np.sqrt(2/J)+u
    S=F>0
    ang=2*np.pi*np.arange(m)/m; cy=half+(K+1)*R*np.sin(ang); cx=half+(K+1)*R*np.cos(ang)
    ok=True; g=h=True
    for i in range(m):
        if crossing_components(S,cy[i],cx[i],R,K*R)<1: g=False; ok=False; break
        if crossing_components(S,cy[i],cx[i],2*R,(K-1)*R)>1: h=False; ok=False; break
    circ=crossing_components(~S,half,half,R,(2*K+1)*R)==0
    c=tot.setdefault((K,u),[0,0,0,0]); c[0]+=1; c[1]+=ok; c[2]+=(ok and circ); c[3]+=circ
print("K   u   samples  hypotheses hold  of these with circuit  circuit (all samples)")
bad=0
for key in sorted(tot):
    c=tot[key]; bad+=c[1]-c[2]; print(key[0],key[1],*c)
print("violations:",bad,"time",round(time.time()-T0))
