# Curated by Paata Ivanisvili
# necessary conditions of Theorem E1 for S = interval, |S|=1:  max_{i>=2} u_Sigma <= beta ; max u_Sigma <= (h-M)/2+beta
import numpy as np
from mart import solve
def params(a,b,reltie=1e-9):
    """order by length (ties: optimal is not searched, stable order), d_j=min distance to longer (earlier) ones"""
    L=b-a; idx=np.argsort(-L,kind='stable'); d=np.full(len(a),np.inf)
    for p in range(1,len(idx)):
        j=idx[p]; o=idx[:p]; dist=np.where(a[o]>a[j],a[o]-b[j],a[j]-b[o]); d[j]=dist.min()
    return L,idx,d
def beta_a(L,idx,d):
    h=L[idx[0]];M=L[idx[1]]; r=(L[idx[1:]]/d[idx[1:]]).max(); return .5*np.sqrt(M*(1+r)*(M+r*h)),r
def beta_b(L,idx,d):
    """best admissible (g,c,q)"""
    h=L[idx[0]];M=L[idx[1]]; best=np.inf; arg=None; dd=d[idx]; ll=L[idx]; P=len(idx)
    qs=range(2,P+1) if P<60 else sorted(set(list(range(2,40))+list(np.unique(np.geomspace(40,P,40).astype(int)))))
    for q in qs:
        gm=dd[1:q].min(); 
        for g in np.r_[gm,gm*np.linspace(.05,.98,25)]:
            c=(ll[q:]/np.minimum(dd[q:],g)).max() if q<P else 0.0
            if c*g>M*(1+1e-12): continue
            v=.5*np.sqrt((g+M)*(g+h))*(np.log(1+M/g)+c-np.log(1+c))
            if v<best: best=v;arg=(q,g,c)
    return best,arg
def fill(x,y,M,r,mind,out,smin):
    """fill the gap (x,y) between longer clusters with intervals of length<=M, distance>=len/r to longer ones"""
    G=y-x; s=min(M,G/(1+2/r))
    if s<smin: return
    # as many as possible of length s with spacing s/r
    n=max(1,int(np.floor((G-s/r)/(s+s/r)+1e-9))); free=G-n*s; gp=free/(n+1); pos=x
    for i in range(n):
        aa=pos+gp; out.append((aa,aa+s)); fill(pos,aa,s,r,mind,out,smin); pos=aa+s
    fill(pos,y,s,r,mind,out,smin)
def build(h,M,r,nright,nleft,smin,fillgaps=True):
    out=[(-h,0.0)]; pos=0.0; big=[]
    for i in range(nright): aa=pos+M/r; big.append((aa,aa+M)); pos=aa+M
    pos=-h
    for i in range(nleft): bb=pos-M/r; big.append((bb-M,bb)); pos=bb-M
    allb=sorted(out+big); res=list(allb)
    if fillgaps:
        for (p,q),(s,t) in zip(allb[:-1],allb[1:]): fill(q,s,M,r,None,res,smin)
    res=np.array(sorted(res)); return res[:,0],res[:,1]
def test(a,b,verbose=False):
    L,idx,d=params(a,b); H,_=solve(a,b); u2=H[idx[1:]].max(); u=H.max(); ba,r=beta_a(L,idx,d); bb,arg=beta_b(L,idx,d); h=L[idx[0]];M=L[idx[1]]
    return u2/ba,u2/bb,u/((h-M)/2+ba),u/((h-M)/2+bb),r,arg,len(a)
if __name__=="__main__":
    print('columns: u2/beta_a, u2/beta_b, max u/((h-M)/2+beta) for (a),(b), r, (q,g,c), P')
    for h in (1,3,10,50,200):
        for r in (.3,1,3,10):
            for nr,nl in ((1,0),(6,0),(20,0),(8,8)):
                a,b=build(h,1.0,r,nr,nl,1/r/12 if r>=1 else .2); 
                if len(a)>420: continue
                v=test(a,b); print(f"h={h} r={r} n=({nr},{nl}): "+" ".join(f"{x:.3f}" for x in v[:4])+f" r={v[4]:.3f} (q,g,c)=({v[5][0]},{v[5][1]:.2f},{v[5][2]:.2f}) P={v[6]}",flush=True)
