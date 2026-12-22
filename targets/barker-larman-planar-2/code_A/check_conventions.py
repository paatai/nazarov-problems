# Curated by Paata Ivanisvili
# High-precision test of the conventions: (2.3), (2.7), (3.1), (3.6), (3.8), Lemma 10(a), (9.3)-(9.4), directly with F_f.
from mpmath import mp, mpf, tan, sin, atan, pi, exp, asinh, log, taylor
mp.dps=50; delta=mpf('0.2'); kap=2*asinh(delta); lam=exp(-kap); N=30
g=lambda S:2*atan(S)-pi/2
def K(t,s): return tan(t/2+pi/4)-1 if s>0 else 1-tan(-t/2+pi/4)
def ki(q,s): return g(1+q) if s>0 else -g(1-q)
phi0=lambda y:delta**2*sin(4*y); f0=lambda u:-delta**2*sin(4*u)
F=lambda u,S:(u-g(S+f0(u)),S+f0(u))
def FF(y,q,s): q1=q+phi0(y); return y+ki(q1,s),q1
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(N+1)]
def comp(c,a):
    r=[mpf(0)]*(N+1)
    for ck in reversed(c): r=mul(r,a); r[0]+=ck
    return r
TK={s:taylor(lambda t:K(t,s),0,N) for s in(1,-1)}; Tp=taylor(phi0,0,N)
def series(s):
    c=[mpf(0)]*(N+1); c[1]=mpf(1)
    for k in range(2,N+1):
        A=[c[i]*(lam**(2*i)-lam**i) for i in range(N+1)]; B=[c[i]*(lam**i-1) for i in range(N+1)]; L=[c[i]*lam**i for i in range(N+1)]
        c[k]-=(comp(TK[s],A)[k]-comp(TK[s],B)[k]-comp(Tp,L)[k])/((1-lam**(k-1))*(1-lam**(k+1)))
    return c
C={s:series(s) for s in(1,-1)}
def cal(z,s):
    r=mpf(0)
    for ck in reversed(C[s]): r=r*z+ck
    return r
def inv(y,s):
    z=y
    for _ in range(80):
        d=(cal(z*(1+mpf(10)**-20),s)-cal(z,s))/(z*mpf(10)**-20); dz=(cal(z,s)-y)/d; z-=dz
        if abs(dz)<mpf(10)**-46: break
    return z
m=lambda y,s:cal(lam*inv(y,s),s); mi=lambda y,s:cal(inv(y,s)/lam,s); w0=lambda y,s:K(y-mi(y,s),s)
y=mpf('0.013'); e=lambda *a:mp.nstr(max(abs(t) for t in a),3)
print('(3.1) second coefficient c_s:',[e(C[s][2]-s*(1-lam)*(1+lam)/(2*(1+lam+lam**2))) for s in(1,-1)])
print('(3.6) w0_-(y)+w0_+(-y):',e(w0(y,-1)+w0(-y,1)))
for s in(1,-1):
    a,b=FF(y,w0(y,s),s); print('type s arrives, s=%2d: image on the curve %s, first coordinate m(y) %s'%(s,e(b-w0(a,s)),e(a-m(y,s))))
    a,b=FF(y,-w0(y,-s)-phi0(y),s); print('(2.7) type -s leaves: image on the curve %s, first coordinate moves by m_{-s}^{-1}: %s'%(e(b+w0(a,-s)+phi0(a)),e(a-mi(y,-s))))
    v=y; q=K(m(v,s)-v,s); a,b=FF(pi/2-v,q,s); v1=pi/2-a; print('Lemma 10(a): leaving curve of (pi/2,0): %s, v moves by m_s^{-1}: %s, (9.3): %s'%(e(b-K(m(v1,s)-v1,s)),e(v1-mi(v,s)),e(q-w0(v,s)-phi0(v))))
# the two smooth curves through P=(0,1) in the original coordinates (u,S)
Ws=lambda u:1+w0(-u,1); Wu=lambda u:1+w0(u,1)+phi0(u)
for u in(y,-y):
    a,b=F(u,Ws(u)); c,d=F(u,Wu(u)); print('u=%s: stable curve %s |u\'|/|u|=%s ; unstable curve %s |u\'|/|u|=%s'%(mp.nstr(u,3),e(b-Ws(a)),mp.nstr(a/u,5),e(d-Wu(c)),mp.nstr(c/u,5)))
print('lambda=%s'%mp.nstr(lam,5))
# (9.4): U near 0 is 1-w0_-(u), L near pi/2 is 1+w0_+(pi/2-u); both must be the stable curve
print('U(0+)=stable curve: %s ; L(pi/2-)=stable curve: %s'%(e(1-w0(y,-1)-Ws(y)),e(1+w0(y,1)-Ws(-y))))
print('U(pi/2-)=unstable curve: %s ; L(0+)=unstable curve: %s'%(e(1-w0(y,-1)-phi0(y)-Wu(-y)),e(1+w0(y,1)+phi0(y)-Wu(y))))
zt=mpf('1e-6'); th=lambda z:-log(inv(cal(z,1),-1)/z)/kap; print('(3.8) a_1/((1-lam) zeta) at 1e-6: %s, 2c_+/kappa: %s'%(mp.nstr((th(lam*zt)-th(zt))/((1-lam)*zt),8),mp.nstr(2*C[1][2]/kap,8)))
