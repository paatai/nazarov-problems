# Curated by Paata Ivanisvili
# Random test of Lemma II.5(a): D(K) <= B^nu(La)-2nu(pi-l)+R(l) for random convex polygons with L=2pi, all admissible th_*, nu in {0,.1,.2}; also the claim D<=D6.
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(11); D6=0.7276222499923573
def Psi(t,La,nu):
    A=t+2*nu;B=4-2*La-2*nu;C=2*La-t; x=2*C/(B+np.sqrt(B*B-4*A*C)); x=np.maximum(x,1e-300); s=np.sqrt(x); return -C/(2*s)+t*s/2-2*np.arctan(s)+nu*s
gl,gw=np.polynomial.legendre.leggauss(60)
def B(La,nu):
    # substitution r=2La-t=2La v^2
    v=(gl+1)/2; r=2*La*v*v; return 2*np.pi*La+2*np.sum(gw/2*Psi(2*La-r,La,nu)*4*La*v)
def hull(P): return P[ConvexHull(P).vertices]
def D(V):
    W=np.roll(V,-1,0); e=W-V; l=np.hypot(*e.T); ang=np.arctan2(e[:,1],e[:,0]); ext=np.mod(ang-np.roll(ang,1),2*np.pi); return (l*(V[:,1]+W[:,1])/2).sum()-(ext*V[:,1]).sum(),l,ang
f=0.9082428621643486; th=np.linspace(-f,f,60); X=np.sin(th)+np.cos(f)*np.log((1+np.sin(th))/np.cos(th)); Y=1-np.cos(f)+np.cos(th)-np.cos(f)/np.cos(th); K6=np.column_stack([X,Y])
mx=-9; slack=9; cnt=0; idmax=0
for it in range(20000):
    k=it%4
    if k==0: P=rng.normal(size=(rng.integers(3,12),2))*[1,rng.uniform(.2,1.5)]
    elif k==1: P=K6+rng.normal(size=K6.shape)*rng.uniform(0,.1)
    elif k==2: P=np.vstack([K6,np.column_stack([rng.uniform(-1.4,1.4,4),-rng.uniform(0,.6,4)*rng.uniform(0,1)])])
    else:
        a=rng.uniform(-.3,.3); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); P=(K6*[rng.uniform(.8,1.2),rng.uniform(.7,1.5)]) @ R.T
    V=hull(P); d,l,ang=D(V); V=V*2*np.pi/l.sum(); d,l,ang=D(V); mx=max(mx,d); H=V[:,1].max()-V[:,1].min(); W=np.roll(V,-1,0)
    al=np.where(np.abs(ang)<np.pi/2,ang,np.nan)      # lower edges: ccw direction has angle in (-pi/2,pi/2)
    for ths in (.05,.1,.2,.3,.4,.5,.6,.7,.8,1.):
        m=np.abs(al)<=ths
        if m.any():
            idx=np.where(m)[0]; ys=np.concatenate([V[idx,1],W[idx,1]]); xs=np.concatenate([V[idx,0],W[idx,0]]); eL=ys[xs.argmin()]; eR=ys[xs.argmax()]; ell=l[m].sum()
        else: eL=eR=V[:,1].min(); ell=0.
        c=(eL+eR)/2; La=(V[:,1].max()-c)/2
        for nu in (0.,.1,.2):
            Lp=La+nu
            if Lp<1 and Lp<=(np.pi/2-ths)*np.tan(ths):
                s=np.sin(ths); j=ths-Lp*np.tan(ths/2); J1=(1-Lp/(1+np.cos(ths)))/np.cos(ths); a=j+s*(J1-1+Lp/2)/2
                x=2*2*La/((4-2*La-2*nu)+np.sqrt((4-2*La-2*nu)**2-16*nu*La)); hb=(1+(1+x)/(2*np.sqrt(x)))/2
                bd=B(La,nu)-2*nu*(np.pi-ell)+ell*s*max(a-ell/4,j-ell*s*hb/4,0); cnt+=1; slack=min(slack,bd-d)
                assert bd-d>-1e-6,(it,ths,nu,bd,d)
print("polygons 20000, max D - D6 = %.6f, inequalities tested %d, smallest slack %.6f"%(mx-D6,cnt,slack))
