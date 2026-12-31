# Curated by Paata Ivanisvili
# Exponent model of Step 3 (T -> infinity, p = T^0): h = T^-x, g = T^y; a(x) = log_T A(T^-x), b(y) = log_T B(T^y).
# a nonincreasing in x with slope in [-1,0], a>=0, a>= -x ; b nondecreasing in y with slope in [0,1], b>=0, b>= y-1.
# Growth at x (slope != 0) needs: exists s in [-a(x), x] (sigma = T^-s in [h,A(h)]) with b(s) >= a(x)+(x+s)*(1-om)... for loss (sigma/h)^omS and |Sigma_{1/sigma}|:
#   b(s) >= a(x) + x - omS*(x-s)          [ (12.4): B(1/sigma) >= A(h)/h*(h/sigma)^omS ]
# Growth of Sigma at y needs: exists t in [y, 1+b(y)] (tau = T^t) with a(t) >= 1+b(y)-y-omG*(t-y)
# We compute the LARGEST pair (a,b) allowed by these rules (monotone iteration from above) and look at bad growth scales a(x) > -x (A(h) >> h).
import numpy as np
def run(omS,omG,X=4.0,n=161,mode='sig'):
    xs=np.linspace(-X,X,n); d=xs[1]-xs[0]          # x-grid for S and y-grid for Sigma
    a=np.maximum(0,X-xs)+0.0; b=np.maximum(0,xs+X)+0.0  # start: maximal growth everywhere
    tol=1e-9
    def okS(i,a,b):
        x=xs[i]; s=xs[(xs<=x+tol)&(xs>=-a[i]-tol)]
        if s.size==0: return True
        bb=np.interp(s if mode=='sig' else np.full_like(s,x),xs,b); return np.any(bb>=a[i]+x-omS*(x-s)-2*d)
    def okG(i,a,b):
        y=xs[i]; t=xs[(xs>=y-tol)&(xs<=1+b[i]+tol)]
        if t.size==0: return True
        aa=np.interp(t if mode=='sig' else np.full_like(t,y),xs,a); return np.any(aa>=1+b[i]-y-omG*(t-y)-2*d)
    for it in range(4000):
        a2=np.zeros(n); b2=np.zeros(n)
        # rebuild a from fine scales (large x) to coarse: grow by slope 1 if allowed at the current value, never above old a
        cur=0.0
        for i in range(n-1,-1,-1):
            a2[i]=min(cur,a[i]) ; tmp=a2.copy(); 
            cur=a2[i]+(d if okS(i,np.where(np.arange(n)==i,a2[i],a),b) else 0)
        cur=0.0
        for i in range(n):
            b2[i]=min(cur,b[i]); cur=b2[i]+(d if okG(i,a2,np.where(np.arange(n)==i,b2[i],b)) else 0)
        if np.abs(a2-a).max()+np.abs(b2-b).max()<1e-12: break
        a,b=a2,b2
    bad=[(round(xs[i],2),round(a[i],2)) for i in range(n-1) if a[i]-a[i+1]>d/2 and a[i]>-xs[i]+6*d]
    return it,bad,a,b,xs
if __name__=="__main__":
  for nm,oS,oG,mode in (('(12.2): 1/2,1/2, Sigma_{p/sigma}',.5,.5,'sig'),("(MS'): 0,0",0,0,'sig'),('0 and .9',0,.9,'sig'),('.3,.7',.3,.7,'sig'),('.7,.7',.7,.7,'sig'),('1/2,1/2 but Sigma_{p/h}',.5,.5,'h')):
      it,bad,a,b,xs=run(oS,oG,mode=mode); print(f"{nm:36s} iterations {it:4d}  bad growth scales of S (x,a): {len(bad)}", bad[:3], '...' if len(bad)>3 else '')
