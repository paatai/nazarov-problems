# Curated by Paata Ivanisvili
# Lemma 3.3 (and Lemma 3.1(d),(e), Lemma 3.5) with EXACT exterior conformal maps (no boundary elements), for rho down to 1e-10.
# square: f'=(1+w^-4)^(1/2); equilateral triangle: f'=(1-w^-3)^(2/3); bent segment with angle beta: f(w)=(w-1)^(1+s)(w+1)^(1-s)/w, s=1-beta/pi.
# g(f(w))=log|w|; harmonic measure at f(w): Poisson kernel on |zeta|=1. By Lemma 3.2 the potentials of the harmonic measures at x on Gamma are log|x-q|-g(q).
from mpmath import mp,mpf,mpc,log,fabs,expj,pi,quad,sqrt,cos,exp,findroot,conj
import sys
mp.dps=40
class Dom:
    def __init__(s,name,beta=None):
        s.name=name
        if name=='square': s.wv=expj(pi/4)*0+expj(-3*pi/4); s.p=mpf(3)/2; s.beta=pi/2; s.n=4
        elif name=='triangle': s.wv=expj(-2*pi/3)*1; s.p=mpf(5)/3; s.beta=pi/3; s.n=3
        else: s.wv=mpc(1); s.beta=beta; s.p=2-beta/pi
        s.C=1; s.C=1/s.scale()
    def fp(s,w): # derivative divided by (w/wv-1)^(p-1), analytic and nonzero near wv
        if s.name=='square': # 1+w^-4 = (w^4+1)/w^4, zero at wv
            z=w/s.wv; return ((z**3+z**2+z+1)/z**4)**(mpf(1)/2)
        z=w/s.wv; return ((z*z+z+1)/z**3)**(mpf(2)/3)
    def d(s,w): # f(w)-v up to the constant C (rotation is fixed in frame())
        if s.name=='bent':
            S=1-s.beta/pi; return s.C*exp((1+S)*log(w-1)+(1-S)*log(w+1))/w
        u=w/s.wv-1; g=lambda t: s.fp(s.wv*(1+u*t**2))*2*t*(t**2)**(s.p-1)
        return s.C*s.wv*exp(s.p*log(u))*quad(g,[0,mpf(1)/2,1])
    def scale(s):
        if s.name=='bent':
            a=mp.acos(-(1-s.beta/pi)); return fabs(s.d(expj(a)*(1+mpf(10)**-35)))
        # side length = integral of |f'| along the unit circle between two neighbouring prevertices (a chord would cross a branch cut of the root)
        al=s.p-1; L=quad(lambda t:(2*mp.sin(s.n*t/2))**al,[0,pi/s.n,2*pi/s.n]); return L
    def side(s,x): # unit direction of the side along increasing argument of w/wv
        eps=mpf(10)**-12; z=s.d(s.wv*expj(eps)*(1+mpf(10)**-39)); return z/fabs(z)
    def inv(s,q,g0): # Newton in the variable u=(w/wv-1)
        F=lambda w: s.d(w)-q
        w=g0
        for it in range(80):
            h=(w-s.wv)*mpf(10)**-15; D=(s.d(w+h)-s.d(w-h))/(2*h); st=F(w)/D
            k=mpf(1)
            while fabs(w-k*st)<=1 or fabs(k*st)>fabs(w-s.wv)/2: k/=2
            w=w-k*st
            if fabs(k*st)<fabs(w-s.wv)*mpf(10)**-28: break
        assert fabs(F(w))<fabs(q)*mpf(10)**-20,(q,F(w))
        return w
def frame(D):
    e2=D.side(0); # direction of the side at v with increasing argument
    e1=e2*expj(D.beta) if fabs(D.d(D.wv*expj(-mpf(10)**-12)*(1+mpf(10)**-39))/fabs(D.d(D.wv*expj(-mpf(10)**-12)*(1+mpf(10)**-39)))-e2*expj(D.beta))<mpf('1e-6') else e2*expj(-D.beta)
    ev=(e1+e2)/fabs(e1+e2); nu=(-1j*e2 if mp.re((-1j*e2)*conj(ev))<0 else 1j*e2); return e1,e2,ev,nu
def guess(D,q,ev):
    # local model: f-v ~ K (w/wv-1)^p, the direction -ev corresponds to real u>0
    eps=mpf(10)**-9; K=D.d(D.wv*(1+eps))/eps**D.p; r=q/K; a=mp.arg(r); return D.wv*(1+exp((log(fabs(r))+1j*a)/D.p))
def gamma_pts(D,e1,e2,extra):
    # points x of Gamma relative to v
    L=mpf(1); ts=[mpf(10)**(-mpf(k)/6) for k in range(0,84)]+extra
    P=[(e2*t) for t in ts if 0<t<=L]+[(e1*t) for t in ts if 0<t<=L]
    if D.name=='square': P+= [e2+e1*(mpf(k)/40) for k in range(41)]+[e1+e2*(mpf(k)/40) for k in range(41)]
    if D.name=='triangle': P+=[e1+(e2-e1)*(mpf(k)/40) for k in range(41)]
    return P
