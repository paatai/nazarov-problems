import numpy as np
from skel import *
N=7; seed=99; it=15
rng=np.random.default_rng([seed,it]); A=random_config(N,rng)
def scan(A, Qr, L=1.6, n=800):
    B=A@Qr.T; a=to_plane(B)
    xs=np.linspace(-L,L,n+1)
    X,Y=np.meshgrid(xs,xs); Z=X+1j*Y
    G=np.zeros_like(Z)
    for ai in a: G+=1/(Z-ai)
    G=G-N*np.conj(Z)/(1+abs(Z)**2)
    W=np.conj(G)  # gradient direction
    ang=np.angle(W)
    def d(a1,a2):
        return (a2-a1+np.pi)%(2*np.pi)-np.pi
    # winding around each cell: corners (i,j)->(i,j+1)->(i+1,j+1)->(i+1,j)
    w=(d(ang[:-1,:-1],ang[:-1,1:])+d(ang[:-1,1:],ang[1:,1:])+d(ang[1:,1:],ang[1:,:-1])+d(ang[1:,:-1],ang[:-1,:-1]))/(2*np.pi)
    w=np.round(w).astype(int)
    pts=[]
    for i,j in zip(*np.nonzero(w)):
        zc=(xs[j]+xs[j+1])/2+1j*(xs[i]+xs[i+1])/2
        if np.min(abs(zc-a))<2*(2*L/n): continue
        pts.append((zc,w[i,j]))
    out=[]
    for zc,ww in pts:
        x=to_sphere(np.array([zc]))[0]@Qr
        out.append((x,ww))
    return out
allp=[]
for c in (np.array([0,0,1.0]),np.array([0,0,-1.0])):
    for x,ww in scan(A,rot_to_north(c)):
        if all(np.linalg.norm(x-y)>1e-2 for y,_ in allp): allp.append((x,ww))
print(len(allp))
for x,ww in allp: print(np.round(x,4),ww, 'min dist zeros', round(np.min(np.linalg.norm(A-x,axis=1)),4))
