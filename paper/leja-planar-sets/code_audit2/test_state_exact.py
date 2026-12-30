# Curated by Paata Ivanisvili
# Lemma 4.2(a) end to end, with the constants M, k0 computed by the formulas of the paper and with exact potentials (test_one_exact.py). For Lemma 4.3(a) see test_vertex_exact.py.
# a, b are of order c_3 rho, which is astronomically small (|lambda| ~ 2^k0/rho^2). So we test the exact limit of cost/(ab) for a,b -> 0:
#   side:   D(x) = -Re(e^2/(x-y)^2)/2 + N_y(x),            claim (4.2a): rho*t*D(x) <= -1/100 for all x in Gamma, x != y (e = tangent at y)
# The sum over the k0 scales: the first 70 exactly, the others by their limit for h -> 0 (derivative of g at y, computed at the 26th scale).
from test_one_exact import *
c0=mpf(1)/16
def setup(D):
    e1,e2,ev,nu=frame(D); return e1,e2,ev,nu
def G(D,ev,q): return log(fabs(D.inv(q,guess(D,q,ev))))
C1={'square':mpf('0.0231'),'triangle':mpf('0.0212'),pi/3:mpf('0.0212'),2*pi/3:mpf('0.0234'),pi/18:mpf('0.0184')}
C2={'square':mpf('0.0832'),'triangle':mpf('0.0749'),pi/3:mpf('0.0749'),2*pi/3:mpf('0.0936'),pi/18:mpf('0.0642')}
for D in (Dom('square'),Dom('triangle'),Dom('bent',pi/3),Dom('bent',2*pi/3),Dom('bent',pi/18)):
    key=D.name if D.name!='bent' else D.beta; c1=C1[key];c2=C2[key]; e1,e2,ev,nu=setup(D)
    M=2/(c0*c1)*(1/(2*c0)+1); k0=mp.ceil(max(8/(c0*c1),800*M))
    print(D.name,'angle/pi',mp.nstr(D.beta/pi,4),' c1=',mp.nstr(c1,4),' M=',mp.nstr(M,6),' k0=',mp.nstr(k0,9))
    for k in (1,2,4,6,8):
        rho=mpf(10)**-k; y=e2*rho; z0=-rho*ev; z1=z0/2; g0=G(D,ev,z0);g1=G(D,ev,z1)
        hs=[c0*rho*mpf(2)**-j for j in range(1,71)]; gp=[]
        w=None
        for h in hs[:26]: gp.append(G(D,ev,y+h*nu))
        dg=gp[-1]/hs[25]; gp+=[dg*h for h in hs[26:]]
        worst=None
        for x in gamma_pts(D,e1,e2,[rho*(1+sg*mpf(2)**-j) for sg in(-1,1) for j in range(1,40)]+[rho*mpf(j)/10 for j in range(1,40)]):
            t=fabs(x-y)
            if t==0: continue
            R=log(fabs(x-z0))-g0-log(fabs(x-z1))+g1; S=mpf(0)
            for h,gg in zip(hs,gp): S+=(log(fabs(1-(h*nu/(x-y))**2))/2-gg/2)/h-c2/rho*R
            S+=(k0-70)*(-dg/2-c2/rho*R); N=M/(k0*rho)*S
            val=rho*t*(-mp.re((e2/(x-y))**2)/2+N)
            if worst is None or val>worst[0]: worst=(val,x)
        print('   side, rho=1e-%d: sup of rho*t*cost/(ab) = %s (claim <= -0.01), at |x-v|/rho = %s'%(k,mp.nstr(worst[0],6),mp.nstr(fabs(worst[1])/rho,5)),flush=True)
