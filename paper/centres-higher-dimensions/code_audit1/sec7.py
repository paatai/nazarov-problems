# Curated by Paata Ivanisvili
# Paper audit 1: test of (7.49) and (7.54) (Sections 7.5-7.7) for random polytopes in the unit ball with contact points around 0. Evidence only.
import numpy as np, itertools, sys
from scipy.spatial import ConvexHull
from attack3 import data
THIN=len(sys.argv)>1; rng=np.random.default_rng(77)   # any argument: thin bodies near a diameter
def unit(x): return x/np.linalg.norm(x)
def last(Pc,v):
    # last point -a v of the ray in conv(Pc) and three of the points that contain it
    best=None
    for T in itertools.combinations(range(len(Pc)),3):
        A=np.column_stack([Pc[list(T)].T,v]); A=np.vstack([A,[1,1,1,0]])
        try: x=np.linalg.solve(A,[0,0,0,1])
        except Exception: continue
        if (x[:3]>-1e-9).all() and x[3]>-1e-12 and (best is None or x[3]>best[0]): best=(x[3],T,np.maximum(x[:3],0))
    return best
def sample(P,n=60000):
    H=ConvexHull(P); c=P[H.vertices].mean(0); T=P[H.simplices]; vol=np.abs(np.einsum('ij,ij->i',T[:,0]-c,np.cross(T[:,1]-c,T[:,2]-c)))
    i=rng.choice(len(T),n,p=vol/vol.sum()); w=rng.dirichlet(np.ones(4),n); return (w[:,:3,None]*T[i]).sum(1)+w[:,3:]*c
