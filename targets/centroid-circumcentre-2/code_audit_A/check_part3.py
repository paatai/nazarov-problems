# Audit A of part 3, own program (evidence only): Theorems 5 and 6 for polytopes in R^d, d = 2,3,4
import numpy as np
from math import factorial,gamma,sqrt,pi
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
rng=np.random.default_rng(1222)
def body(P):                                    # facets (simplices), normals, offsets, areas, centroids; volume, area, c(bd K)
    P=np.asarray(P,float); H=ConvexHull(P); N=H.equations[:,:-1]; b=-H.equations[:,-1]; d=P.shape[1]
    E=P[H.simplices[:,1:]]-P[H.simplices[:,:1]]; a=np.sqrt(np.maximum(np.linalg.det(E@E.transpose(0,2,1)),0))/factorial(d-1); m=P[H.simplices].mean(1)
    V=(b*a).sum()/d if abs((b*a).sum())>0 else H.volume; return dict(P=P[H.vertices],N=N,b=b,a=a,m=m,V=H.volume,S=a.sum(),c=a@m/a.sum(),d=d)
def slack5(K,p,u):                              # right side minus left side of (1.1), divided by the width
    q=K['P']@u; return ((K['d']-1)*(q.max()-p@u)+K['d']*K['V']/K['S']-(K['b']-K['N']@p).min()-K['d']*(K['c']-p)@u)/(q.max()-q.min())
def inr(K):
    d=K['d']; r=linprog(np.r_[np.zeros(d),-1],A_ub=np.c_[K['N'],np.ones(len(K['N']))],b_ub=K['b'],bounds=[(None,None)]*d+[(0,None)],method='highs'); return r.x[:d],r.x[d]
def worst_incentre(K,u,r):                      # the incentre with the smallest <i,u>: all incentres are allowed
    o=linprog(u,A_ub=K['N'],b_ub=K['b']-r*(1-1e-9),bounds=[(None,None)]*K['d'],method='highs'); return o.x
def width(K,u): q=K['P']@u; return q.max()-q.min()
def unit(d): u=rng.normal(size=d); return u/np.linalg.norm(u)
for d in(2,3,4):
    s5=9; r6=0; rd=0; lem=9; n=0
    for _ in range(6000 if d<4 else 2500):
        P=rng.normal(size=(rng.integers(d+1,4*d+4),d))*np.exp(rng.normal(size=d)*rng.choice([0,1,2.5])); K=body(P); u=unit(d); n+=1
        for p in(K['P'][rng.integers(len(K['P']))],rng.dirichlet(np.ones(len(P))*.3)@P,K['m'][rng.integers(len(K['m']))]): s5=min(s5,slack5(K,p,u))
        i,r=inr(K); lem=min(lem,r*K['S']/K['V']-1); v=K['c']-i; r6=max(r6,abs(v@u)/width(K,u)); D=max(np.linalg.norm(K['P'][:,None]-K['P'][None],axis=2).max(),1e-9); rd=max(rd,np.linalg.norm(v)/D)
    print('d=%d: %d random polytopes: smallest slack in (1.1)/width (p vertex, interior, boundary) %.2e; min r|bd K|/|K|-1 = %.3f; largest |<c-i,u>|/w = %.4f, |c-i|/diam = %.4f, bound %.4f'%(d,n,s5,lem,r6,rd,(d-1)/d))
    e=0
    for _ in range(200):                        # cones with apex p, base in a hyperplane <x-p,u>=b (skew cones too)
        B=rng.normal(size=(rng.integers(d,3*d+2),d))*np.exp(rng.normal(size=d)); B[:,0]=rng.uniform(.1,3); p=rng.normal(size=d); K=body(np.vstack([np.zeros(d),B])+p); e=max(e,abs(slack5(K,p,np.eye(d)[0])))
    print('      cones: largest |slack| %.1e'%e)
    mx=0                                        # bodies with many incentres: prisms, truncated cones and long boxes; the worst incentre is used
    for _ in range(1500 if d<4 else 500):
        A=rng.normal(size=(rng.integers(d,2*d+3),d-1)) if d>2 else np.array([[-1.],[1.]]); L=np.exp(rng.uniform(-1,3)); top=A*rng.uniform(.5,1)+rng.normal(size=d-1)*.3*(rng.random()<.5); K=body(np.vstack([np.c_[np.zeros(len(A)),A],np.c_[np.full(len(A),L),A if rng.random()<.5 else top]]))
        i,r=inr(K); u=np.eye(d)[0]*rng.choice([-1,1]); u=u+rng.normal(size=d)*.1*(rng.random()<.5); u/=np.linalg.norm(u); j=worst_incentre(K,u,r); mx=max(mx,(K['c']-j)@u/width(K,u))
    print('      bodies with non-unique incentres, worst incentre: largest <c-i,u>/w = %.4f'%mx)
    g=2*gamma(d/2)/(sqrt(pi)*gamma((d+1)/2))/2*1.0
    for eps in(.2,.05,.0125):                   # the bodies K_eps: ball and ball-shaped base replaced by fine polytopes
        W=[unit(d) for _ in range(400 if d<4 else 1500)]+list(np.eye(d))+list(-np.eye(d)); B=np.array(W)*eps**2
        Z=[[]] if d==2 else [[1.],[-1.]] if d==3 else [[np.cos(t),np.sin(t)] for t in np.arange(40)*pi/20]
        F=np.array([[1,s*(1-eps)*eps**2]+[eps*z for z in zz] for s in(-1,1) for zz in Z]); K=body(np.vstack([B,F])); i,r=inr(K); D=np.linalg.norm(K['P'][:,None]-K['P'][None],axis=2).max()
        print('      K_eps, eps=%.4f: |i|=%.1e, r/eps^2=%.4f, <c-i,e1>/w=%.4f, |c-i|/diam=%.4f'%(eps,np.linalg.norm(i),r/eps**2,(K['c']-i)[0]/width(K,np.eye(d)[0]),np.linalg.norm(K['c']-i)/D))
# simplices: c(bd K) is the incentre of the simplex of the centroids of the facets (Sz.-Nagy 1949, d=2,3), so c(bd K)-i = ((d+1)/d)(g-i)
e=0
for d in(2,3,4,5):
    for _ in range(100): P=rng.normal(size=(d+1,d)); K=body(P); i,r=inr(K); e=max(e,np.linalg.norm(K['c']-i-(d+1)/d*(P.mean(0)-i))/np.abs(P).max())
print('simplices, d=2..5: |c(bd K)-i-((d+1)/d)(g-i)| <= %.1e'%e)
