# Curated by Paata Ivanisvili
# floating point search: for the nodes om_j=j/N a certificate for  l_j*kappa + E(om_j) - D1*nrm  with all blocks >= t I
import os; os.environ['OMP_NUM_THREADS']='1'
from solve import *
from multiprocessing import Pool
N=1024; D0=0.005; D1=0.0085; CAP=40.0
def lfun(om):
    c=(1-om**2)/(1+om**2)
    if c<1e-9: return CAP
    s=2*om/(1+om**2); phi=[float(x) for x in TABQ['phi']]; y=0.5*c*horner(TABQ['phi'],c,float)+s*s*horner(der(TABQ['phi']),c,float); eta=c*horner(TABQ['eta1'],c,float)
    Y=(y-eta-D0)/c
    return min(Y-0.002, 8+0.8*(Y-8), CAP)
def work(j):
    global S
    if 'S' not in globals(): S=SDP(4)
    om=j/N; c=(1-om**2)/(1+om**2); s=2*om/(1+om**2); b=build(c,s,float); E=pp*(0.5*horner(TABQ['eta1'],c,float))+b['quad']+b['cub']*c
    l=lfun(om); J=S.vec(E)+l*S.vec(kap)-D1*S.vec(nrm)
    st,t,v,_,_=S.solve(om,dfix=0.0,Jfun=lambda c,s:J)
    return j,st,t,l,v
if __name__=='__main__':
    t0=time.time()
    with Pool(8) as P: R=P.map(work,range(N+1),chunksize=8)
    ts=np.array([r[2] for r in R]); print('time %.0f'%(time.time()-t0),'min t',ts.min(),'at',ts.argmin()/N,'bad status',[ (r[0],r[1]) for r in R if r[1]!='Solved'][:10],'n neg',(ts<=1e-6).sum())
    np.savez('nodes.npz',N=N,l=np.array([r[3] for r in R]),v=np.array([r[4] for r in R]),t=ts)
