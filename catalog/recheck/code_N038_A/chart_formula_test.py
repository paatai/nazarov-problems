import numpy as np, itertools
def starts(i,z):
    d=np.array([0,3*z,3-3*z,3.0]); S=np.zeros(1)
    for k in range(1,i+1): S=(S[:,None]+d[None,:]/4**k).ravel()
    return S
def trip(i,z):
    S=starts(i,z); L=4.0**-i; ev=np.concatenate([S,S+L]); sg=np.concatenate([np.ones(len(S)),-np.ones(len(S))])
    o=np.argsort(ev,kind='stable'); e=ev[o]; c=np.cumsum(sg[o])[:-1]; w=np.diff(e); w[w<1e-13]=0
    return (w*c*(c-1)*(c-2)).sum()
def lhs(i,N=6000):
    zs=1/3+(1/6)*(np.arange(N)+0.5)/N
    return sum(trip(i,z) for z in zs)/N/6
def strings(l):
    S=np.zeros(1)
    for k in range(1,l+1): S=(S[:,None]+np.array([0,3.0])[None,:]/4**k).ravel()
    return S
def chart(k,s,G=60):
    q=4.0**-s
    g=(np.arange(G)+0.5)/G; v1,v3=[a.ravel() for a in np.meshgrid(g,g)]
    P,U,V,W=strings(k-1),strings(s),strings(s),strings(k+s)
    pr=np.array(list(itertools.product(P,U,V,W))); A=3+pr[:,2]-pr[:,1]; B=3+pr[:,3]-pr[:,0]-4.0**-k*pr[:,1]
    tot=0; n=len(A)
    for ax,bx in zip(A,B):
        S=bx+B; z0=bx/S; H=(ax*B-A*bx)/S; r=(ax+A)/S; al=4.0**-k*r
        z=z0[:,None]+4.0**-k*q*(v3-v1)[None,:]/S[:,None]; v2=(1-al)[:,None]*v1[None,:]+al[:,None]*v3[None,:]-(H/q)[:,None]
        tot+=((v2>=0)&(v2<=1)&(z>=1/3)&(z<=1/2)).__truediv__(S[:,None]).sum()
    return tot/n**2/G**2/(16*q)
c={}
for i in (2,3,4):
    R=0
    for k in range(1,i):
        for s in range(0,i-k):
            if (k,s) not in c: c[k,s]=chart(k,s,60 if k+s<3 else 24)
            R+=12*c[k,s]
    print("i",i,"brute",lhs(i),"charts",R,{a:round(b,6) for a,b in c.items()},flush=True)