m1=m2=9; cnt=0
for trial in range(4000 if THIN else 3000):
    if THIN:
        e0=unit(rng.normal(size=3)); de=10**rng.uniform(-1.5,-.3); Pc=np.array([unit(e0+de*rng.normal(size=3)),unit(e0+de*rng.normal(size=3)),e0]); Pc[2]=-unit(Pc[0]*rng.uniform(.1,1)+Pc[1]*rng.uniform(.1,1))
        X=np.outer(rng.uniform(-1,1,int(rng.integers(2,8))),e0); X=X+de*rng.uniform(.2,2)*rng.normal(size=X.shape); X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]*1.000001; P=np.vstack([Pc,X])
    else:
        k=int(rng.integers(3,5)); Pc=np.array([unit(x) for x in rng.normal(size=(k,3))])
        if k==3: Pc[2]=-unit(Pc[0]*rng.uniform(.1,1)+Pc[1]*rng.uniform(.1,1))
        else: Pc[3]=-unit((Pc[:3]*rng.uniform(.1,1,size=(3,1))).sum(0))
        X=np.array([unit(x)*rng.uniform(.2,1)**.3 for x in rng.normal(size=(int(rng.integers(2,8)),3))]); P=np.vstack([Pc,X])
    try: d=data(P)
    except Exception: continue
    if abs(d['R']-1)>1e-6 or np.linalg.norm(d['o'])>1e-5: continue
    g=d['g']; G=np.linalg.norm(g); v=g/G; M=d['w']; L=last(Pc,v)
    if L is None or L[0]>=.999: continue
    a,T,mu=L; Q=Pc[list(T)]; D={(0,1):0,(1,2):0,(0,2):0}
    for p in D: D[p]=np.linalg.norm(Q[p[0]]-Q[p[1]])
    s=min(D,key=D.get); o3=({0,1,2}-set(s)).pop(); p1,p2,p3=Q[s[0]],Q[s[1]],Q[o3]; m=np.array([mu[s[0]],mu[s[1]]])
    if m.sum()<1e-9: continue
    q=(m[0]*p1+m[1]*p2)/m.sum(); e=unit(q-p3); S=e @ v; C=np.sqrt(max(0,1-S*S))
    if C<.05: continue
    f=(v-S*e)/C; eta=a*C; chi=np.sqrt(1-eta**2)
    if (p1-q) @ f>1e-12: p1,p2=p2,p1
    x1,x2=p1 @ e,p2 @ e; h=np.cross(e,f); r1=np.linalg.norm([(p1-q) @ f,(p1-q) @ h]); r2=np.linalg.norm([(p2-q) @ f,(p2-q) @ h]); cx=-(p1-q) @ f/r1 if r1>1e-12 else 1.; xi=np.arccos(np.clip(cx,0,1)); nu=q @ e; ns=max(nu,x1); XX=max(x1,x2)
    assert abs(q @ f+eta)<1e-7 and abs(p3 @ e+chi)<1e-7 and x1>-1e-9 and x2>-1e-9
    s1,s2=-(P @ e).min(),(P @ e).max(); E=P @ e; F=P @ f; grid=np.linspace(-s1,s2,2001); ph=np.full(2001,-9.)
    for i in range(len(P)):
        for j in range(len(P)):
            if E[i]<E[j]: z=(grid>=E[i]-1e-12)&(grid<=E[j]+1e-12); ph[z]=np.maximum(ph[z],F[i]+(F[j]-F[i])*(grid[z]-E[i])/(E[j]-E[i]))
    I=s1+s2; Tf=lambda y:S*y+2/3*C*np.interp(y,grid,ph)-C*eta/3; lhs=Tf(sample(P) @ e).mean(); mid=(grid[1:]+grid[:-1])/2; w=I/2000; found=None
    for t in np.linspace(-s1,s2,161):
        De=np.where(mid<=t,(mid+s1)/max(t+s1,1e-12),(s2-mid)/max(s2-t,1e-12)); wt=3/I*De**2
        if (Tf(mid)*wt).sum()*w>=lhs-1e-3 and (found is None or rng.random()<.2): found=(t,wt)
    assert found is not None,'no t (Lemma 7.9)'
    t,wt=found; mt=t/2+(s2-s1)/4; G1=x1+eta+r1*np.cos(xi); G2=eta+.5*(r1*(1+np.cos(xi))+r2*(1-np.cos(xi)))+(1-xi/np.pi)*x1+xi/np.pi*x2; Ga=max(G1,G2)
    for _ in range(4):
        gL,gR=rng.uniform(.3,1,2); ka=gL+gR; psi=gL-ka*np.cumsum(wt)*w; J=np.sqrt(np.maximum(0,1-psi**2)).sum()*w; mR=.75*ka*(s2-ns)/I; mL=.75*ka*(s1-chi)/I; pr,pl=ph[-1],ph[0]
        TR=(1-gR)*pr-mR*max(pr+eta,0)+max(Ga,s2-pr); TL=(1-gL)*pl-mL*max(pl+eta,0)+max(chi+eta,s1-pl)
        m1=min(m1,4*M-(J+1.5*ka/C*(G-S*mt)+.5*ka*eta+TR+TL))
        d1,d2=1-s1,1-s2; t0=-1+2*(t+s1)/I; u=np.linspace(-1,1,2001); um=(u[1:]+u[:-1])/2; De=np.where(um<=t0,(um+1)/max(t0+1,1e-12),(1-um)/max(1-t0,1e-12)); V=np.cumsum(1.5*De**2)*.001
        A=2+np.sqrt(np.maximum(0,1-(gL-ka*V)**2)).sum()*.001+1.5*ka/C*(G-.5*S*t0)-8*G; BL=2-gL+9*ka/8*max(S,0)/C; BR=2-gR+9*ka/8*max(-S,0)/C
        Fv=gL*(chi+eta-1)+gR*(Ga-1)+.5*ka*eta-d1*BL-d2*BR-(mL+mR)*eta-mR*max(1-Ga,0)-max(gL+mL-1,0)*np.sqrt(max(0,1-s1**2))-max(gR+mR-1,0)*np.sqrt(max(0,1-s2**2))
        m2=min(m2,4*M-8*G-A-Fv); cnt+=1
print('%d cases; smallest slack in (7.49): %.4f, in (7.54): %.4f (sampling error about 1e-2)'%(cnt,m1,m2))
