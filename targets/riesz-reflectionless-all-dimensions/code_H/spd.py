# Curated by Paata Ivanisvili
# dictionary: B-splines (in log radius, spacing De) along rays; rings are the nodes (spacing D(a)=min(dt, a pi/dta))
from mk2 import *
def bs(u): u=np.abs(u); return np.where(u<1,2/3-u**2+u**3/2,np.where(u<2,(2-u)**3/6,0.))
class DicS(Dic):
    def __init__(o,sm,rx,r0,tx=-3.,oz=-4.,zt=6.5,xt=.4,dt=.45,dta=1.8,De=.6,r=.6,Kt=70):
        # rx, r0: list of (alpha, De, tlow, thigh)
        o.sm=sm;o.T=round(np.exp(2*tx),6); Z=[];nat=[];rows=[];cols=[];vals=[];k=0;nz=0;o.lab=[]
        for c,L in ((1,rx),(0,r0)):
            for a,De_,tl,th in L:
                D=min(dt,min(a,1-a)*pi/dta); ts=np.arange(tl+D/2,th+1e-9,D); Z.append(pol(float(c),ts,a)); nt=(np.exp(2*ts) if c==1 else np.where(ts<0,np.exp((3-1.5*sm)*ts),np.exp((3-sm)*ts)))*D; nat.append(nt)
                for ce in np.arange(tl,th+De_*1.01,De_):
                    v=bs((ts-ce)/De_); m=np.nonzero(v>0)[0]
                    if len(m)==0: continue
                    rows+=list(nz+m);cols+=[k]*len(m);vals+=list(v[m]);k+=1;o.lab.append((c,a,ce))
                nz+=len(ts)
        Z=np.concatenate(Z);o.ng=len(Z);rd=lambda v:np.array([float('%.6g'%x) for x in v]);Z[:,1]=rd(Z[:,1]);Z[:,2]=rd(Z[:,2]);o.nat=np.concatenate(nat);o.C=sp_.csr_matrix((vals,(rows,cols)),shape=(o.ng,k));o.nc=k;o.n=k+2
        o.h0=round(np.exp(oz),6);o.r=r;hk=o.h0*r**np.arange(Kt);o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]);o.Kt=Kt
    def B(o,s):
        ng=o.ng;Z=o.Z[:ng];W=W_(Z);sc=o.nat*np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.75*(s-o.sm)),W**(-.5*(s-o.sm))));hk=o.h0*o.r**np.arange(o.Kt);a0=3-1.5*s
        top=sp_.hstack([sp_.csr_matrix((ng,1)),sp_.diags(sc) @ o.C,sp_.csr_matrix((ng,1))]); bot=sp_.csr_matrix((hk**a0,(np.arange(o.Kt),np.full(o.Kt,o.n-1))),shape=(o.Kt,o.n)); return sp_.csr_matrix(sp_.vstack([top,bot]))
    def ringw(o,w): return np.concatenate([[w[0]],o.C @ w[1:-1],[w[-1]]])
if __name__=="__main__":
    sm=1.35;CH,tH=.053,1.4; Y=fine(); A=[.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.95]
    for name,rx,r0,kw in (('11/11 De .8',[(a,.8,-3.,.4) for a in A],[(a,.8,-4.,6.5) for a in A],{}),('11/11 De .5',[(a,.5,-3.,.4) for a in A],[(a,.5,-4.,6.5) for a in A],{}),('13/13 De .5',[(a,.5,-3.,.4) for a in [.025]+A+[.975]],[(a,.5,-4.,6.5) for a in [.025]+A+[.975]],{})):
        t=time.time(); Dc=DicS(sm,rx,r0,**kw); Ms=[Mat(Par(sm,CH,tH),Dc,Y)]; print(name,'rings',Dc.ng,'columns',Dc.n,'%.0fs'%(time.time()-t),flush=True)
        w,kap,E,st,mn=solve_ex(Ms,0,0.0002); q=Ms[0]; S=q.G @ w-q.g-kap*q.f; i=np.argsort(S)[:1]
