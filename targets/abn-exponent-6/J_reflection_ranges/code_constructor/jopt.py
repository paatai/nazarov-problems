# Curated by Paata Ivanisvili
# optimal reflection scheme (numerical): K=[-1/2,1/2]; weights bR(s), bL(u) at distance s,u from K; right mirrors v in [A,B], left mirrors v' in [A1,B1] (mirror c=v/2, -v'/2).
# closure of the weights under the mirrors; all points outside K must be carried to x1; cost = E_{x1}(weights), exit from K. returns the best cost over the ranges
import numpy as np, sys
D=0.02; NM=150      # grid step, number of cells (distance up to 3)
S=(np.arange(NM)+.5)*D
def smax(w,lo,hi):
    # out[i]=max w[j], S[j] in [S[i]+lo,S[i]+hi]
    n=len(w); out=np.zeros(n); a=int(round(lo/D)); b=int(round(hi/D))
    for i in range(n):
        j0=i+a; j1=min(n,i+b+1)
        if j0<j1: out[i]=w[j0:j1].max()
    return out
def closure(bR,bL,A,B,A1,B1):
    r=bR.copy(); l=bL.copy()
    for it in range(40):
        r0,l0=r.copy(),l.copy()
        l=np.maximum(l,smax(r,A,B)); r=np.maximum(r,smax(l,A1,B1))
        for w,b in ((r,B),(l,B1)):
            if b>1+D/2:
                m=int(round((b-1)/D))
                for i in range(min(m,len(w))):
                    j1=m-i   # s'+t<=b-1
                    if j1>i+1: w[i]=max(w[i],w[i+1:j1].max())
        if (r==r0).all() and (l==l0).all(): break
    return r,l
def carried(x1,A,B,A1,B1,Y0=2.4):
    # intervals reachable backwards from x1; positions grid
    h=D; Y=np.arange(-Y0-1.5,Y0+1.5+h/2,h); n=len(Y); G=np.zeros(n,bool); G[int(round((x1-Y[0])/h))]=True
    ks=[int(round(v/h)) for v in (A,B,A1,B1)]
    for it in range(12):
        idx=np.nonzero(G)[0]; H=G.copy(); z=-Y[0]/h
        yi=np.arange(n)-z    # position in units h
        cs=np.concatenate([[0],np.cumsum(G)])
        # Y>v/2, v-Y in G, v in [A,B]: Y'=v-Y in [A-Y,B-Y], v=Y+Y' < 2Y  -> Y'<Y
        lo=np.maximum(ks[0]-yi,-1e9); hi=np.minimum(ks[1]-yi,yi-1); a=np.clip(np.ceil(lo+z).astype(int),0,n); b=np.clip(np.floor(hi+z).astype(int)+1,0,n); ok=b>a; H|=ok&((cs[np.maximum(b,a)]-cs[a])>0)
        # left: Y<-v'/2, Y'=-v'-Y in G: Y' in [-B1-Y,-A1-Y], Y'>Y
        lo=np.maximum(-ks[3]-yi,yi+1); hi=-ks[2]-yi; a=np.clip(np.ceil(lo+z).astype(int),0,n); b=np.clip(np.floor(hi+z).astype(int)+1,0,n); ok=b>a; H|=ok&((cs[np.maximum(b,a)]-cs[a])>0)
        if (H==G).all(): break
        G=H
    out=(np.abs(Y)>.5+h/2)&(np.abs(Y)<Y0)
    return G[out].all(),G,Y
def Pr(x1): a=.5+x1; b=.5-x1; f=lambda s: 2/np.pi*np.arctan(np.sqrt(s*a/((1+s)*b))); return np.diff(f(np.arange(NM+1)*D))
def cost(x1,r,l): return (Pr(x1)*r).sum()+(Pr(-x1)*l).sum()
def best(x1,bR,bL,full=False,NR=None,NL=None):
    """NR=(first point, last point) of the near part on the right (weight infinity), NL left"""
    a=.5+x1; a1=.5-x1; res=(9.,)
    As=[v for v in np.arange(0.02,a+1e-9,.06)]+[a]; A1s=[v for v in np.arange(0.02,a1+1e-9,.06)]+[a1]
    lo=NR[1] if NR else 0.; lo1=NL[1] if NL else 0.; Bs=[1.,1.2,1.4,1.7,2.,2.5]; B1s=Bs
    if NR: Bs=[1.]
    if NL: B1s=[1.]
    for B in Bs:
        for B1 in B1s:
            for A in As:
                if A<lo-1e-9: continue
                for A1 in A1s:
                    if A1<lo1-1e-9: continue
                    # keep only nearly maximal pairs: skip if larger A or A1 is possible (monotone): handled by minimum
                    r,l=closure(bR,bL,A,B,A1,B1); c=cost(x1,r,l)
                    if c<res[0]-1e-12 and carried(x1,A,B,A1,B1)[0]: res=(c,A,B,A1,B1)
    return res if full else res[0]
if __name__=='__main__':
    import jq2,time
    t0=time.time()
    for (p,q) in ((.96,1.),(.6,1.06),(.6,.8),(1.16,1.2),(.7,1.3),(1.46,1.5),(1.96,2.)):
        bR=np.where((S>p)&(S<q),1.,0.); bL=np.zeros(NM); out=[]
        for x1 in (-.16,-.08,0.,.08,.16,.24,.32):
            b=best(x1,bR,bL,True); old=jq2.cost(x1,[(p,q,1.)],[]) if abs(x1)<.2 else np.nan; out.append('%.2f: %.3f (J++ %.3f) A%.2f B%.1f A1 %.2f B1 %.1f'%((x1,b[0],old)+b[1:]) if len(b)>1 else '%.2f none'%x1)
        print('block',p,q,' | '.join(out),'%.0fs'%(time.time()-t0),flush=True)
