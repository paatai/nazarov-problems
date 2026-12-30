# Curated by Paata Ivanisvili
# Lemma C, inequality (6): (c V kappa/h)(z+x/(2h)) < z+gain, a=|tilt component|, z=cos phi, V=sqrt(1-a^2), x=tan xi, A=2x/h, kappa=1/(1-A(z+y0)), y0=(A+sqrt(A^2+4Az))/2,
# h=h_1(a): lower bound for the heights of the arc; gain=0.1 a^2/(N x V) for a/N>=0.07 (from (F1)), else 0, N=1+V^2 kappa(Az+A^2/4)/2. Cells in a and z, monotone bounds at the cell ends, reserve 1e-6.
from math import *
c=.689642; clo=.689641
def h1(a,x): # largest h=k/1000 with a sqrt(1+2xh-h^2)+h sqrt(1-a^2) < 1.25 clo-.25 a (left side increasing in h up to h=sqrt(1-a^2))
    k=0
    while (k+1)/1000<sqrt(1-a*a) and a*sqrt(1+2*x*(k+1)/1000-((k+1)/1000)**2)+(k+1)/1000*sqrt(1-a*a)<1.25*clo-.25*a-1e-6: k+=1
    return k/1000
def table(x,zmin,amax,da=.005,dz=.01):
    worst=(9,)
    na=ceil(amax/da-1e-9); nz=ceil((1-zmin)/dz)
    for i in range(na):
        a0,a1=i*da,min(amax,(i+1)*da); h=h1(a1,x); V=sqrt(1-a0*a0); A=2*x/h
        for j in range(nz):
            z0=zmin+(1-zmin)*j/nz; z1=zmin+(1-zmin)*(j+1)/nz; y0=(A+sqrt(A*A+4*A*z1))/2; t=A*(z1+y0); k=1/(1-t); N=1+.5*V*V*k*(A*z1+A*A/4); assert t<1 and a1<=.5; gain=.1*a0*a0/(N*x*V) if a0/N>=.07 else 0
            # slack is linear in z for fixed kappa: minimum at an end of the z-cell
            m=min(z+gain-c*V*k/h*(z+x/(2*h)) for z in (z0,z1))
            if m<worst[0]: worst=(m,a0,a1,z0,h)
    return worst
if __name__=='__main__':
    print('Lemma C : xi<=0.02, phi<=82 deg, |a|<=0.43: smallest slack (slack,a0,a1,z0,h1) =',table(tan(.02)*1.0000001,cos(radians(82)),.43))
    print('Statement 3: xi<=0.02, phi<=62 deg, |a|<=0.1:',table(tan(.02)*1.0000001,cos(radians(62)),.1))
    for xi,ph,am in ((.05,62,.1),(.05,62,.3),(.05,62,.43),(.05,70,.3),(.03,75,.43)): print('xi<=%.3f phi<=%d |a|<=%.2f:'%(xi,ph,am),table(tan(xi)*1.0000001,cos(radians(ph)),am))
