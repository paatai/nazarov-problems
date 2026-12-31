# Curated by Paata Ivanisvili
# Independent check with 50 digits: formula (4.1) for S (including the exact tail integral), compared with verify_A (mode P); F_0; A[sigma]
import sys,subprocess
from mpmath import mp,mpf,quad,inf,exp,log,sqrt,nsum,linspace
import random
mp.dps=40
fn=sys.argv[1]; L=[l for l in open(fn) if not l.startswith('#')]; sm,hw=map(mpf,L[0].split()); T0,kap,wT,h0,r,wa=map(mpf,L[1].split()); nh=int(L[2]); H=[tuple(map(mpf,l.split())) for l in L[3:3+nh]]; n=int(L[3+nh]); R=[l.split() for l in L[4+nh:4+nh+n]]
R=[(int(a[0]),mpf(a[1]),mpf(a[2]),mpf(a[3])) for a in R]
def rings(s):
    o=[]
    for c,dx,b,w in R:
        z=c+dx; W=z*z+b
        if c==0: w=w*(W**(-mpf(3)/4*(s-sm)) if W<1 else W**(-(s-sm)/2))
        o.append((z,b,w))
    for k in range(100): h=h0*r**k; o.append((mpf(0),h*h,wa*h**(3-3*s/2)))
    return o
def Hf(y1,a,q): return sum(C*((y1-ai)**2+a+t)**-q for C,ai,t in H)
def S(y1,a,s,low=True):
    p=(s+1)/2;q=(3-s)/2;e=(3*s-4)/2;X=(y1-1)**2+a;W=y1**2+a;fy=X**-p;Hy=Hf(y1,a,q);t=mpf(0)
    for z,b,w in rings(s):
        T=(z-1)**2+b;D=(y1-z)**2+a+b;fz=T**-p
        t+=w*((fy-fz)*(X-T)*D**(-q-1)/2+p/(2*q)*(fy+fz)*D**-q-(1-q)/q*(fy*T**-q+fz*X**-q)+(Hy+Hf(z,b,q))*D**-q/(2*q))
    t+=wT/q*(T0**(q-1)*(X**-q-(X+T0)**-q)-T0*fy*(T0**-q-(X+T0)**-q))
    J=((X+T0)**(1-q)-X**(1-q))/(1-q); t+=wT/(2*q)*(Hy+Hf(1,T0,q))*J if low else wT/(2*q)*quad(lambda u:(Hy+Hf(1,u,q))*(X+u)**-q,[0,T0/100,T0])
    t-=(s-1)*(W**(e/2)-1)*fy+W**(-s/4)*sum(C*((1-ai*y1)**2+ai**2*a+tt*W)**-q for C,ai,tt in H)+kap*X**-q/(2*q); return t
def norm(y1,a,s): X=(y1-1)**2+a;W=y1**2+a; return X**((3-s)/2)*(W/(1+W))**(s/4)
random.seed(7); pts=[]
for i in range(30):
    c=random.randint(0,1); m=random.randint(-23,-2) if c else random.choice([random.randint(-30,-7),random.randint(-6,26)]); al=round(random.uniform(-2,2),3); be=round(random.uniform(0,4),3) if i%3 else 0.0
    if max(abs(al),be**.5)<1: al=1.5
    pts.append((round(float(sm)+random.uniform(-1,1)*float(hw),6),c,m,al,be))
open('pts_mp.txt','w').write(''.join('%.6f %d %d %.3f %.3f\n'%p for p in pts)); out=subprocess.run(['./verify_A',fn,'P','pts_mp.txt'],capture_output=True,text=True).stdout.strip().split('\n'); worst=0
for (s,c,m,al,be),l in zip(pts,out):
    s=mpf('%.6f'%s); lam=mpf(2)**m; y1=c+lam*mpf('%.3f'%al); a=lam**2*mpf('%.3f'%be); v=S(y1,a,s)*norm(y1,a,s); x=l.split(); d=abs(v-mpf(x[0])); worst=max(worst,d)
    print('s %s c %d m %d (%.3f,%.3f): mp %.10e  program %s width %s diff %.1e'%(mp.nstr(s,8),c,m,al,be,float(v),x[0],x[1],float(d)))
print('largest difference',float(worst))
s=sm;p=(s+1)/2;q=(3-s)/2; Z=rings(s)
A=mpf(0)
for i,(z,b,w) in enumerate(Z):
    Ti=(z-1)**2+b;fi=Ti**-p;Hi=Hf(z,b,q)
    for j,(z2,b2,w2) in enumerate(Z[:i+1]):
        T=(z2-1)**2+b2;D=(z-z2)**2+b+b2;f=T**-p; k=(fi-f)*(Ti-T)*D**(-q-1)/4+p/(4*q)*(fi+f)*D**-q-(1-q)/(2*q)*(fi*T**-q+f*Ti**-q)+(Hi+Hf(z2,b2,q))*D**-q/(4*q); A+=w*w2*k*(2 if j<i else 1)
for z,b,w in Z:
    X=(z-1)**2+b; A+=2*wT*w*((T0**(q-1)*(X**-q-(X+T0)**-q)-T0*X**-p*(T0**-q-(X+T0)**-q))/(2*q)+quad(lambda u:(Hf(z,b,q)+Hf(1,u,q))*(X+u)**-q,[0,T0])/(4*q)) if False else 2*wT*w*((T0**(q-1)*(X**-q-(X+T0)**-q)-T0*X**-p*(T0**-q-(X+T0)**-q))/(2*q)+(Hf(z,b,q)+Hf(1,T0/2,q))*((X+T0)**(1-q)-X**(1-q))/(1-q)/(4*q))
A+=wT**2*((3-2**(2-q))/(2*q*(1-q))+Hf(1,T0/2,q)*T0**(2-q)*(2**(2-q)-2)/((1-q)*(2-q))/(2*q)); print('kap-A[sigma] at s=sm (mp, H on the tail replaced by its middle value):',mp.nstr(kap-A,10))
