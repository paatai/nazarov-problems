# Audit A2, own program (evidence only): d(K) = 8-|Pi K|/|K|^2 for random zonotopes K near the cube, and its growth r = d(Pi K)/d(K).
# r >= 1 always (class reduction), r = 1 exactly for solutions.  Everything is computed from the generators, without sampling.
import numpy as np
rng=np.random.default_rng(3)
def Pi(G): i,j=np.triu_indices(len(G),1); return 4*np.cross(G[i],G[j])
def merge(G):                                  # parallel generators are added
    G=G[np.linalg.norm(G,axis=1)>0]; return G
def vol(G):
    s=0.
    for a in range(len(G)-2):
        C=np.cross(G[a],G[a+1:]); T=np.abs(C@G[a+1:].T); s+=np.triu(T,1).sum()
    return 8*s
def P(G): return vol(Pi(G))/vol(G)**2
def zon(eps,kind,k=2):
    P_=[]
    for r in range(3):
        for _ in range(k):
            v=rng.normal(size=3)*(eps if kind=='equal' else np.array([[0,eps**2,eps],[eps,0,eps**2],[eps**2,eps,0]])[r] if kind=='chain' else eps*10**(-rng.uniform(0,3,3))); v[r]=1; P_.append(v*rng.uniform(.3,.7))
    if kind=='large':
        for i in range(3): v=rng.uniform(-1,1,3); v[i]*=eps*rng.uniform(0,1); P_.append(v*eps*rng.uniform(.2,1))
    return np.array(P_)
if __name__=='__main__':
    for kind in('equal','chain','scales','large'):
        for eps in(3e-2,1e-2,3e-3):
            R=[]
            for _ in range(8 if kind!='large' else 3):
                G=zon(eps,kind); a=8-P(G); H=Pi(G); b=8-P(H); R.append((b/a,a))
            R=np.array(R); print('%-7s eps=%.0e: 8-P(K) from %.1e to %.1e; r=(8-P(Pi K))/(8-P(K)) from %.4f to %.4f'%(kind,eps,R[:,1].min(),R[:,1].max(),R[:,0].min(),R[:,0].max()),flush=True)
    # two steps: K0 with 6 generators, Pi K0 (15), L = Pi^2 K0 (105 generators); |Pi L| = (8/3) sum_{i<j} h_{Pi^2L}(v_i x v_j), and h_{Pi^2L}(x) = |x| area(Pi L | x^perp)
    def area(G,x):
        l=np.linalg.norm(x); x=x/l; a=np.cross(x,[.31,.57,.76]); a/=np.linalg.norm(a); Q=G@np.array([a,np.cross(x,a)]).T; Q[Q[:,1]<0]*=-1; Q=Q[np.argsort(np.arctan2(Q[:,1],Q[:,0]))]; S=np.cumsum(Q,0)
        return 4*(S[:-1,0]*Q[1:,1]-S[:-1,1]*Q[1:,0]).sum()*l
    def PL(G): H=Pi(G); H=H[np.linalg.norm(H,axis=1)>1e-13]; return 8/3*sum(area(H,x/4) for x in H)/vol(G)**2
    G=zon(1e-2,'equal'); print('control of the second formula: %.2e'%abs(PL(G)-P(G)))
    for kind,eps in (('equal',1e-2),('equal',1e-3),('scales',1e-2),('scales',1e-2),('chain',1e-2),('chain',3e-3)):
        G=zon(eps,kind); G/=np.abs(G).max(); G1=Pi(G); G1/=np.abs(G1).max(); L=Pi(G1); L/=np.abs(L).max(); d0=8-P(G); d1=8-P(G1); d2=8-PL(L)
        print('two steps, %-6s eps=%.0e: 8-P = %.3e, %.3e, %.3e; quotients %.3f, %.3f'%(kind,eps,d0,d1,d2,d1/d0,d2/d1),flush=True)
    Q=[]                                        # many bodies L = Pi^2 K0; K0 has 3 to 6 small and up to 3 large generators
    for it in range(30):
        eps=10**rng.uniform(-3.5,-1.2); kind=['equal','scales','chain','mixed'][it%4]
        if kind=='mixed': G=np.array([v for v in zon(eps,'scales',1)]+[(lambda v,i:(v.__setitem__(i,v[i]*eps*rng.uniform(0,1)),v*rng.choice([eps,eps**.5,.3]))[1])(rng.uniform(-1,1,3),rng.integers(3)) for _ in range(3)])
        else: G=zon(eps,kind)
        G/=np.abs(G).max(); G1=Pi(G); G1/=np.abs(G1).max(); L=Pi(G1); L/=np.abs(L).max(); d1=8-P(G1); d2=8-PL(L)
        if d1>1e-9: Q.append((d2/d1,d1,kind))
    Q.sort(key=lambda z:z[0]); print('%d bodies Pi K0 with 15 generators near the cube, 8-P from %.0e to %.0e: quotient (8-P(Pi^2K0))/(8-P(Pi K0)): smallest %.3f (%s, 8-P=%.1e), median %.3f'%(len(Q),min(q[1] for q in Q),max(q[1] for q in Q),Q[0][0],Q[0][2],Q[0][1],Q[len(Q)//2][0]))
