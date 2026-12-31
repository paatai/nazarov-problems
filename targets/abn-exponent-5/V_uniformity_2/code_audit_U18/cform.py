# Curated by Paata Ivanisvili
# Limit regime of line C's formula: exponent A_x(S,Sigma) of sup{|F(x)|^2 : F in PW_{t Sigma}, int_{R\S}|F|^2<=1} (= 2 pi t A_x) against |Sigma| u_S(x),
# at x in a SHORT component next to a LONG one (points that no mirror reaches). |Sigma|=1.
import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','abn-exponent-4','P_point_reflection','code_audit_PR'))
import numpy as np, time
from expo2 import pointwise
from ucheck import uvals
def slope(S,Sig,x,um,ts):
    v=np.array([pointwise(S,[],Sig,float(t),x,Amax=1.1*um+.05)[0] for t in ts]); return np.array([np.polyfit(2*np.pi*np.array(ts,float),v[:,i],1)[0] for i in range(len(x))])
def sigset(L,G):
    L=np.array(L)/sum(L); x=0;o=[]
    for i,l in enumerate(L): o.append((x,x+l)); x+=l+(G[i] if i<len(G) else 0)
    c=(o[0][0]+o[-1][1])/2; return [(float(a-c),float(b-c)) for a,b in o]
if __name__=="__main__":
    t0=time.time(); rng=np.random.default_rng(5); best={}
    Ss={'L=1,J=.1,h=.02':([(0,1),(1.02,1.12)],1.0713),'L=1,J=.1,h=.1':([(0,1),(1.1,1.2)],1.1487),'J=.1 between two L=.5,h=.05':([(0,.5),(.55,.65),(.7,1.2)],.5937),'L=1, 3 short .1, h=.1, last one':([(0,1),(1.1,1.2),(1.3,1.4),(1.5,1.6)],1.5487)}
    for nm,(S,x) in Ss.items():
        u=float(uvals(S,[x])[0]); um=max(uvals(S,[a+(b-a)*f for a,b in S for f in (.25,.5,.75)])); print(nm,'u_S(x)=%.4f, max u_S=%.3f'%(u,um),flush=True)
        ts=(14,18,22,26,30); r0=slope(S,[(-.5,.5)],[x],um,ts)[0]/u; print('   Sigma=interval: ratio %.3f'%r0,flush=True); R=[]
        while time.time()-t0<240*(1+list(Ss).index(nm)):
            k=rng.integers(2,5); L=rng.dirichlet(np.ones(k)*1.5); G=10**rng.uniform(-1.6,.5,size=k-1); Sig=sigset(L,G)
            if min(L)<.04: continue
            r=slope(S,Sig,[x],um,ts)[0]/u; R.append((r,np.round(L,2).tolist(),np.round(G,3).tolist()))
        R.sort(key=lambda z:-z[0]); print('   %d random Sigma (2-4 components): largest ratios'%len(R),[(round(z[0],3),z[1],z[2]) for z in R[:3]],flush=True)
