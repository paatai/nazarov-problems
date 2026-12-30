# Curated by Paata Ivanisvili
"""Independent check of (3.4),(3.5),(3.13): J=2 pi(b_y-s_y) computed directly from the boundary curve,
b_y=(1/L) int y ds, s_y=(1/2 pi) int y(theta) d theta (y(theta) = height of the point with outer normal u(theta))."""
from mpmath import mp, mpf, quad, sin, cos, tan, log, sqrt, atan, pi, nstr
import random
mp.dps=25
g=lambda y:log((1+sin(y))/cos(y))
def closed(f1,f2,lp):
    I=f1+f2; s1,s2,c1,c2=sin(f1),sin(f2),cos(f1),cos(f2); B=(lp-I)*c1*c2/sin(I); w1,w2=B/c1,B/c2; h=B*(g(f1)+g(f2))
    a=s1+s2+h; b=c1-c2+w2-w1; u=-(s1+s2)-(w1**2*s1+w2**2*s2+B*h)/2+f1*c1+f2*c2-w1*f1-w2*f2-(c1+c2-w1-w2)*lp/2
    lm=2*pi-lp; m=sqrt(a*a+b*b); t=(lm**2-m**2)/(2*(lm+b)); r0=a/(lm+b); psi=pi/2-2*atan(r0)
    return a,b,m,t,psi,B,u+t*(pi/2-(lm+b)/2)+psi*(b+t)+a
def direct(f1,f2,lp):
    a,b,m,t,psi,B,J=closed(f1,f2,lp)
    # points: P=(0,0) right end of the arc, going back: y(theta)= int_theta^f2 sin(1+B/cos^2) ; lower end E=(0,-t), Q=(-a,b)
    y=lambda th: (cos(th)-cos(f2))+B*(1/cos(f2)-1/cos(th))
    arc_ds=quad(lambda th:y(th)*(1+B/cos(th)**2),[-f1,(f2-f1)/2,f2]); arc_dth=quad(y,[-f1,(f2-f1)/2,f2])
    l=sqrt(a*a+(b+t)**2); int_ds=arc_ds+t*(-t/2)+l*(b-t)/2; L=lp+t+l
    # normals: arc [-f1,f2]; P: (f2,pi/2); E: (pi/2,pi+psi); Q: (pi+psi,2pi-f1)
    int_dth=arc_dth+0*(pi/2-f2)+(-t)*(pi/2+psi)+b*(pi-f1-psi)
    return L, y(-f1)-b, 2*pi*(int_ds/L-int_dth/(2*pi)), J
random.seed(5); k=0
while k<8:
    f2=mpf(random.uniform(.2,1.5)); f1=mpf(random.uniform(-float(f2)+.1,float(f2))); lp=mpf(random.uniform(float(f1+f2),4))
    a,b,m,t,psi,B,J=closed(f1,f2,lp)
    if t<0: continue
    L,e,Jd,Jc=direct(f1,f2,lp); print('f1=%.3f f2=%.3f lU=%.3f t=%.3f: L-2pi %s, closing %s, J direct %s, J closed %s, diff %s'%(f1,f2,lp,t,nstr(L-2*pi,2),nstr(e,2),nstr(Jd,8),nstr(Jc,8),nstr(Jd-Jc,2))); k+=1
