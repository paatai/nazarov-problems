# Curated by Paata Ivanisvili
# Paper audit 1 (centres-higher-dimensions): attack on the bounds for d = 3 by polytopes with few vertices, exact formulas, hill climbing. Evidence only.
import numpy as np, sys, itertools
from scipy.spatial import ConvexHull
E3=(405+51*17**.5)/512; E3p=(7+2*3**.5)/16; hE=(3+5**.5)/8
def ball(P):
    # smallest enclosing ball: check all pairs, triples, quadruples of the vertices
    best=(1e9,None); n=len(P)
    for k in (2,3,4):
        for S in itertools.combinations(range(n),k):
            Q=P[list(S)]; A=2*(Q[1:]-Q[0]); b=(Q[1:]**2).sum(1)-(Q[0]**2).sum()
            try: c=Q[0]+np.linalg.pinv(Q[1:]-Q[0]) @ ((b-A @ Q[0])/2)
            except Exception: continue
            r=np.sqrt(((Q-c)**2).sum(1)).max()
            if r<best[0] and (((P-c)**2).sum(1)<=r*r*(1+1e-10)).all(): best=(r,c)
    return best
def data(P):
    H=ConvexHull(P); V=P[H.vertices]; ctr=V.mean(0); vol=0; g=np.zeros(3); S=0; b=np.zeros(3)
    N=H.equations[:,:3]; T=H.simplices; ang={v:0. for v in H.vertices}; wid=0
    fc=[]
    for t,n in zip(T,N):
        a,c,d=P[t]; ar=np.linalg.norm(np.cross(c-a,d-a))/2; S+=ar; b+=ar*(a+c+d)/3
        v=abs(np.dot(a-ctr,np.cross(c-ctr,d-ctr)))/6; vol+=v; g+=v*(a+c+d+ctr)/4
    edges={}
    for i,t in enumerate(T):
        for e in itertools.combinations(sorted(t),2): edges.setdefault(e,[]).append(i)
    s=np.zeros(3)
    for (p,q),f in edges.items():
        th=np.arccos(np.clip(N[f[0]] @ N[f[1]],-1,1)); wid+=np.linalg.norm(P[p]-P[q])*th
    # exterior solid angle at v = 2 pi - sum of the face angles (Gauss-Bonnet)
    for v in H.vertices: ang[v]=2*np.pi
    for t in T:
        for i in range(3):
            v,p,q=t[i],t[(i+1)%3],t[(i+2)%3]; x,y=P[p]-P[v],P[q]-P[v]; ang[v]-=np.arccos(np.clip(x @ y/np.linalg.norm(x)/np.linalg.norm(y),-1,1))
    for v in H.vertices: s+=ang[v]/(4*np.pi)*P[v]
    r,o=ball(V); D=max(np.linalg.norm(x-y) for x,y in itertools.combinations(V,2))
    return dict(g=g/vol,b=b/S,s=s,o=o,R=r,D=D,w=wid/(4*np.pi),V=V)
def ratios(P):
    k=data(P); n=np.linalg.norm; far=max(n(k['s']-x) for x in k['V']); so=n(k['s']-k['o'])
    return np.array([3*n(k['s']-k['b'])/k['w'],2*n(k['g']-k['o'])/k['w'],far/k['R']/E3,far/k['D']/E3p,(k['R']**2+so**2)/k['w']**2,so/k['R']/hE,n(k['b']-k['o'])/k['R']/(5/6),n(k['g']-k['o'])/k['R']/.597082,3*n(k['b']-k['o'])/k['w']])
names=['T1 s-b/w','T2 g-o/w','T4 s-x/R','T4 s-x/D','T6 R^2+so^2','T6 s-o/R','T6 b-o/R','c3 g-o/R','(b-o/w, false for d=3)']
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); cube=np.array(list(itertools.product((0,1),repeat=3)),float); k=data(cube); print('cube: w=%.6f (1.5), centres'%k['w'],np.round([k['g'],k['b'],k['s'],k['o']],6).tolist()[0::3],flush=True)
    top=np.zeros(len(names))
    for trial in range(int(sys.argv[2])):
        j=trial%len(names); n=int(rng.integers(5,11)); P=rng.normal(size=(n,3))*np.array([1,rng.uniform(.05,1),rng.uniform(.05,1)])
        try: f=ratios(P)
        except Exception: continue
        h=.3
        for it in range(700):
            Q=P+h*rng.normal(size=P.shape)*(rng.random(P.shape)<.4)*np.abs(P).max(0)
            try: q=ratios(Q)
            except Exception: continue
            top=np.maximum(top,q)
            if q[j]>f[j]: P,f,h=Q,q,min(.5,h*1.3)
            else: h=max(1e-4,h*.97)
    print(' ; '.join('%s %.5f'%(a,b) for a,b in zip(names,top)))
