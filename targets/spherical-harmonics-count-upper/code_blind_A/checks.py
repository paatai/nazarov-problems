# Sanity checks for the blind reconstruction (evidence only).
# 1. theta_n, the bounds of Theorem 1 and the elementary lower bound for theta_n used in Corollary 2(b).
# 2. Number of nodal components of random f in H_n (generic f: N = D-1), compared with the bound and with the parity for odd n.
# 3. Nodal length on the square torus compared with lambda|T|/2.
import numpy as np
from numpy.polynomial import legendre as L
from scipy.special import sph_harm_y, jn_zeros
from scipy import ndimage
import sys
j1=jn_zeros(0,1)[0]
def theta_n(n):
    c=np.zeros(n+1); c[n]=1
    return float(np.arccos(np.max(np.real(L.legroots(c)))))
print('n  theta_n  n*theta_n  n/sin(theta_n)  odd: 1+(n-1)/sin  lower bound j1/sqrt((n+.5)^2+.149)<=theta_n  M_n')
ok=True
for n in range(1,41):
    t=theta_n(n); lb=j1/np.sqrt((n+.5)**2+.149); M=n*(n+2)//2 if n%2==0 else (n+1)**2//2
    good=lb<=t+1e-12 and (n<2 or 1+n/np.sin(t)<M)
    ok&=good
    if n<=8 or n%10==0: print(n,round(t,6),round(n*t,5),round(n/np.sin(t),4),round(1+(n-1)/np.sin(t),4),good,M)
print('all n<=40: lower bound and 1+n/sin(theta_n)<M_n:',ok,'; limit j1 =',j1)
# --- 2. components on a grid (theta,phi) with periodicity in phi and the poles identified
def count_domains(vals):
    # vals: (nt,np) sign matrix on theta in (0,pi), phi in [0,2pi)
    tot=0
    for s in (1,-1):
        lab,k=ndimage.label(vals*s>0)
        parent=list(range(k+1))
        def find(a):
            while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
            return a
        def uni(a,b):
            a,b=find(a),find(b)
            if a!=b: parent[a]=b
        for i in range(vals.shape[0]):
            if lab[i,0] and lab[i,-1]: uni(lab[i,0],lab[i,-1])
        for row in (0,-1):
            r=[x for x in lab[row] if x]
            for x in r[1:]: uni(r[0],x)
        tot+=len({find(a) for a in range(1,k+1)})
    return tot
rng=np.random.default_rng(1)
nt,nph=360,720
th=(np.arange(nt)+.5)*np.pi/nt; ph=np.arange(nph)*2*np.pi/nph
def basis(n):
    B=[]
    P,T=np.meshgrid(ph,th)
    for m in range(-n,n+1):
        y=sph_harm_y(n,abs(m),T,P)
        B.append((np.sqrt(2)*y.imag if m<0 else (y.real if m==0 else np.sqrt(2)*y.real)))
    return np.array(B)
for n in (2,3,4,5,6,8,10):
    B=basis(n); bound=n/np.sin(theta_n(n)); bodd=1+(n-1)/np.sin(theta_n(n))
    best=0; viol=0; par=0; best_c=None
    trials=300 if n<=6 else 150
    for t in range(trials):
        c=rng.normal(size=2*n+1)
        D=count_domains(np.tensordot(c,B,1)); N=D-1
        if N>best: best,best_c=N,c
        b=bodd if n%2 else bound
        viol+=N>b+1e-9; par+=(n%2==1 and N%2==0)
    # hill climbing from the best one
    c=best_c.copy()
    for step in range(200):
        d=c+rng.normal(size=2*n+1)*.15*np.linalg.norm(c)/np.sqrt(2*n+1)
        N=count_domains(np.tensordot(d,B,1))-1
        if N>=best: best,c=N,d
        b=bodd if n%2 else bound; viol+=N>b+1e-9; par+=(n%2==1 and N%2==0)
    print(f'n={n}: largest N found {best}; bound {b:.3f}; violations {viol}; even N for odd n: {par}',flush=True)
# --- 3. torus: length of the nodal set by marching segments
def torus_length(k2,trials=5,grid=600):
    Xi=[(a,b) for a in range(-40,41) for b in range(-40,41) if a*a+b*b==k2]
    x=np.arange(grid)/grid; X,Y=np.meshgrid(x,x,indexing='ij'); lam=2*np.pi*np.sqrt(k2); out=[]
    for _ in range(trials):
        F=np.zeros_like(X)
        for (a,b) in Xi: F+=rng.normal()*np.cos(2*np.pi*(a*X+b*Y))+rng.normal()*np.sin(2*np.pi*(a*X+b*Y))
        h=1/grid; tot=0
        G=np.pad(F,((0,1),(0,1)),mode='wrap')
        a,b,c,d=G[:-1,:-1],G[1:,:-1],G[1:,1:],G[:-1,1:]
        # marching squares, linear interpolation; ambiguous cells are rare and get both segments
        def pt(u,v,p,q): t=u/(u-v+1e-300); return p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])
        E=[(a,b,(0,0),(1,0)),(b,c,(1,0),(1,1)),(c,d,(1,1),(0,1)),(d,a,(0,1),(0,0))]
        pts=[]; mask=[]
        for u,v,p,q in E: pts.append(pt(u,v,p,q)); mask.append(u*v<0)
        mask=np.array(mask); cnt=mask.sum(0)
        two=cnt==2
        for i in range(4):
            for j in range(i+1,4):
                m=two&mask[i]&mask[j]
                tot+=np.sqrt((pts[i][0][m]-pts[j][0][m])**2+(pts[i][1][m]-pts[j][1][m])**2).sum()*h
        four=cnt==4
        tot+=four.sum()*2*0.5*h*np.sqrt(.5)*2
        out.append(tot)
    return lam,out
for k2 in (1,5,25,65):
    lam,o=torus_length(k2); print(f'torus lambda={lam:.3f}: nodal length {min(o):.3f}..{max(o):.3f}, bound lambda/2 = {lam/2:.3f}')
