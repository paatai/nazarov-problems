# Audit 2 of version 3: independent numerical checks of Section 9 (evidence only).
#  1. Lemma 9.1(b) exactly (sympy); Lemma 9.1(a) on random segments.
#  2. The continuous density f = (1-2w)chi_w(lambda)beta of Lemma 9.2 for the ACTUAL Knothe map with N = 10^6:
#     int_0^t f(segment) <= delta t for all tested segments, although the mass of f is larger than delta (the gain is visible).
#  3. The potential of Section 9.4 (own implementation): for x = (1-vs) S(y0) the point y0 maximizes <x,y> - (1-vs)Phi(y) (disc and square).
import numpy as np, sympy as sp
rng=np.random.default_rng(11)

# ---- 1
th,l=sp.symbols('theta lambda',positive=True)
R=sp.Rational
Vp=-R(1,2); a1=th-R(1,4); a2=R(3,4)-th; V_=R(5,4)-th/2
I=0
for a,lo,hi in ((a1,R(1,4),R(1,2)),(a2,R(1,2),R(3,4))):
    I+=sp.integrate(sp.integrate(a*(2*l-1)*(V_+(1-l)*Vp),(l,0,1)),(th,lo,hi))
print('integral of g over a period:',I,'; times 1/9:',I/9,'= 4c with c =',I/36)

def V(X):
    r=(X+.25)%1.0
    return np.where(r<.5,.875+r/2,1.375-r/2)
def IV(X):                                   # int_0^X (1-V)
    r=(X+.25)%1.0-.25
    return np.where(r<.25,-r*r/4,(r-.5)**2/4-1/32)
def amp(X): return np.maximum(.25-np.abs(X%1.0-.5),0)
def lam(xi,z):                               # solves (1-l)V(xi-l)=z, for 0<=z<=V(xi); piecewise quadratic, by safeguarded Newton
    lo=np.zeros_like(xi); hi=np.ones_like(xi); m=np.clip(1-z/V(xi),0,1)
    for _ in range(60):
        F=(1-m)*V(xi-m)-z; lo=np.where(F>0,m,lo); hi=np.where(F>0,hi,m)
        r=(xi-m+.25)%1.0; dV=np.where(r<.5,.5,-.5); new=m+F/(V(xi-m)+(1-m)*dV)
        m=np.where((new>lo)&(new<hi),new,(lo+hi)/2)
    return m
