# Curated by Paata Ivanisvili
# sanity check of the corrugation lemma, n = 3, with high precision arithmetic (not part of the proof)
import random
from mpmath import mp, mpf, sqrt, floor, exp, matrix
mp.dps=220
random.seed(5)
# bump theta(u)=c(1-u^2)^4 on (-1,1), integral 1 ; its two primitives are polynomials
c=mpf(315)/256
def th(u): return c*(1-u*u)**4 if abs(u)<1 else mpf(0)
def T1(u):
    if u<=-1: return mpf(0)
    if u>=1: return mpf(1)
    return mpf(1)/2+c*(u-4*u**3/3+6*u**5/5-4*u**7/7+u**9/9)
def g12(t,sig):
    # g'' = 1 - sum th((t-k)/sig)/sig ; g' with mean zero
    k=floor(t+mpf(1)/2); r=t-k   # r in [-1/2,1/2)
    g2=1-th(r/sig)/sig
    g1=r+mpf(1)/2-T1(r/sig)      # odd, mean zero
    return g1,g2
def step(u):
    # C^4 step 0 -> 1 on [0,1] with first two derivatives
    if u<=0: return mpf(0),mpf(0),mpf(0)
    if u>=1: return mpf(1),mpf(0),mpf(0)
    # normalized integral of (u(1-u))^4 : 630
    f=630*(u**5/5-4*u**6/6+6*u**7/7-4*u**8/8+u**9/9)
    return f,630*(u*(1-u))**4,630*4*(u*(1-u))**3*(1-2*u)
def cut(x,sig):
    # 1D cut-off: 1 for |x|<=(1-sig)/2, 0 for |x|>=(1-sig/2)/2
    d=((1-sig/2)/2-abs(x))/(sig/4); f,f1,f2=step(d); s=-1 if x>0 else 1
    return f,f1*s/(sig/4),f2/(sig/4)**2
def run(s,N):
    sig=s**mpf('0.1'); w=s**mpf('0.75'); amp=s**mpf('1.75'); worst=None
    for it in range(N):
        # random old Hessian: |H|<=s, H11+H33=s^1.5
        a=[mpf(random.uniform(-1,1))*s/3 for _ in range(4)]
        H=matrix(3,3); H[0,0]=a[0]; H[2,2]=s**mpf('1.5')-a[0]; H[1,1]=-s/3*abs(mpf(random.uniform(0,1)))
        H[0,1]=H[1,0]=a[1]; H[0,2]=H[2,0]=a[2]; H[1,2]=H[2,1]=a[3]
        x=[mpf(random.uniform(-.5,.5)) for _ in range(3)]
        mode=it%4
        if mode==1: x[0]=(1-sig*mpf(random.uniform(.5,1)))/2
        if mode==2: x[2]=(1-sig*mpf(random.uniform(.5,1)))/2
        k=floor(x[1]/w)
        if mode!=3: x[1]=(k+sig*mpf(random.uniform(-1,1)))*w   # near a ridge
        g1,g2=g12(x[1]/w,sig)
        # g itself is only needed up to |g|<=1: take the worst sign
        gg=mpf(random.choice([-1,1]))
        cs=[cut(t,sig) for t in x]
        chi=cs[0][0]*cs[1][0]*cs[2][0]
        d=[cs[0][1]*cs[1][0]*cs[2][0],cs[0][0]*cs[1][1]*cs[2][0],cs[0][0]*cs[1][0]*cs[2][1]]
        D=matrix(3,3)
        for i in range(3):
            for j in range(3):
                p=mpf(1)
                for l in range(3):
                    o=(l==i)+(l==j); p*=cs[l][o]
                D[i,j]=p
        P=amp*gg; P1=s*g1; P2=s**mpf('0.25')*g2
        G=[1+sum(H[0,j]*x[j] for j in range(3))+P*d[0], sum(H[1,j]*x[j] for j in range(3))+P*d[1]+chi*P1, sum(H[2,j]*x[j] for j in range(3))+P*d[2]]
        M=H+P*D
        for i in range(3):
            M[i,1]+=d[i]*P1; M[1,i]+=d[i]*P1
        M[1,1]+=chi*P2
        n=sqrt(sum(t*t for t in G)); nu=matrix([t/n for t in G])
        # basis of nu^perp
        e=matrix([0,0,1]); b=(e.T*nu)[0]; v=e-b*nu; v/=sqrt((v.T*v)[0])
        J=(nu.T*M*nu)[0]+(v.T*M*v)[0]
        q=J/s**mpf('1.5')
        if worst is None or q<worst[0]: worst=(q,mode,[float(t) for t in x])
    return worst
for e in (20,40,60,100):
    s=mpf(10)**(-e); r=run(s,1200); print('s=1e-%d'%e, 'min J/s^1.5 =', mp.nstr(r[0],8), 'mode',r[1], flush=True)
