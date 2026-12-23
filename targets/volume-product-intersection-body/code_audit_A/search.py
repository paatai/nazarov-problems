# Random polytopes (all steps) and an adversarial search that minimises L/J over bodies in isotropic position.
import numpy as np, sys
import bodies as B
seed=int(sys.argv[1]); rng=np.random.default_rng(seed); nfull=int(sys.argv[2]); nquick=int(sys.argv[3]); climbs=int(sys.argv[4])
def rand():
    n=int(rng.integers(3,31)); kind=rng.integers(0,7); G=rng.normal(size=(n,3))
    if kind==0: return G/np.linalg.norm(G,axis=1)[:,None]
    if kind==1: return G
    if kind==2: return rng.uniform(-1,1,size=(n,3))
    if kind==3: return G/np.linalg.norm(G,axis=1)[:,None]*rng.uniform(.5,1,size=(n,1))
    if kind==4: n=min(n,8); G=G[:n]; s=rng.choice([-1,1],size=(400,n)); return s@G                   # zonotope (almost all sign vectors)
    if kind==5:                                                                                    # polar body of a random polytope
        P,H=B.hull(G/np.linalg.norm(G,axis=1)[:,None]*rng.uniform(.6,1,size=(n,1))); return H.equations[:,:3]/-H.equations[:,3:]
    return np.vstack([G/np.linalg.norm(G,axis=1)[:,None],np.diag(rng.uniform(1,2.5,3))])              # with far points
def tryLJ(V):
    try:
        W=B.isotropic(V); L,J=B.LJ(W)[:2]; return (L/J,L,J,W) if J>2e-5 else (99.,L,J,W)
    except Exception as ex: return (99.,0,0,None)
bad=[]; q=[]
for i in range(nfull):
    V=rand()
    try: r=B.full('random',V,False)
    except Exception as ex: print('skipped (degenerate hull)'); continue
    q.append(r[0]); 
    if r[1]: bad.append((i,r[1]))
print(f'seed {seed}: {len(q)} random polytopes with all 16 checks; L/J from {min(q):.3f} to {max(q):.3f}; violations {bad}',flush=True)
B.U,B.WU=B.sphere(48,96)
q=[tryLJ(rand()) for i in range(nquick)]; v=[t for t in q if t[0]<99]; print(f'{len(v)} random polytopes (inequality only): min L/J {min(t[0] for t in v):.3f}, min of L-J {min(t[1]-t[2] for t in v):.5f}',flush=True)
best=[]
for c in range(climbs):
    n=int(rng.integers(3,40)); V=min((tryLJ(rand()) for _ in range(10)),key=lambda t:t[0]) if c%2==0 else tryLJ(rand()[:]); f,W=V[0],V[3]
    if W is None: continue
    st=.15; W=W[np.argsort(-np.linalg.norm(W,axis=1))][:60]
    for it in range(600):
        k=rng.integers(0,3); Z=W.copy()
        if k==0: j=rng.integers(len(W)); Z[j]+=st*rng.normal(size=3)*np.linalg.norm(Z[j])
        elif k==1: Z=Z*(1+st*.3*rng.normal(size=(len(Z),1)))
        else: Z=np.vstack([Z,rng.normal(size=3)*.8]) if len(Z)<60 else Z[np.arange(len(Z))!=rng.integers(len(Z))]
        t=tryLJ(Z)
        if t[0]<f: f,W=t[0],Z; Lb,Jb=t[1],t[2]
        elif it%60==59: st*=.7
    t=tryLJ(W); best.append((t[0],t[1],t[2],len(W))); print(f'  climb {c}: L/J {t[0]:.3f} L {t[1]:.5f} J {t[2]:.5f} vertices {2*len(W)}',flush=True)
print('smallest L/J found by the search:',min(best)[0])
