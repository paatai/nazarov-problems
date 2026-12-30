# Curated by Paata Ivanisvili
# ball arithmetic certificate: for r in [r0,1], g in [g0,(1+r)/2]:  (1.2)-bound <= 1+r  OR  [Y2<=1+r and Y2*omega(sigma) <= 1+r-sech(sigma) for all sigma>=0]
import sys, time
from flint import arb, ctx
ctx.prec=80
pi=arb.pi()
def I(a,b): 
    a=arb(a);b=arb(b); return ((a+b)/2)+arb(0,(b-a).abs_upper()/2)
def Lam(c): return ((pi*c/4).cos()/(pi*c/4).sin()).log()
def le(x,y): return bool(y-x>=0)
def sig_ok(r,g,Y2,lo,hi,depth=0):
    s=I(lo,hi); T0=((g+r)/(1+g+r)).sqrt()
    # monotone bounds in sigma: omega at hi, sech at lo
    om=(2/pi)*((arb(hi).exp()*T0).atan()); rhs=1+r-1/arb(lo).cosh()
    if le(Y2*om,rhs): return True
    if depth>16: return False
    m=(lo+hi)/2; return sig_ok(r,g,Y2,lo,m,depth+1) and sig_ok(r,g,Y2,m,hi,depth+1)
def box(rl,rh,gl,gh):
    r=I(rl,rh); g=I(gl,gh); sb=(1+r)/2
    if gl>=(1+rh)/2: return True
    T=sb+g; c=g/T
    # sharper: c increasing in g, decreasing in r ; T increasing in both
    cl=arb(gl)/((1+arb(rh))/2+arb(gl)); Th=(1+arb(rh))/2+arb(gh)
    psi=(2*Th/pi)*Lam(cl)          # upper bound of (2T/pi)Lam(c)
    if le(psi+(1-arb(rl))/2,1+arb(rl)): return True
    for Y2 in (arb(rh)*(1+(1+arb(rh))/(2*arb(gl))), psi):
        if le(Y2,1+arb(rl)):
            smax=6.0
            if le(Y2,1+arb(rl)-1/arb(smax).cosh()) and sig_ok(r,g,Y2,0.0,smax): return True
    return False
def rec(rl,rh,gl,gh,d=0):
    global cnt
    cnt+=1
    if box(rl,rh,gl,gh): return True
    if d>26: print('FAIL',rl,rh,gl,gh); return False
    if (rh-rl)/max(rl,.02)>(gh-gl): m=(rl+rh)/2; return rec(rl,m,gl,gh,d+1) and rec(m,rh,gl,gh,d+1)
    m=(gl+gh)/2; return rec(rl,rh,gl,m,d+1) and rec(rl,rh,m,gh,d+1)
if __name__=="__main__":
    r0=float(sys.argv[1]); g0=float(sys.argv[2]); r1=float(sys.argv[3]); cnt=0; t=time.time(); ok=True
    n=16
    for i in range(n):
        a=r0*(r1/r0)**(i/n); b=r0*(r1/r0)**((i+1)/n)
        for j in range(8):
            gl=g0+(1.0-g0)*j/8; gh=g0+(1.0-g0)*(j+1)/8
            ok=rec(a,min(b,1.0),gl,gh) and ok
            if not ok: break
        if not ok: break
    print('certified' if ok else 'not certified',r0,r1,g0,'boxes',cnt,'time',round(time.time()-t,1))
