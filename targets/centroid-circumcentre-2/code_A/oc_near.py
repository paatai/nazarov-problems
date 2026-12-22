# Curated by Paata Ivanisvili
"""Neighbourhood of the equality case: |sigma|<=s0, 1-rho^2<=lam0*kappa^2.
(I.1) d/d rho M1c < 0, (I.2) d^2/d sigma^2 M1c(sigma,1) > 0 on [0,s0];  (I.3),(I.4) the same for M3c on sigma in [-s0,0].  Values and first derivatives at (0,1) vanish (proved in the text)."""
import sys
from flint import arb, arb_series, ctx
from oc_common import Dim, iv
def M1c(q,sig,rho,fc):
    d=q.d; tau=(rho*rho-sig*sig).sqrt(); u0=(sig/rho).asin(); th=(q.eta/rho).acos(); u1,u2=u0-th,u0+th; he=q.eta-sig/d; uR=u0+(he/rho).acos()
    Yc=(q.th0*fc).cos(); uc=u0+(Yc/rho).acos(); Wc=q.W(sig,Yc,uc)
    G=q.P(sig,tau,u2)-q.P(sig,tau,u1); Lam=q.P(sig,tau,u2)-q.P(sig,tau,uR)+uR.cos()**(d-1)*he/q.dd
    return (Wc*Lam-(1-q.g*sig)*G)/q.N
def M3c(q,vs,rho,fc,full=False):
    d=q.d; sig=-vs; s=q.g*vs; f=1+s; tau=(rho*rho-sig*sig).sqrt(); u0=(sig/rho).asin(); th=(q.eta/rho).acos(); u1=u0-th; he=q.eta+vs/d; thh=(he/rho).acos(); u1p=u0-thh
    Yc=(q.th0*fc).cos(); uc=u0+(Yc/rho).acos(); Wc=q.W(sig,Yc,uc); K=Wc*vs/(d*f); y=q.eta+K
    for _ in range(2): y=q.eta+K*(he/y)**d
    ya=q.eta+K*(he/y)**d; ua=u0+(ya/rho).acos()
    EL=f*(1-(-(q.dd/he)*(q.L(sig,tau,u1p)-q.L(sig,tau,u1))).exp())
    win=(ya/ua.cos())**(d-1)*(EL*(u1p.cos()/he)**(d-1)+q.dd/he**d*f*(q.P(sig,tau,ua)-q.P(sig,tau,u1p)))
    r=Wc*(ya/y)**d-win
    return (r,ya,he,Wc,f,Yc,y) if full else r
def ser(x,n):  # x + h
    return arb_series([x,1],n)
def cst(x,n): return arb_series([x],n)
def main(d,s0,lam0,fc,ns,nr):
    q=Dim(d); s0=arb(s0); r0=(1-arb(lam0)*q.kap**2).sqrt(); ok=True; mn={}
    for i in range(ns):
        sb=iv(s0*i/ns,s0*(i+1)/ns)
        c=M1c(q,ser(sb,3),cst(arb(1),3),arb(fc))[2]; mn['I.2']=min(mn.get('I.2',9),float(c.lower())); ok&=bool(c>0)
        c=M3c(q,ser(sb,3),cst(arb(1),3),arb(fc))[2]; mn['I.4']=min(mn.get('I.4',9),float(c.lower())); ok&=bool(c>0)
        for j in range(nr):
            rb=iv(r0+(1-r0)*j/nr,r0+(1-r0)*(j+1)/nr)
            c=M1c(q,cst(sb,2),ser(rb,2),arb(fc))[1]; mn['I.1']=max(mn.get('I.1',-1e9),float(c.upper())); ok&=bool(c<0)
            c=M3c(q,cst(sb,2),ser(rb,2),arb(fc))[1]; mn['I.3']=max(mn.get('I.3',-1e9),float(c.upper())); ok&=bool(c<0)
            r,ya,he,Wc,f,Yc,y=M3c(q,sb,rb,arb(fc),True)          # y = second iterate Y2, ya = eta+(Wc vs/(d f))(he/Y2)^d
            ok&=bool(f<Wc) and bool(ya<Yc) and bool(Wc*(he/y)**d>f)   # the last one is ya > he, divided by vs/(d f)
    print('d=%d near region s0=%s lam0=%s: %s'%(d,float(s0),lam0,'VERIFIED' if ok else 'FAILED'),{k:round(v,4) for k,v in mn.items()},flush=True); return ok
if __name__=="__main__":      # usage: python3 oc_near.py 3,4,5,6,7,8
    a=sys.argv[2:]+['0.05','0.02','0.6','1000','4'][len(sys.argv)-2:]
    for d in map(int,sys.argv[1].split(',')): main(d,a[0],a[1],a[2],int(a[3]),int(a[4]))
