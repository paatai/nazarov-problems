# Curated by Paata Ivanisvili
# m=8: quotient -l_8(N)/(P_K-A_K)(q) for families of slices R*L (R distributed with weights w_p = int R^p) ; floating point
import numpy as np, sympy as sp, math
tau,z,et=sp.symbols('tau z eta'); R=sp.Rational
psi=[None,
 z**11*(-tau*(386*et+421*tau))+z**10*(-198*et**2*tau*(44*et+57*tau)/5)+z**9*(-1056*et**4*tau*(2*et+3*tau)),
 z**11*(9*tau*(34*et-35*tau)/2)+z**10*(33*tau*(1892*et**3+1995*et**2*tau+1280*et*tau**2+364*tau**3)/5)+z**9*(176*et**2*tau*(86*et**3+105*et**2*tau+80*et*tau**2+28*tau**3)),
 z**11*(105*tau*(50*et+13*tau)/8)+z**10*(33*tau*(1204*et**3+1407*et**2*tau+1024*et*tau**2+392*tau**3)/4)+z**9*(-44*tau*(33390*et**5+48405*et**4*tau+38240*et**3*tau**2+17640*et**2*tau**3+4704*et*tau**4+560*tau**5)/3),
 z**11*(35*tau*(358*et+167*tau)/16)+z**10*(-231*tau*(820*et**3+759*et**2*tau+256*et*tau**2-28*tau**3)/8)+z**9*(-154*tau*(34770*et**5+50115*et**4*tau+39440*et**3*tau**2+18060*et**2*tau**3+4704*et*tau**4+560*tau**5)/3)+z**8*(18480*tau*(4*et+tau)*(8*et**2+4*et*tau+tau**2)*(32*et**4+32*et**3*tau+24*et**2*tau**2+8*et*tau**3+tau**4))]
L=[0,R(1118104,2066715),-R(27952,229635),R(3008,229635),-R(128,229635)]; Lf=[float(x) for x in L]
terms=[None]+[[(m,float(co)) for m,co in sp.Poly(sp.expand(p),tau,z,et).terms()] for p in psi[1:]]
def phi(v): return (34171+16836*v**2-3558*v**4+1044*v**6-189*v**8)/528
def dphi(v): return (2*16836*v-4*3558*v**3+6*1044*v**5-8*189*v**7)/528
def arc(kind,rng):            # xi(eta) concave, |xi'|<=1/sqrt3, wall to wall; returns eta,xi,xi',weights
    s3=math.sqrt(3); lo,hi=-1.0,1.0*rng.uniform(1,1.99) if kind!='ball' else 1.0
    n=4000
    if kind=='ball': et_=np.linspace(-.5,.5,n+1); x=(et_[1:]+et_[:-1])/2; return x,np.sqrt(1-x*x),-x/np.sqrt(1-x*x),np.diff(et_)
    e0,e1=-1/s3,hi/s3        # walls: xi=sqrt3|eta| -> xi(e0)=1, xi(e1)=hi
    k=rng.integers(1,6); pts=[(e0,1.0),(e1,hi)]
    # concave: minimum of random lines with slopes in [-1/s3,1/s3] lying above both end points, touching
    sl=np.sort(rng.uniform(-1,1,k))/s3; lines=[(1/s3,1-e0/s3),(-1/s3,hi+e1/s3)]
    for a in sl: b=max(1-a*e0,hi-a*e1)+rng.exponential(.15)*rng.integers(0,2); lines.append((a,b))
    g=np.linspace(e0,e1,n+1); x=(g[1:]+g[:-1])/2; V=np.array([a*x+b for a,b in lines]); i=V.argmin(0); return x,V.min(0),np.array([lines[j][0] for j in i]),np.diff(g)
def quotient(arcs,weights):    # arcs: list of arcs; weights[i](p)= int R^p over the i-th family
    def mom(kz,ke,ex=0): return sum(w(2*kz+ke+1)*float(np.sum((x*x*0+(xi**2-3*x**2))**kz*x**ke*d)) for (x,xi,dx,d),w in zip(arcs,weights))
    cache={}
    def m(kz,ke):
        if (kz,ke) not in cache: cache[(kz,ke)]=mom(kz,ke)
        return cache[(kz,ke)]
    pol=[None]+[np.zeros(9) for _ in range(4)]
    for k in range(1,5):
        for (i,kz,ke),co in terms[k]: pol[k][i]+=co*m(kz,ke)
    P=[None]+[np.polynomial.Polynomial(p) for p in pol[1:]]; S=-pol[1][2]; t0=-(-pol[1][1])/(2*S); t1=P[2].deriv()(t0)/(2*S)
    val=Lf[1]*P[1](t0)+Lf[2]*P[2](t0)+Lf[3]*(P[3](t0)+S*t1**2)+Lf[4]*(P[4](t0)+P[3].deriv()(t0)*t1+.5*P[2].deriv(2)(t0)*t1**2)
    PA=0
    for (x,xi,dx,d),w in zip(arcs,weights):
        zz=xi**2-3*x**2; v=x/xi; ww=-dx; lamb=xi*dx+x; N=phi(ww)-phi(v)-dphi(v)*(ww-v); PA+=w(25)*.5*float(np.sum(xi**8*zz**8*N*d))
    return val/PA if PA>0 else 0.0,t0,t1
if __name__=='__main__':
    rng=np.random.default_rng(1); best={}
    for name,wf in (('F=0',lambda p:1.0),('cone, dim F -> inf',lambda p: math.gamma(p+1)/math.gamma(24.0)),('cone, dim F=1',lambda p:1/(p+1)),('cone, dim F=5',lambda p: math.gamma(p+1)/math.gamma(p+6))):
        rng=np.random.default_rng(1); b=0
        for _ in range(1500):
            A=arc('poly',rng); b=max(b,quotient([A],[wf])[0])
        best[name]=b; print('%-22s largest quotient over 1500 random arcs: %.4f'%(name,b))
    # non-convex families: one large slice, many small ones
    A=arc('poly',np.random.default_rng(5)); Bl=arc('ball',rng)
    for rho in (0.3,0.1,0.05,0.02):
        qs=[]
        for be in (0.02,0.05,0.1,0.2,0.4):
            W=be*rho**-23; qs.append(quotient([A,Bl],[lambda p:1.0,lambda p,W=W,rho=rho: W*rho**p])[0])
        print('two sizes, rho=%.2f: '%rho,' '.join('%.3g'%q for q in qs))
