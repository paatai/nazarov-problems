# Curated by Paata Ivanisvili
# test of the product: positivity, b, on a moderate example (scales not extreme)
import mpmath as mp
mp.mp.dps=700
def pair(z,h,r,sg):  # sg=+1: zero left of the interval, sg=-1: zero right
    return (z-h+2*sg*r)/(mp.sqrt(z-h-r)*mp.sqrt(z-h+r))
class Node:
    def __init__(s,xu,r,Lu,K): 
        s.xu=xu;s.r=mp.mpf(r);s.K=K;s.rho=2*mp.sqrt(Lu*s.r**3);s.d=K*s.rho;s.L=1/(4*K**3*s.rho);s.rhop=s.rho/K
        s.h=xu+s.r;s.x=s.h+s.d;s.w=s.x+s.d;s.e=s.r**3;s.q=mp.mpf('0.66')
    def P(s,z): return pair(z,s.h,s.rho,1)*pair(z,s.w,s.rhop,1)*pair(z,2*s.xu-s.h,s.rho,-1)*pair(z,2*s.xu-s.w,s.rhop,-1)
    def Q(s,z): return (z-s.x+s.e)*(z-s.x-s.q*s.e)/((z-s.x)*mp.sqrt(z-s.x-2*s.e-s.e/4)*mp.sqrt(z-s.x-2*s.e+s.e/4))
R=lambda z:(z+mp.mpf(3)/5)/(z*mp.sqrt(z+3)*mp.sqrt(z+1))
o=Node(mp.mpf(0),'1e-4',1,20); a=Node(o.x,o.e**2,o.L,20); b=Node(o.x,o.e**4,o.L,20); N=[o,a,b]
F=lambda z:R(z)*mp.fprod(n.P(z)*n.Q(z) for n in N)
# exact b by iteration
def bval(n):
    kids=[m for m in N if m.xu==n.x]
    f=lambda z:mp.log((z-n.x)*F(z)/mp.fprod(k.P(z) for k in kids))
    h=n.e*mp.mpf(10)**-15
    return (f(n.x+h+mp.mpc(0,h))-f(n.x-h-mp.mpc(0,h)))/(2*(h+mp.mpc(0,h)))
for it in range(6):
    for n in N:
        B=bval(n); cur=mp.re(B); n.q=1/(1/n.q+cur*n.e)
print('q',[mp.nstr(n.q,12) for n in N],'b*e',[mp.nstr(bval(n)*n.e,3) for n in N])
# xi at sample points
pts=[]
for n in N:
    for c,rr in ((n.h,n.rho),(n.w,n.rhop),(2*n.xu-n.h,n.rho),(2*n.xu-n.w,n.rhop),(n.x+2*n.e,n.e/4)):
        pts+=[c-rr*3,c-rr*mp.mpf('1.5'),c,c+rr*mp.mpf('1.5'),c+3*rr]
    pts+=[n.x-n.e/2,n.x+n.e/2,n.x-2*n.e,n.x+mp.mpf('0.8')*n.e]
bad=0
for x in pts:
    v=F(mp.mpc(x,mp.mpf(10)**-650)); xi=-mp.arg(v)/mp.pi
    if min(abs(xi-t) for t in (0,0.5,1))>1e-6: bad+=1; print('bad',mp.nstr(x,20),mp.nstr(xi,8))
print('points',len(pts),'bad',bad,'mass',mp.nstr(1e6*F(mp.mpf(10)**6),8))
