# Curated by Paata Ivanisvili
"""Ball arithmetic verification of the ray conditions outside the neighbourhood of the equality case (constructor_A_part2.md).
Parts: P  0<=sigma<1/g ;  NE, NI  -s1<=sigma<0 with rho<=he, rho>=he ;  PL  sigma<=-s1, unweighted ;  NP near region, rays with Y>=Yc or left of the axis.
Boxes are bisected until every cell passes; the program stops with FAILED if a box becomes too small."""
import sys, time
from flint import arb, ctx
from oc_common import Dim, iv
def acs(x):          # enclosure of acos on the part of the ball x inside [-1,1]
    hi=x.upper(); lo=x.lower()
    if hi>=1: return arb(0).union(lo.acos()) if lo<1 else arb(0)
    return x.acos()
def le(a,b): return bool(a<=b)
def low0(W,sg):       # W=1+<n,e> >= 1-|e_h| = 1-sqrt(1-sigma^2) always; the ball W is not finite only near Y=1
    b=1-(1-sg*sg).sqrt(); return W.max(b) if W.is_finite() else b
def pos(x): return x.max(arb(0))
def cells(fn,nmax,n0=4):   # fn(xl,xh) certifies the cell [xl,xh]; adaptive bisection of [0,1]
    st=[(i,n0) for i in range(n0)]
    while st:
        i,n=st.pop()
        if fn(arb(i)/n,arb(i+1)/n): continue
        if n>=nmax: return False
        st+= [(2*i,2*n),(2*i+1,2*n)]
    return True
