# Curated by Paata Ivanisvili
# Theorem 1.8 and Remarks 8.1, 8.2 (mpmath). F(z) = -(m/z) exp int (xi-xi_0)/(t-z) dt is computed from the sets E, F by logarithms.
from mpmath import mp, mpf, mpc, log, exp, pi, sqrt, quad, sinh, inf, diff
mp.dps=30
def L(a,b,z): return log((b-z)/(a-z))                     # int_a^b dt/(t-z), Im z > 0
def Lam0(iv):  return sum(abs(v)*abs(log(abs(b)/abs(a))) for a,b,v in iv)
# phi_0 = xi - 1_(0,inf) given by a list of (a,b,value); the atom is at 0 (no interval contains 0)
def test(iv,m):
    La=Lam0(iv); m0=m*exp(-La); J=sum(v*(1/mpf(a)-1/mpf(b)) for a,b,v in iv)
    Fz=lambda z: -(m/z)*exp(sum(v*L(a,b,z) for a,b,v in iv))
    y=mpf(10)**(-10); z=mpc(0,y); G=-Fz(z)-m0/z            # Cauchy transform of nu minus the atom, near 0
    return La,m0,J,G
print('C(nu)(0) = m_0 J (atom at 0, sets not symmetric):')
for iv,m in [([(0.5,1.2,-0.5),(2,3,-1),(-0.9,-0.4,0.5)],mpf(2)),([(0.3,0.7,-0.5),(-2,-1,0.5),(-0.8,-0.6,1)],mpf(1))]:
    iv=[(mpf(a),mpf(b),mpf(v)) for a,b,v in iv]; La,m0,J,G=test(iv,m)
    print('  m_0 = %s, m_0 J = %s, C(nu)(0) = %s'%(mp.nstr(m0,12),mp.nstr(m0*J,12),mp.nstr(G,12)))
    g=lambda x: mp.im(-(-(m/mpc(x,mpf(10)**(-25)))*exp(sum(v*L(a,b,mpc(x,mpf(10)**(-25))) for a,b,v in iv)))*(-1))/pi
    E=[(a,b) for a,b,v in iv if abs(v)==mpf('0.5')]
    mass=sum(quad(lambda u:g((a+b)/2+(b-a)/2*mp.sin(u))*(b-a)/2*mp.cos(u),[-pi/2,-pi/4,0,pi/4,pi/2]) for a,b in E)
    x2=[b for a,b,v in iv if v==-1]+[a for a,b,v in iv if v==1]            # the other atom: there xi jumps from 0 to 1
    xi=lambda t: next((v+(t>0) for a,b,v in iv if a<t<b),mpf(t>0)); x2=x2[0]
    pts=sorted(set([mpf(-3),mpf(0),x2,mpf(4)]+[p for a,b,v in iv for p in (a,b)]))
    La2=sum(abs(xi((p+q)/2)-((p+q)/2>x2))*abs(log(abs(q-x2)/abs(p-x2))) for p,q in zip(pts[:-1],pts[1:]) if xi((p+q)/2)!=((p+q)/2>x2))
    print('  masses: density %s, atom at 0 %s, atom at %s %s, sum %s of m = %s'%(mp.nstr(mass,9),mp.nstr(m0,9),mp.nstr(x2,3),mp.nstr(m*exp(-La2),9),mp.nstr(mass+m0+m*exp(-La2),10),mp.nstr(m,5)))
print('Remark 8.1: e=0.3, a=1, b=2')
e,a,b=mpf('0.3'),mpf(1),mpf(2); se=sqrt(e)
iv=[(-b,-a,mpf(1)/2),(a,b,-mpf(1)/2),(-a,-se,mpf(1)),(se,a,-mpf(1))]
for z in [mpc(0.4,0.7),mpc(-1.6,0.2),mpc(3,1)]:
    w=sqrt(z-a)*sqrt(z+a)*sqrt(z-b)*sqrt(z+b)
    print('  ',mp.nstr((z*z-e)/(z*w),12),mp.nstr((1/z)*exp(sum(v*L(p,q,z) for p,q,v in iv)),12))
print('   atom',mp.nstr(exp(-Lam0(iv)),12),' e/(ab) =',mp.nstr(e/(a*b),12))
print('Remark 8.2: Lambda(0) =',mp.nstr(mp.nsum(lambda k:log(1+1/k**2),[1,inf]),12),' log(sinh(pi)/pi) =',mp.nstr(log(sinh(pi)/pi),12))
print('   int_E+ dt/t^2 over the k-th pair, k=5: ',mp.nstr(2**5*(1-1/(1+mpf(1)/25)),12),' 2^k/(1+k^2) =',mp.nstr(mpf(32)/26,12))
