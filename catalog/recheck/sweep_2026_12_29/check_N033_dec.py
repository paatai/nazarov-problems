# Curated by Paata Ivanisvili
from mpmath import mp, mpf, sqrt, log, exp, erfc, pi
mp.dps=150
s=sqrt(mpf(3)); phi=lambda x: exp(-x*x/2)/sqrt(2*pi); Q=lambda x: erfc(x/sqrt(mpf(2)))/2
Z='''1122770573915569018921427146078 911681063291608183146488035194 828953032168515058114715175404 805908181495182892071640216083 800795211585342364442770810662 799745843177717203212642472216 799534409937067150191672653704 799491972413617039453894341060
799483461237555022138108595996 799481754521044199518053672628 799481412289828190055788876603 799481343665970836926881216211 799481329905743721266772510590 799481327365697606150939280156 799481664850404286847223129485 800000000028034567744085515441'''.split()
Z=[mpf(x)/mpf(10)**30 for x in Z]
a=[mpf(1)]; b=[];t=[];P=[];R=[]
for i in range(16):
    ti=s-a[i]; u=ti/s; z=Z[i]; low=mpf(78)/100+mpf(42)/100*u+mpf(4)/5*u*u
    assert low<z<low+mpf(1)/25,(i,low,z)
    h=z*ti; bi=a[i]+2*h; D=1+h*h; m=(a[i]+h)/sqrt(D); assert a[i]<m<s<bi<3
    P.append(log(1+bi*h)-mpf(3)/2*log(D)+(a[i]**2-m*m)/2); R.append(log(1-a[i]*h)-mpf(3)/2*log(D)+(bi*bi-m*m)/2)
    a.append(m); b.append(bi); t.append(ti)
l=mpf(0); v=Q(a[16]); e=(s-a[16])**4; d=(s-a[16])**5; print('s-a16',mp.nstr(s-a[16],5))
for i in range(15,-1,-1):
    de=abs(R[i]+l); assert de*mpf(10)**28<t[i]**4,(i,mp.nstr(de,5))
    rho=de+e; assert rho<mpf(1)/10
    d=2*d+4*rho**2/t[i]**3; e=e+2*rho; v=2*v-Q(b[i]); l=l+P[i]
print('d0',mp.nstr(d,8)); assert d<mpf(10)**-46
N=3223805900304169219804067605349188657847282217
lo=1/(2*v)*mpf(10)**45; hi=1/(2*(v-d))*mpf(10)**45
print('10^45 C between N +',mp.nstr(lo-N,8),'and N +',mp.nstr(hi-N,8))
print('checks of (17):',mp.nstr(phi(1)/(2*Q(1)),8),mp.nstr(Q(1)-phi(1)*(s-1)**5/8,8),mp.nstr(mpf('1.84')**5*phi(mpf('1.84')),8), 4*mpf('3.19')*Q(sqrt(mpf(2)))>1)
C=1/(2*v); print('C =',mp.nstr(C,46)); print('c = C/sqrt(2 pi) =',mp.nstr(C/sqrt(2*pi),46))
