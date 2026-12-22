# Independent checks for the audit of paper/bellman-equation-viscosity (auditor 1)
import numpy as np, sympy as sp, math, itertools
rng=np.random.default_rng(1)
out=[]
def rep(name,ok,extra=''):
    print(('OK   ' if ok else 'FAIL ')+name,extra)

# --- Theorem 2(a): b_eps
x1,x2,eps=sp.symbols('x1 x2 epsilon',positive=True)
r=sp.sqrt(eps**2-x2+x1**2); b=(1-r)/(1-eps)*sp.exp(x1+r-eps)
H=sp.hessian(b,(x1,x2)); w=x1+r; c=sp.exp(-eps)/(1-eps)
a1,a2=sp.symbols('a1 a2',real=True)
q=(sp.Matrix([[a1,a2]])*H*sp.Matrix([a1,a2]))[0]
t=-(c*sp.exp(w)/r)*(w*a1-a2/2)**2
f=sp.lambdify((x1,x2,eps,a1,a2),q-t,'mpmath'); g=sp.lambdify((x1,x2,eps,a1,a2),q,'mpmath')
m=0
for _ in range(200):
    e=rng.uniform(.3,.99); X=rng.uniform(-2,2); Y=X*X+rng.uniform(.01,.99)*e*e
    A,B=rng.normal(size=2); m=max(m,abs(f(X,Y,e,A,B))/(1+abs(g(X,Y,e,A,B))))
rep('Hessian (4.1) of b_eps',m<1e-9,m)
a=.9800/math.sqrt(2)+0.0
for k in range(5):
    a=0.6935
    S=np.array([k*a,(k*a)**2]);P=lambda k:np.array([(k+1)*a,((k+1)*a)**2+2*a*a])
    assert np.allclose(P(k),(S+P(k+1))/2)
rep('chain P_k in 4.1',True)
rep('sqrt2 log2<1 and 9/4 log2^2>1',math.sqrt(2)*math.log(2)<1 and 9/4*math.log(2)**2>1,(math.sqrt(2)*math.log(2),9/4*math.log(2)**2))

# --- Theorem 2(b): comb, exact check on a grid with all grid chords
def inD(p):
    x,y=p; ax=abs(x)
    return (2<=ax<=3 and 0<=y<=1) or (ax<=.5 and 0<=y<1) or (ax<=3 and 1<=y<=2)
def V(p):
    x,y=p; ax=abs(x)
    if ax<=.5 and 0<=y<1: return -4-y*y-(1-y)**2*ax/(1-ax)
    return -max(4,x*x)-y*y
def gg(p):
    x,y=p; ax=abs(x)
    return -(x*x+y*y) if (2<=ax<=3 and 0<=y<=1) else -20
N=12
pts=[(i/N,j/N) for i in range(-3*N,3*N+1) for j in range(0,2*N+1) if inD((i/N,j/N))]
S=set((round(p[0]*N),round(p[1]*N)) for p in pts)
worst=1e9;cnt=0
for (i,j) in S:
    if abs(i)>N//2 or j>=N: continue
    for (k,l) in S:
        ii,jj=2*i-k,2*j-l
        if (ii,jj) in S:
            cnt+=1
            d=V((i/N,j/N))-.5*(V((k/N,l/N))+V((ii/N,jj/N)))
            worst=min(worst,d)
rep('(4.2) grid chords from Q',worst>-1e-12,(cnt,worst))
rep('V>=g on grid',all(V(p)>=gg(p)-1e-12 for p in pts))
# random continuous chords
worst=1e9;cnt=0
while cnt<200000:
    x=np.array([rng.uniform(-.5,.5),rng.uniform(0,1)])
    if rng.random()<.5: y=np.array([rng.choice([-1,1])*rng.uniform(2,3),rng.uniform(0,1)])
    else: y=np.array([rng.uniform(-3,3),rng.uniform(1,2)])
    z=2*x-y
    if inD(z): 
        cnt+=1; worst=min(worst,V(x)-.5*(V(y)+V(z)))
rep('(4.2) random chords',worst>-1e-12,worst)

# value iteration for B on the comb grid: B<=bound, equality at x1=0
idx={p:n for n,p in enumerate(S)}; L=list(S)
G=np.array([gg((i/N,j/N)) for (i,j) in L]); B=G.copy()
pairs=[]
for n,(i,j) in enumerate(L):
    for (k,l) in L:
        if (k,l)>(i,j):
            q_=(2*i-k,2*j-l)
            if q_ in idx: pairs.append((n,idx[(k,l)],idx[q_]))
pairs=np.array(pairs)
for it in range(60):
    val=.5*(B[pairs[:,1]]+B[pairs[:,2]]); B2=B.copy(); np.maximum.at(B2,pairs[:,0],val)
    if np.max(B2-B)<1e-13: break
    B=B2
