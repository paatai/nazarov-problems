# Curated by Paata Ivanisvili
# Own test of Prop. 10.3 (disc V(r)) : (1) integrals I1, I3; (2) c(Q^-2) from the numerical slit map; (3) random univalent f with f(0)=oo.
import mpmath as mp, random, cmath, math
mp.mp.dps=25
def ends(r):
    K=mp.ellipk(r*r);E=mp.ellipe(r*r)
    return -1/(r*(1-r*r)), (3-4*E/K)/(r*(1-r*r))
for r in [mp.mpf('0.2'),mp.mpf('0.5'),mp.mpf('0.8')]:
    K=mp.ellipk(r*r);E=mp.ellipe(r*r)
    I1=mp.quad(lambda a:1/abs(1-r*mp.expj(a)),mp.linspace(0,2*mp.pi,9))
    I3=mp.quad(lambda a:1/abs(1-r*mp.expj(a))**3,mp.linspace(0,2*mp.pi,9))
    print('r=',r,'I1-4K=',mp.nstr(I1-4*K,3),' I3-formula=',mp.nstr(I3-4*(2*E-(1-r*r)*K)/(1-r*r)**2,3),' interval',[mp.nstr(x,8) for x in ends(r)])
# random compositions of Pick maps (slit maps of the disc into itself, fixing 0) followed by 1/z+e z, |e|=1
def pick(z,rho,a):
    # w/(1-w)^2 = rho*x/(1-x)^2, x = e^{ia} z ; returns w,w',w''
    e=cmath.exp(1j*a); x=e*z
    k=rho*x/(1-x)**2; k1=rho*(1+x)/(1-x)**3*e; k2=rho*(4+2*x)/(1-x)**4*e*e
    # solve k(1-w)^2=w -> k w^2-(2k+1)w+k=0, root in disc
    d=cmath.sqrt(4*k+1); w=(2*k+1-d)/(2*k)
    if abs(w)>1: w=(2*k+1+d)/(2*k)
    g1=(1+w)/(1-w)**3; g2=(4+2*w)/(1-w)**4
    w1=k1/g1; w2=(k2-g2*w1*w1)/g1
    return w/e,w1/e,w2/e
random.seed(3)
for r in [0.3,0.5,0.8]:
    lo,hi=[float(x) for x in ends(mp.mpf(r))]
    cen=(lo+hi)/2; rad=(hi-lo)/2
    worst=0;maxre=-1e9;minre=1e9;imax=0
    def run(params,th):
        z=complex(r);d1=1;d2=0
        for (rho,a) in params:
            w,w1,w2=pick(z,rho,a)
            d2=w2*d1*d1+w1*d2; d1=w1*d1; z=w
        e=cmath.exp(1j*th)
        F1=-1/z**2+e; F2=2/z**3
        return (F2*d1*d1+F1*d2)/(2*F1*d1)
    best=None
    for it in range(60000):
        n=random.randint(0,6)
        ps=[(random.random()**0.3,random.uniform(-math.pi,math.pi)) for _ in range(n)]
        th=random.uniform(-math.pi,math.pi)
        c=run(ps,th)
        q=abs(c-cen)/rad
        if q>worst: worst=q
        if c.real>maxre: maxre=c.real;best=(ps,th)
        minre=min(minre,c.real);imax=max(imax,abs(c.imag))
    # local improvement of the real part with many small Pick maps
    ps=[(0.97,random.uniform(-3,3)) for _ in range(30)];th=math.pi
    cur=run(ps,th).real
    step=0.8
    for it in range(30000):
        i=random.randrange(len(ps)+1)
        if it%6000==5999: step*=0.5
        if i==len(ps):
            t2=th+random.gauss(0,step); v=run(ps,t2).real
            if v>cur: th=t2;cur=v
        else:
            old=ps[i]; new=(min(0.9999,max(0.3,old[0]+random.gauss(0,0.1*step))),old[1]+random.gauss(0,step))
            ps[i]=new; c=run(ps,th); v=c.real
            if v>cur: cur=v; worst=max(worst,abs(c-cen)/rad)
            else: ps[i]=old
    print('r=%.1f interval [%.6f, %.6f]; random: max |c-centre|/radius = %.5f, max Re c = %.5f, min Re c = %.5f, max|Im c| = %.5f (radius %.5f); after ascent max Re c = %.6f'%(r,lo,hi,worst,maxre,minre,imax,rad,cur))