class Far:
    def __init__(s,d,s1,s0,lam0,fc):
        s.q=q=Dim(d); s.d=d; s.s1=arb(s1); s.s0=arb(s0); s.r0=(1-arb(lam0)*q.kap**2).sqrt(); s.fc=arb(fc); s.nmax=256; s.thn=(q.eta/s.r0).acos()
    # mean value forms: F(ub)-F(ua) with F'=(Y-eta)cos^m (dP) or (Y-eta)/cos (dL); the antiderivative is evaluated at mid points only
    def dP(s,sg,tau,rho,u0,ua,ub):
        q=s.q; m=q.m; x,y=arb(ua.mid()),arb(ub.mid()); v=-sg*(y.cos()**(m+1)-x.cos()**(m+1))/(m+1)+tau*(q.C(m+1,y)-q.C(m+1,x))-q.eta*(q.C(m,y)-q.C(m,x))
        return v+(rho*(ub-u0).cos()-q.eta)*ub.cos()**m*(ub-y)-(rho*(ua-u0).cos()-q.eta)*ua.cos()**m*(ua-x)
    def dL(s,sg,tau,rho,u0,ua,ub):
        q=s.q; x,y=arb(ua.mid()),arb(ub.mid()); l=lambda t:((1+t.sin())/t.cos()).log(); v=-sg*(y.cos()/x.cos()).log()+tau*(y-x)-q.eta*(l(y)-l(x))
        return v+(rho*(ub-u0).cos()-q.eta)/ub.cos()*(ub-y)-(rho*(ua-u0).cos()-q.eta)/ua.cos()*(ua-x)
    # ---- sigma>=0
    def boxP(s,sb,tb,near=False):      # tb: ball for th (rho=eta/cos th) , or rho if near
        q=s.q; d=s.d
        if near: rho=tb; th=(q.eta/rho).acos()
        else: th=tb; rho=q.eta/th.cos()
        tau=(rho*rho-sb*sb).sqrt(); u0=(sb/rho).asin(); u1,u2=u0-th,u0+th; he=q.eta-sb/d; f=pos(1-q.g*sb); Kp=q.Kpart(he); fac=q.dd/he**d; dP=lambda x,y:s.dP(sb,tau,rho,u0,x,y)
        if not near:
            uR=u0+acs(he/rho); G=pos(dP(u1,u2)); Lam=pos(dP(uR,u2))+uR.cos()**(d-1)*he/q.dd
            if not bool(q.W(sb,q.eta,u2)*Lam-f*G>0): return False
        top=arb(1) if not near else None
        aof=(lambda x: -th+x*(th+(s.Yc/rho).acos())) if near else (lambda x: th*(2*x-1))
        def fn(xl,xh):          # w and W increase with u: w at the right end, W at the left end
            a=aof(xl.union(xh)); u=u0+a; Y=rho*a.cos(); cu=u.cos()
            if a.upper()<=0:      # left half: g(u) <= (Y-eta)(u-u1) cmax^m
                cm=arb(1) if (u1.lower()<0 and u.upper()>0) else u1.cos().max(cu)
                if le(pos(a+th)*cm**q.m*Kp, cu**(d-1)*Y): return True
            uh=u0+aof(xh); al=aof(xl); gg=pos(dP(u1,uh)); w=(tau+sb*uh.tan())**(d-1)*fac*f*gg; Wu=low0(q.W(sb,rho*al.cos(),u0+al),sb)
            if le(w,Wu): return True
            if le(gg*Kp,cu**(d-1)*Y*(Y-q.eta)): return True
            wl=(tau+sb*(u0+al).tan())**(d-1)*fac*f*pos(dP(u1,u0+al)); return le((w-Wu)*Kp,fac*Y**d*f*(Y-q.eta)+(d-1)*sb*pos(wl))
        return cells(fn,256)
    # ---- sigma=-vs<0
    def geoN(s,vs,rho,th):
        q=s.q; d=s.d; sg=-vs; tau=(rho*rho-sg*sg).sqrt(); u0=(sg/rho).asin(); he=q.eta+vs/d; return sg,tau,u0,he
    def edge(s,sg,tau,rho,u0,he,f,ua,ub,w0,Kp,left):   # cells of an edge [ua,ub] (angles a), start value w0 at ua ; w=f-(f-w0)exp(-I)
        q=s.q; d=s.d
        def fn(xl,xh):          # w and W increase with u
            a=ua+xl.union(xh)*(ub-ua); u=u0+a; Y=rho*a.cos(); ah=ua+xh*(ub-ua); al=ua+xl*(ub-ua)
            I=pos(q.dd/he*s.dL(sg,tau,rho,u0,u0+ua,u0+ah)); w=f-(f-w0)*(-I).exp(); Wu=low0(q.W(sg,rho*al.cos(),u0+al),sg)
            if le(w,Wu): return True
            if left and a.upper()<=0:      # Y increases on [ua,a]: I <= dd/he (Y-eta)(u-ua)/min cos
                du=pos(a-ua); cm=(u0+ua).cos().min(u.cos())
                if le(f*du*Kp,cm*Y*(f-w)): return True
            return le((w-Wu)*Kp,(f-w)*pos(Y-q.eta)*q.dd/he*Y)
        return fn
    def boxNE(s,vs,yb):      # rho<=he : th = yb*thh, cos thh = eta/min(he,1)
        q=s.q; d=s.d; he=q.eta+vs/d; thm=acs(q.eta/he).min(q.th0); th=yb*thm; rho=q.eta/th.cos(); sg,tau,u0,he=s.geoN(vs,rho,th); f=1+q.g*vs; Kp=q.Kpart(he)
        I=pos(q.dd/he*s.dL(sg,tau,rho,u0,u0-th,u0+th))
        if not bool(f*(1-(-I).exp())<q.W(sg,q.eta,u0+th)): return False
        return cells(s.edge(sg,tau,rho,u0,he,f,-th,th,arb(0),Kp,True),256)
    def boxNI(s,vs,zb,plain=False,near=False):
        q=s.q; d=s.d; he=q.eta+vs/d
        rho=zb if near else he+(1-he)*zb
        th=acs(q.eta/rho); thh=acs(he/rho); sg,tau,u0,he=s.geoN(vs,rho,th); f=arb(1) if plain else 1+q.g*vs; Kp=q.Kpart(he); fac=q.dd/he**d; u1p=u0-thh; u1=u0-th
        E=f*(1-(-pos(q.dd/he*s.dL(sg,tau,rho,u0,u1,u1p))).exp()); e0=E*(u1p.cos()/he)**(d-1); amax=(s.Yc/rho).acos() if near else thh
        def win(al,ah):       # sup of w on [al,ah]: the bracket increases with u, Y/cos u = tau+sg*tan u decreases (sg<=0)
            return (tau+sg*(u0+al).tan())**(d-1)*(e0+fac*f*pos(s.dP(sg,tau,rho,u0,u1p,u0+ah)))
        def fi(xl,xh):
            al=-thh+xl*(thh+amax); ah=-thh+xh*(thh+amax); w=win(al,ah)
            if plain: return bool(w<1)
            a=al.union(ah); u=u0+a; Y=rho*a.cos()
            Wu=low0(q.W(sg,rho*al.cos(),u0+al),sg); xi=fac*Y**(d-1)*f*(Y-q.eta)-(d-1)*vs*w/Y
            if le(w,Wu) or le(w*Kp,xi*Y): return True
            if a.upper()<=0:
                cm=u1.cos().min(u.cos()); B=q.dd/he*(Y/he).max(arb(1))**(d-1)*f*pos(a+th)/cm
                if le(B*Kp,Y*(q.dd/he*f)-(d-1)*vs*B): return True
            return le((w-Wu)*Kp,xi*Y)
        if not cells(fi,s.nmax): return False
        if plain: return True
        if not cells(s.edge(sg,tau,rho,u0,he,f,-th,-thh,arb(0),Kp,True),256): return False
        if near: return True
        if le(f,q.W(sg,he,u0+thh)): return True
        w2=win(thh,thh).min(f); I=pos(q.dd/he*s.dL(sg,tau,rho,u0,u0+thh,u0+th))
        if not bool(f-(f-w2)*(-I).exp()<q.W(sg,q.eta,u0+th)): return False
        return cells(s.edge(sg,tau,rho,u0,he,f,thh,th,w2,Kp,False),256)
    def run(s,name,fn,x0,x1,y0,y1,nx,ny,skip=None,minw=1e-5,tmax=1e9):
        st=[(x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx,y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny) for i in range(nx) for j in range(ny)]; n=0; t0=time.time(); sm=1.
        while st:
            a,b,c,e=st.pop(); n+=1
            if skip and skip(a,b,c,e): continue
            if fn(iv(a,b),iv(c,e)): sm=min(sm,(b-a)/(x1-x0),(e-c)/(y1-y0)); continue
            if min((b-a)/(x1-x0),(e-c)/(y1-y0))<minw or time.time()-t0>tmax: print('   %s FAILED at'%name,(a,b,c,e),'after',n,'boxes, %.0fs'%(time.time()-t0),flush=True); return False
            if (b-a)/(x1-x0)>=(e-c)/(y1-y0): m=(a+b)/2; st+=[(a,m,c,e),(m,b,c,e)]
            else: m=(c+e)/2; st+=[(a,b,c,m),(a,b,m,e)]
        print('   %s verified: %d boxes, smallest relative side %.1e, %.0fs'%(name,n,sm,time.time()-t0),flush=True); return True