bad=max(B[n]-(-4-(j/N)**2-(1-j/N)**2*abs(i/N)) for n,(i,j) in enumerate(L) if abs(i)<=N//2 and j<N)
eq=max(abs(B[n]-(-4-(j/N)**2)) for n,(i,j) in enumerate(L) if i==0 and j<N)
rep('comb: grid Bellman function below (1.9), equality on axis',bad<1e-12 and eq<1e-12,(bad,eq,'max B',B.max(),'min B',B.min()))

# --- Theorem 3(a)
u,v=sp.symbols('u v',positive=True)
W=16*sp.sqrt(u*v)-4*u*v; HW=sp.hessian(W,(u,v)); mm=sp.sqrt(u*v)
lhs=(sp.Matrix([[a1*u,a2*v]])*HW*sp.Matrix([a1*u,a2*v]))[0]/2
rep('two-weight Hessian',sp.simplify(lhs-(-2*mm*(a1-a2)**2-4*mm**2*a1*a2))==0)
worst=1e9
for _ in range(200000):
    U,Vv=rng.uniform(0,3),rng.uniform(0,3)
    if U*Vv>1: continue
    A,Bb=rng.uniform(-U,U),rng.uniform(-Vv,Vv)
    if (U+A)*(Vv+Bb)>1 or (U-A)*(Vv-Bb)>1: continue
    Wf=lambda s,t:16*math.sqrt(max(s*t,0))-4*s*t
    worst=min(worst,Wf(U,Vv)-.5*(Wf(U+A,Vv+Bb)+Wf(U-A,Vv-Bb))-4*abs(A*Bb))
rep('two-weight discrete inequality',worst>-1e-12,worst)

# --- Theorem 3(c)
L2=math.log(2)
ok=all(2*2**t_-4**t_-(1-t_)*math.exp(t_)>0 for t_ in np.linspace(1e-3,1-1e-3,2000)); rep('(5.2)',ok)
from mpmath import mp,mpf,findroot,exp,log
mp.dps=30
def geta(cc): return findroot(lambda s:(1-s)*exp(s)-1/mpf(cc),(mpf('1e-6'),mpf(1)),solver='anderson')
for cc in [1.05,1.5,3,20]:
    aa=geta(cc); lam=1+mp.sqrt(1-1/mpf(cc)); lo,hi=log(2)/log(lam),1/aa
    p=(lo+hi)/2; cp=mpf(cc)
    for st in [mpf('1.2'),mpf('1.05'),mpf('1.01'),mpf('1.001')]:
        if p<1/geta(cc*st): cp=cc*st;break
    ap=geta(cp); Lam=exp(-p*ap)/(1-p*ap); K=(1-ap)**p/(1-p*ap)
    def sig(X): return findroot(lambda s:cp*(1+s)*exp(-s)-X,(-ap,mpf(0)-mpf('1e-12')),solver='anderson')
    def Vf(x,y): s=sig(x*exp(-y)); return Lam*(1+p*s)*exp(p*(y-s))
    mx=0;okb=True
    for _ in range(10):
        y=mpf(rng.uniform(-1,1)); qv=1+mpf(rng.uniform(.05,.95))*(cc-1); x=qv*exp(y)
        val=Vf(x,y); okb&=(x**p<=val*(1+mpf(10)**-15)) and (val<=K*x**p)
        h=mpf(10)**-8
        H11=(Vf(x+h,y)-2*val+Vf(x-h,y))/h**2;H22=(Vf(x,y+h)-2*val+Vf(x,y-h))/h**2
        H12=(Vf(x+h,y+h)-Vf(x+h,y-h)-Vf(x-h,y+h)+Vf(x-h,y-h))/(4*h*h)
        s=sig(x*exp(-y)); rho=y-s; C0=Lam*p**2*(p-1)*exp(p*rho)/s; e=exp(-rho)/cp
        mx=max(mx,abs(H11-C0*e*e)/abs(C0*e*e),abs(H22-C0)/abs(C0),abs(H12+C0*e)/abs(C0*e))
    rep('inverse Hoelder c=%g: 1<%.4f<%.4f, bounds, Hessian (5.5)'%(cc,lo,hi),okb and 1<lo<hi and mx<1e-5,mp.nstr(mx,3))
# --- Theorem 2(d) expansion
x,ta=sp.symbols('x tau',real=True); Phi=lambda z: sp.sqrt(sp.pi/2)*sp.erfc(z/sp.sqrt(2))
ser=sp.series((Phi((x+ta)/sp.sqrt(1-ta**2))+Phi((x-ta)/sp.sqrt(1-ta**2)))/2,ta,0,6).removeO()
co=sp.simplify(sp.powsimp(sp.simplify(ser.coeff(ta,4))*sp.exp(x**2/2),force=True)); rep('Theorem 2(d) coefficient tau^4 = -(x^3-3x)/12',sp.simplify(co+(x**3-3*x)/12)==0 and sp.simplify(ser.coeff(ta,2))==0,co)
# coefficients n!c_n
L=sp.log(2); s=lambda n:(2**n-2)*L**n
rep('sigma_2<1,sigma_3<2,sigma_4>3',float(s(2))<1 and float(s(3))<2 and float(s(4))>3,(float(s(2)),float(s(3)),float(s(4)),float((2*L)**4*(2*L-1))))
# chord example in 1.6
rep('chord (1,v)->(2,v/2),(0,3v/2): max uv=9v/8',abs(max((1+t_)*(1-t_/2) for t_ in np.linspace(-1,1,200001))-9/8)<1e-9)
