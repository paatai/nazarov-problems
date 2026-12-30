# Curated by Paata Ivanisvili
# paper audit 2, N121: C_* from the system (1.3), phi_D and C_D, with 30 digits. (These two lines were added at the merge.)
from mpmath import mp, mpf, sqrt, quad, findroot, matrix, pi, diff, acos, atanh, sin, cos, tan
mp.dps=30
def parts(G,t,g0):
    y1=3*G/2; y2=G+t+sqrt((G+t)**2-3*G*G/4+2*g0)
    ga=lambda y: g0-((y-G)**2-G*G/4)/2
    r0=sqrt(t*t-g0*g0); xi1=1+y1*g0/r0
    I1=quad(lambda y: ga(y)/sqrt(t*t-ga(y)**2),[y1,y2]); xi2=xi1+I1
    len_=2+2*(y1*t/r0+quad(lambda y: t/sqrt(t*t-ga(y)**2),[y1,y2])+acos(y2))
    # area and moment: int xi dy, int y xi dy on [0,1]
    A0=y1+g0/r0*y1**2/2; M0=y1**2/2+g0/r0*y1**3/3
    # by parts on [y1,y2]
    f=lambda y: ga(y)/sqrt(t*t-ga(y)**2)
    A1=y2*xi2-y1*xi1-quad(lambda y:y*f(y),[y1,y2]); M1=(y2**2*xi2-y1**2*xi1-quad(lambda y:y*y*f(y),[y1,y2]))/2
    w=sqrt(1-y2**2); A2=(acos(y2)-y2*w)/2; M2=w**3/3
    A=2*(A0+A1+A2); M=2*(M0+M1+M2); return xi2-w, M-G*A, t*len_-G*A, len_
s=findroot(lambda G,t,g: parts(G,t,g)[:3],(mpf('0.42665687'),mpf('0.12385920'),mpf('-0.04999619')))
L=parts(*s)[3]; print('G,tau,gamma',s.T,'\nL',L,' C*',pi*s[0]/L)
def VT(c):
    A=atanh(sin(c)); k=(pi-c-sin(c))/(A+tan(c)); t=(sin(c)+k*A)/pi; V=(k*k*(sin(c)/cos(c)**2-A)/2+k*(A-sin(c)))/pi; return V/t,k,t
c=findroot(lambda c: diff(lambda x: VT(x)[0],c),mpf('1.0253')); v,k,t=VT(c); print('phi_D',c,'C_D',v/(2*pi),'2C_D',v/pi,'k_D',k,'t_D',t, 'k_D/cos-cos',k/cos(c)-cos(c))