def main(d,s1='0.36',s0='0.05',lam0='0.02',fc='0.6',parts='P,NE,NI,PL,NP'):
    F=Far(d,s1,s0,lam0,fc); q=F.q; F.Yc=(q.th0*F.fc).cos(); f=float; ok=True
    # boxes have float corners. The ranges overlap by t=1e-12: they are enlarged, and the near region is used only strictly inside its verified range. th is cut at th0 (rho<=1).
    t=1e-12; smax=f((1/q.g).upper())+t; th0=f(q.th0.upper())+t; thn=f(F.thn.upper())+t; S0=f(F.s0)-t; S1=f(F.s1); dl=f(q.delta.upper())+t; r1=f(F.r0.lower())-t
    clip=lambda tb: tb.min(q.th0)
    print('d=%d'%d,flush=True)
    for p in parts.split(','):
        if p=='P': ok&=F.run('P  (0<=sigma<=1/g)',lambda s,t:F.boxP(s,clip(t)),0.,smax,0.,th0,8,8,skip=lambda a,b,c,x: b<=S0 and c>=thn)
        if p=='NE': ok&=F.run('NE (-s1<=sigma<0, rho<=he)',lambda v,y:F.boxNE(v,y),0.,S1,0.,1.,8,4)
        if p=='NI':
            def sk(a,b,c,x):   # inside the near region: vs<=s0 and rho=he+(1-he)z >= r0
                if b>S0: return False
                he=q.eta+arb(b)/d; he0=q.eta+arb(a)/d; return bool(he0+(1-he0)*arb(c)>=F.r0)
            ok&=F.run('NI (-s1<=sigma<0, rho>=he)',lambda v,z:F.boxNI(v,z),0.,S1,0.,1.,16,8,skip=sk)
        if p=='PL': ok&=F.run('PL (-delta<=sigma<=-s1, unweighted)',lambda v,z:F.boxNI(v,z,plain=True),S1,dl,0.,1.,16,8)
        if p=='NP':
            ok&=F.run('NP+ (near region, 0<=sigma<=s0)',lambda s,r:F.boxP(s,r.min(arb(1)),near=True),0.,S0+2*t,r1,1.,2,2)
            ok&=F.run('NP- (near region, -s0<=sigma<=0)',lambda v,r:F.boxNI(v,r.min(arb(1)),near=True),0.,S0+2*t,r1,1.,2,2)
    print('d=%d far region: %s'%(d,'VERIFIED' if ok else 'FAILED'),flush=True); return ok
if __name__=="__main__":
    for d in map(int,sys.argv[1].split(',')): main(d,*(sys.argv[2:]))