def poisson_ratio_min(wa,wb):
    # min over |z|=1 of density(omega at wa)/density(omega at wb)
    A=(fabs(wa)**2-1)/(fabs(wb)**2-1); best=None
    th0=mp.arg(wa); d=fabs(wa/fabs(wa)-wb/fabs(wb))+fabs(wa)-1+fabs(wb)-1
    ths=[th0+pi*mpf(k)/200 for k in range(-200,201)]+[mp.arg(wb)+sg*d*mpf(2)**k for sg in(-1,1) for k in range(-12,13)]+[th0+sg*d*mpf(2)**k for sg in(-1,1) for k in range(-12,13)]+[mp.arg(wb)]
    return min(A*(fabs(expj(t)-wb)/fabs(expj(t)-wa))**2 for t in ths)
if __name__=='__main__':
    c0=mpf(1)/16
    for D in (Dom('square'),Dom('triangle'),Dom('bent',pi/3),Dom('bent',2*pi/3),Dom('bent',pi/18)):
        e1,e2,ev,nu=frame(D)
        # independent check of the map: capacity for side 1 (square Gamma(1/4)^2/(4 pi^(3/2)), triangle sqrt(3) Gamma(1/3)^3/(8 pi^2), bent segment: closed form at the tips), and the side lengths by a point near the next vertex
        S=1-D.beta/pi; ex={'square':mp.gamma(mpf(1)/4)**2/(4*pi**(mpf(3)/2)),'triangle':sqrt(3)*mp.gamma(mpf(1)/3)**3/(8*pi**2)}.get(D.name,1/((2*sqrt((1+S)/2))**(1+S)*(2*sqrt((1-S)/2))**(1-S)))
        assert fabs(D.C-ex)<mpf(10)**-15,(D.name,D.C,ex)
        if D.name!='bent':
            t=mpf(1)/4*2*pi/D.n; arc=D.C*quad(lambda q:(2*mp.sin(D.n*q/2))**(D.p-1),[0,t]); z=D.d(D.wv*expj(t)*(1+mpf(10)**-38)); assert fabs(z-arc*e2)<mpf(10)**-15,(z,arc*e2)
        print(D.name,'angle/pi',mp.nstr(D.beta/pi,4),' capacity (side 1, checked):',mp.nstr(D.C,10))
        rows=[]
        for k in range(1,11):
            rho=mpf(10)**-k; y=e2*rho; z0=-rho*ev; z1=z0/2
            w0=D.inv(z0,guess(D,z0,ev)); w1=D.inv(z1,guess(D,z1,ev)); g0=log(fabs(w0)); g1=log(fabs(w1))
            row=[]
            for j in (0,3,8):
                h=c0*rho*mpf(2)**-j; qp=y+h*nu; wp=D.inv(qp,guess(D,qp,ev)); gp=log(fabs(wp))
                row.append((h,qp,gp,min(poisson_ratio_min(wp,w0)*rho/h,gp/g0*rho/h)))
            rows.append((rho,y,z0,z1,g0,g1,row))
        c2=min(q[3] for r in rows for q in r[6])/4
        c2=min(c2,mpf('0.99')); out=[]
        for rho,y,z0,z1,g0,g1,row in rows:
            best=None;Bm=None
            for x in gamma_pts(D,e1,e2,[rho*(1+sg*mpf(2)**-j) for sg in(-1,1) for j in range(0,30)]+[rho*mpf(j)/10 for j in range(1,40)]):
                t=fabs(x-y)
                if t==0: continue
                B=(g0+log(fabs(x-z0)/fabs(x-z1)))*(rho+fabs(x))/rho; Bm=B if Bm is None else min(B,Bm)
                for h,qp,gp,_ in row:
                    # g(q-)>=0 is dropped, as in the paper; the exact potential is not larger
                    lhs=(log(fabs(x-qp))+log(fabs(x-(2*y-qp))))/2-gp/2-c2*h/rho*(log(fabs(x-z0))-g0-log(fabs(x-z1))+g1)
                    gain=(log(t)+log(1+h*h/(t*t))/2-lhs)*(rho+t)/h; best=gain if best is None else min(best,gain)
            nogain=min(gp*rho/h/2 for h,qp,gp,_ in row)
            out.append((rho,best,Bm,nogain,min(q[3] for q in row)))
        print('  c2 =',mp.nstr(c2,5))
        for o in out: print('  rho %.0e  inf gain c1 = %s  inf B(rho+|x-v|)/rho = %s  without restart: g(q+)rho/(2h) = %s  inf (3.5) = %s'%(float(o[0]),*[mp.nstr(v,5) for v in o[1:]]),flush=True)
