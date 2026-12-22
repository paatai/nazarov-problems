# Curated by Paata Ivanisvili
# Test for constructor_A3.md, Lemma 4 with a block of dimension 3: d=4, L = Q + [-1,1], Q in R^3 a prism over a hexagon (a solution).
# G(w) from the definition, compared with c_L * m_a m_b/(Z_a Z_b) * I_ab(w), and G(w)/(c_L Phi(w)).
import numpy as np, itertools
rng=np.random.default_rng(4)
def star4(a,b,c):
    M=np.stack([a,b,c],1); out=[]
    for i in range(4):
        J=[j for j in range(4) if j!=i]; out.append((-1)**i*np.linalg.det(M[:,:,J]))
    return np.stack(out,-1)
q=[[np.cos(p),np.sin(p),0] for p in (0,np.pi/3,2*np.pi/3)]+[[0,0,1.]]; q=np.array(q)        # generating vectors of Q
g=np.array([list(x)+[0] for x in q]+[[0,0,0,1.]]); n=len(g)
T3=np.array(list(itertools.product(range(4),repeat=3))); d3=np.abs(np.linalg.det(q[T3])); Za=d3.sum()
H=lambda p: np.abs(np.einsum('...i,ki->...k',p,np.cross(q[np.repeat(range(4),4)],q[np.tile(range(4),4)]))).sum(-1)
vol=(8/6*Za)*2; cL=16*vol**2
Phi=lambda v: np.minimum(H(v[...,:3]),np.abs(v[...,3]))
P=np.array(list(itertools.product(range(n),repeat=2))); Q3=np.array(list(itertools.product(range(n),repeat=3)))
n2=star4(g[Q3[:,0]],g[Q3[:,1]],g[Q3[:,2]]); n2=n2[np.abs(n2).sum(1)>1e-12]
I,J=np.meshgrid(range(len(n2)),range(len(n2)),indexing='ij'); a,b=n2[I.ravel()],n2[J.ravel()]
for w in rng.normal(size=(4,4)):
    n1=star4(np.repeat(w[None],len(P),0),g[P[:,0]],g[P[:,1]]); n1=n1[np.abs(n1).sum(1)>1e-12]
    G=(4/3)**4*9*sum(Phi(star4(np.repeat(x[None],len(a),0),a,b)).sum() for x in n1)
    X=np.cross(q[np.repeat(range(4),4)],q[np.tile(range(4),4)])                      # X_a = u2 x u3
    Iab=sum(np.minimum(np.abs(X@w[:3])*H(y),np.abs(w[3])*np.abs(X@y)).sum() for y in q)
    print('G(w)/formula =',G/(cL*3*1/Za*Iab),'  G(w)/(c_L Phi(w)) =',G/(cL*Phi(w)))