def run(delta,n=1200,nt=12000,N=None,om=None):
    # returns the maximum of ( int_0^t density - delta t )/t over the tested segments; density = beta (N None) or f
    vt=min(delta,1-delta); worst=-9
    t=(np.arange(nt)+.5)/nt; T=(np.arange(nt)+1.)/nt
    sig=np.concatenate([np.zeros(n//4),10.0**rng.uniform(-7,0.3,n-n//4)]); X=rng.random(n)
    for s,x in zip(sig,X):
        z0=float(V(x))+s
        if N is None: x1=x+1; z1=z0-float(V(x))
        else:
            eta=1/N; x1=x+1+eta/(1-eta)*float(IV(x)); z1=(z0-float(V(x)))/(1-eta*float(V(x)))
        xi=x+t*(x1-x); z=z0+t*(z1-z0); H=z<V(xi)
        d=np.zeros(nt)
        if H.any():
            L=lam(xi[H],z[H]); b=delta+vt/9*amp(xi[H]-L)*(2*L-1)
            if om is not None: b=b*(1-2*om)*np.clip(L/om-1,0,1)
            d[H]=b
        I=np.cumsum(d)/nt; k=T>=.002
        worst=max(worst,((I-delta*T)[k]/T[k]).max())
    return worst
for de in (.1,.5,.9): print('Lemma 9.1(a), delta=%.1f: max of (integral - delta t)/t = %.2e  (claimed <= 0)'%(de,run(de)))
def massf(delta,om,m=1500):
    vt=min(delta,1-delta); g,wg=np.polynomial.legendre.leggauss(8)
    def quad(f,a,b,k): 
        e=np.linspace(a,b,k+1); c=(e[1:]+e[:-1])/2; h=(e[1:]-e[:-1])/2
        return sum(w*(h*f(c+h*x)).sum() for x,w in zip(g,wg))
    # integral over theta of a(theta)-weights: int V=1, int V'=0, int a V = 1/16, int a V' = -1/32
    ch=lambda L:np.clip(L/om-1,0,1)
    A0=quad(ch,om,2*om,4)+(1-2*om)                                   # int chi
    A1=quad(lambda L:ch(L)*(2*L-1),om,2*om,4)+quad(lambda L:2*L-1,2*om,1,4)
    A2=quad(lambda L:ch(L)*(2*L-1)*(1-L),om,2*om,4)+quad(lambda L:(2*L-1)*(1-L),2*om,1,4)
    return (1-2*om)*(delta*A0+vt/9*(A1/16-A2/32))
for de in (.1,.5,.9):
    om=2e-5
    print('f with omega=%.0e, actual Knothe map with N=10^6, delta=%.1f: max of (integral - delta t)/t = %.2e ; mass of f minus delta = %+.2e (2c*theta = %.2e)'%(om,de,run(de,n=800,N=10**6,om=om),massf(de,om)-de,min(de,1-de)/3456))

# ---- 3
def potential(N,P):
    eta=1/N; w=eta**3; s=1/(1+eta); b=2*(1+eta)*w/(3*eta); ell=1/(2*P)
    def L(u):
        u=np.abs(u); return np.where(u<=b,1.0,np.where(u<=2*b,1+eta*(u-b)/b,1+eta*V((u-2*b)/w)))
    e=[b,2*b]; k=0
    while 2*b+w*(.25+k/2)<1: e.append(2*b+w*(.25+k/2)); k+=1
    e=np.array(e); node=np.concatenate([[0],e,[1.0]]); Ln=L(node); sl=np.diff(Ln)/np.diff(node)
    G=max(np.abs(sl/np.minimum(Ln[1:],Ln[:-1])**2)); J=G*ell**2
    q0=np.concatenate([[0],np.cumsum(s*np.diff(node)*(Ln[1:]+Ln[:-1])/2)])          # int s L
    Q1=q0[:-1]+J*np.arange(len(node)-1)                                              # Q'(node_i +)
    dx=np.diff(node); Qn=np.concatenate([[0],np.cumsum(Q1*dx+s*(Ln[:-1]*dx**2/2+sl*dx**3/6))])
    def parts(y1):
        v=np.abs(y1); i=np.clip(np.searchsorted(node,v,side='right')-1,0,len(dx)-1); d=v-node[i]
        return v,i,d,Ln[i]+sl[i]*d,sl[i]
    def Phi(y):
        v,i,d,l,a=parts(y[:,0]); q=Qn[i]+Q1[i]*d+s*(Ln[i]*d**2/2+a*d**3/6)
        m=(2*np.floor(y[:,1]/(2*ell))+1)*ell
        return q+y[:,1]**2/2-.5*(1-1/l)*(y[:,1]-m)**2
    def S(y):
        v,i,d,l,a=parts(y[:,0]); m=(2*np.floor(y[:,1]/(2*ell))+1)*ell
        return np.c_[np.sign(y[:,0])*(Q1[i]+s*(Ln[i]*d+a*d**2/2)-a/(2*l**2)*(y[:,1]-m)**2),m+(y[:,1]-m)/l]
    return Phi,S,(eta,w,s,b,ell)
for N,P in ((8,400000),):
    Phi,S,(eta,w,s,b,ell)=potential(N,P); vs=eta**2/8
    for body in ('disc','square'):
        ok=-1e9; outside=-9
        for _ in range(400):
            y0=rng.uniform(-1,1,(1,2))
            if body=='disc':
                if rng.random()<.4: a=rng.uniform(0,2*np.pi); y0=np.array([[np.cos(a),np.sin(a)]])*(1-10.0**rng.uniform(-9,-1))
                if np.hypot(*y0[0])>1: continue
            x=(1-vs)*S(y0)
            outside=max(outside,(np.hypot(*x[0]) if body=='disc' else np.abs(x).max())/(1-vs))
            r=np.array([w/3,ell/3,ell*3,w*3,.05,2.])
            y=np.concatenate([y0+k*rng.uniform(-1,1,(400,2)) for k in r])
            y=y[(np.hypot(*y.T)<1) if body=='disc' else (np.abs(y).max(1)<1)]
            val=(y-y0)@x[0]-(1-vs)*(Phi(y)-Phi(y0))
            ok=max(ok,(val/np.maximum(((y-y0)**2).sum(1),1e-300)).max())
        print('N=%d, %s: max over y of [<x,y>-Phi(y)]-[<x,y0>-Phi(y0)] divided by |y-y0|^2 = %.3f (claimed < 0); gauge of S in K = %.6f (claimed <= 1)'%(N,body,ok,outside))
