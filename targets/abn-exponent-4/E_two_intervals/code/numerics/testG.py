# Curated by Paata Ivanisvili
# Theorem G' against exact values: log 1/delta(S,Sigma) <= 2(s+g)|S| log cot(pi g/(4(s+g))) (+O(log)); Sigma = N intervals, lengths <= s, gaps >= g
import sys, math, numpy as np, time
from multiprocessing import Pool
import hp
from flint import ctx
def solve2(S,G):   # denser quadrature than hp.solve
    src=open('hp.py').read().replace('1.7*hull','2.9*hull').replace('extra=26','extra=36'); ns={'__name__':'hp2'}; exec(compile(src,'hp2','exec'),ns); ns['ctx'].prec=700; return ns['solve'](S,G)[0]
def bound(s,g,L): return 2*(s+g)*L*math.log(1/math.tan(math.pi*g/(4*(s+g))))
def one(seed):
    rng=np.random.default_rng(seed); N=int(rng.integers(2,5)); M=int(rng.integers(1,5)); T=float(rng.uniform(8,26)); q=math.sqrt(T); s=np.ones(N)*rng.uniform(.6,1,N) if rng.random()<.5 else np.ones(N); s=s/s.sum()*q; g=s.max()*float(rng.choice([.15,.3,.6,1.2])); G=[];x=0
    for v in s: G.append((x,x+v)); x+=v+g*float(rng.choice([1.,1.,1.6]))
    L=rng.dirichlet(np.ones(M)*1.5)*q; S=[];x=0
    for v in L: S.append((x,x+v)); x+=v+q*float(rng.exponential(.12))+1e-2
    c=(G[0][0]+G[-1][1])/2; G=[(l-c,r-c) for l,r in G]; a=solve2(S,G); return a,bound(s.max(),g,q),math.pi*T,N,M,g/s.max(),T
if __name__=='__main__':
    with Pool(8) as P: R=P.map(one,range(int(sys.argv[1])),chunksize=2)
    r=np.array([(a/b,b/c,(a-b)) for a,b,c,*_ in R]); print('runs',len(R),'max exact/bound %.3f'%r[:,0].max(),'max exact-bound %.3f'%r[:,2].max(),'bound/(pi T): min %.3f median %.3f'%(r[:,1].min(),np.median(r[:,1])))
    for x in sorted(R,key=lambda x:-x[0]/x[1])[:5]: print('  exact %.2f bound %.2f pi T %.2f N %d M %d g/s %.2f T %.1f'%x)
