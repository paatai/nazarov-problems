# Curated by Paata Ivanisvili
# test of the inequality in Theorem E: r1=1, R=8; e=(1,-1); D=d*chi; T = int D (U_R - W[d 1_R]).e  >= c int D - C sqrt(int D * int d_ring)
# kernels on Q: (d_x+d_y)G(z,z')
import numpy as np
rng=np.random.default_rng(0)
def kern(x,y,X,Y,eps):
    a=((x-X)**2+(y-Y)**2+eps**2)**-1.5; b=((x+X)**2+(y-Y)**2)**-1.5; c=((x-X)**2+(y+Y)**2)**-1.5; d=((x+X)**2+(y+Y)**2)**-1.5
    Gx=(-(x-X)*a+(x+X)*b+(x-X)*c-(x+X)*d)/(2*np.pi)
    Gy=(-(y-Y)*a+(y-Y)*b+(y+Y)*c-(y+Y)*d)/(2*np.pi)
    return Gx+Gy
n=52; R=8.0
# graded grid on [0,8]^2 cut to |z|<8, cells smaller near 0
s=np.linspace(0,1,n+1); ed=R*(np.sinh(3*s)/np.sinh(3)); c=.5*(ed[1:]+ed[:-1]); w=np.diff(ed)
X,Y=np.meshgrid(c,c,indexing='ij'); A=np.outer(w,w)
m=(X**2+Y**2<R*R); x=X[m]; y=Y[m]; a=A[m]; r=np.hypot(x,y)
K=kern(x[:,None],y[:,None],x[None],y[None],1e-9); np.fill_diagonal(K,0.)
UR=(K*a[None]).sum(1)
Ue=(2/np.pi)*(np.arcsinh(x/y)+np.arcsinh(y/x))
i=(r<2)&(r>.3)
print("U_R.e computed vs exact - 3(x+y)/(pi R): max diff on .3<r<2:",np.abs(UR[i]-(Ue-3*(x+y)/(np.pi*R))[i]).max().round(3),"  min U_R.e on r<2:",UR[r<2].min().round(3))
chi=np.clip(2-r,0,1)
worst=[]
for k in range(1500):
    t=k%5
    if t==0: d=(rng.random(len(x))<rng.random())*1.
    elif t==1:
        d=np.zeros(len(x))
        for _ in range(rng.integers(1,6)):
            q=rng.uniform(0,2.5,2)*rng.random(); d[np.hypot(x-q[0],y-q[1])<rng.uniform(.05,1)]=1
    elif t==2: h=10**rng.uniform(-2,0); d=((np.minimum(x,y)<h))*1.
    elif t==3: h=10**rng.uniform(-2,0); d=((x<h)|((r<rng.uniform(0,2))))*1.
    else: d=rng.random(len(x))**rng.uniform(0,5)
    D=d*chi; ID=(D*a).sum(); 
    if ID<1e-6: continue
    ring=((d-D)*a)[r<R].sum()
    T=(D*a)@(UR-K@(d*a))
    worst.append((T/ID,ring/ID,t))
worst=np.array(worst)
nr=worst[worst[:,1]<1e-9]; print('tests',len(worst)); print("no ring deficit: min T/int D =",nr[:,0].min().round(3) if len(nr) else None)
print("min of (T + 2 sqrt(ID*ring))/ID over all tests:",(worst[:,0]+2*np.sqrt(worst[:,1])).min().round(3))
