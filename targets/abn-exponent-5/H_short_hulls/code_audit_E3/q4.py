# Curated by Paata Ivanisvili : rigorous check of (Q4) of SHORT_HULLS_E.md: 1-W(m#;e) > min(dh, e+2g+Phi(m)) with own table; e in [2e-5,h-1]
# splittings [m-x|g|1+e-m|g|x], 0<=x<=m/2, covered by boxes [m-x1|g|1+e-m|g|x2] (no (M5)); search in double, final inequalities in interval arithmetic
import sys,math
from fractions import Fraction as Fr
import center as C
lev,up,dn=C.lev,C.up,C.dn
def split_ok(m,g,X,iv,one=1.):       # level of the middle block <= 1 for all splittings ?
    st=[(0.,m*.5,0)]; first=True
    # one-sided
    if lev([X,m],[g],0,iv)>one: return False
    # geometric start near 0
    bs=[0.]; x=g*.05
    while x<m*.5: bs.append(x); x*=1.7
    bs.append(m*.5); st=[(a,b,0) for a,b in zip(bs[:-1],bs[1:])]
    while st:
        a,b,d=st.pop(); v=lev([up(m-a),X,b],[g,g],1,iv)
        if v<=one: continue
        if d>9: return False
        c=.5*(a+b); st+=[(a,c,d+1),(c,b,d+1)]
    return True
def run(tab,h,dh,q,e0=2e-5):
    H=Fr(h); ms=float(Fr(1,5)-Fr(4,5)*(H-1)); ms=dn(ms); e=e0; top=float(H-1); worst=(9,0); bad=0; n=0; C.cnt[0]=0
    while e<top:
        e2=min(up(e*q),up(top)); psi=dn(1-lev([up(1-ms),ms],[dn(e)],0,1))    # smaller gap: safe
        if psi>dh: r=psi/dh
        else:
            best=None
            for k in range(0,140):
                m=max(1.05*e2,1e-4)*1.05**k
                if m>ms: break
                X=up(up(1+e2)-m)
                if not split_ok(m,.3,X,0,1-3e-5): continue
                a,b=1e-6,.3
                for _ in range(16):
                    g=math.sqrt(a*b)
                    if split_ok(m,g,X,0,1-3e-5): b=g
                    else: a=g
                xi=e2+2*b+float(tab.Phi(Fr(m)))
                if best is None or xi<best[0]: best=(xi,m,b)
                elif xi>1.5*best[0]: break
            xi,m,g=best; m=float(m); X=up(up(1+e2)-m); t=0
            while not split_ok(m,g,X,1) and t<60: g*=1.002; t+=1
            xi=Fr(e2)+2*Fr(g)+tab.Phi(Fr(m)); r=psi/up(float(xi)) if split_ok(m,g,X,1) else 0
        n+=1
        if r<worst[0]: worst=(r,e)
        if r<=1: bad+=1; 
        if r<=1 and bad<4: print('   fails at e=%.4g: psi %.5f ratio %.4f'%(e,psi,r))
        e=dn(e*q)
    print('h=%s dh=%s m#=%.4f cells %d (ratio %.3f): %s ; smallest quotient %.4f at e=%.4g ; interval evaluations %d'%(h,dh,ms,n,q,'VERIFIED in interval arithmetic' if not bad else 'FAILS in %d cells'%bad,worst[0],worst[1],C.cnt[0]),flush=True)
if __name__=="__main__":
    tab=C.Tab(sys.argv[1])
    for a in sys.argv[2:]: h,dh,q=a.split(','); run(tab,h,float(dh),float(q))
