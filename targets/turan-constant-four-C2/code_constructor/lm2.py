# Curated by Paata Ivanisvili
# for given s: maximise the removal functional b(nu,C)=int_0^1 log|Phi| - (1/2)log(C^2+s^2/4) - C subject to C(nu) >= C1 (=log 4) and the LP constraints; variants of constraint sets
from lm import *
def maxb(s,C1v=np.log(4),opt=True,C1=True,starts=(0,1),iters=60,**k):
    S=LM(s,opt=opt,C1=C1,**k); ex=(np.concatenate([-S.k,[0]])[None],S.k0-C1v); best=None
    for st in starts:
        r=S.lp(-S.k if st==0 else -((S.mid>0)&(S.mid<1)).astype(float),extra=ex)
        if r.status!=0: return None
        x=r.x[:S.n];C=S.val(x);b,P=S.rem(x,C);tr=.5
        for it in range(iters):
            g=((np.conj(P)/abs(P)**2)[:,None]*(-S.Gt+1j*np.pi*S.Den)).real.T @ S.wt-(1+C/(C*C+s*s/4))*S.k; d=tr*np.maximum(x,.05*S.w)
            r=S.lp(-g,extra=ex,bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)])
            if r.status!=0: tr/=2;continue
            x2=r.x[:S.n];C2=S.val(x2);b2,P2=S.rem(x2,C2)
            if b2>b+1e-7: x,C,b,P=x2,C2,b2,P2;tr=min(.5,tr*1.2)
            else: tr/=2
            if tr<1e-3: break
        if best is None or b>best[0]: best=(b,C,x[(S.mid>0)&(S.mid<1)].sum(),r.x[S.n] if r.status==0 else None)
    return best
if __name__=="__main__":
    for s in (.4,.5,.6,.8,1.,1.3,1.7,2.2,3.,4.,6.):
        out=[]
        for kw in (dict(),dict(C1=False),dict(opt=False,C1=False)):
            o=maxb(s,**kw); out.append(None if o is None else [round(float(v),3) if v is not None else None for v in o])
        print("s=%.1f: max b with C>=log4 [b,C,mass in (0,1),D(0)]: full %s | no C1 %s | only D in [0,1] %s"%(s,*out),flush=True)
