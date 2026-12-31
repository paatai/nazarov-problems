# Curated by Paata Ivanisvili
# Own numerical checks for the audit of Paper I (N054): stars of folded polygons, Examples 13.5, 13.6, 13.1, the law (13.2), Section 13.5
import mpmath as mp, random
mp.mp.dps=30; random.seed(3); C=mp.mpc; pi=mp.pi
rnd=lambda a=1: C(random.uniform(-a,a),random.uniform(-a,a))
# 1. regular m-gon: F=z^-2 (1-z^-m)^(-1/2), measure (i/pi)F_+ dw on the arms; transform at random points, mass of an arm, principal value on an arm
for m in (3,4,5,7):
    F=lambda z: z**-2*(1-z**-m)**mp.mpf(-.5)
    Fp=lambda x: F(C(x,mp.mpf(10)**-25)); g=lambda x: (1j/pi)*Fp(x)
    arms=[mp.expjpi(mp.mpf(2)*k/m) for k in range(m)]
    # by the symmetry F(wz)=w^-2 F(z): density on arm k in the parameter x is (i/pi) w^-2 F_+(x) w dx
    def CT(z): return sum(mp.quad(lambda x: g(x)*w**-1/(z-x*w),[0,.5,1]) for w in arms)
    e=max(abs(CT(z)-F(z)) for z in [rnd(2) for _ in range(4)])
    x0=mp.mpf('.37'); d=mp.mpf(10)**-6
    pv=sum(mp.quad(lambda x: g(x)*w**-1/(x0-x*w),[0,.5,1]) for w in arms[1:])+mp.quad(lambda x: g(x)/(x0-x),[0,x0-d])+mp.quad(lambda x: g(x)/(x0-x),[x0+d,.7,1])
    side=2*mp.quad(Fp,[0,.5,1]); print("m=%d: |C nu-F| <= %s, |p.v. at .37| = %s, |nu(arm)+side/(2 pi i)| = %s"%(m,mp.nstr(e,3),mp.nstr(abs(pv),3),mp.nstr(abs(mp.quad(g,[0,.5,1])+side/(2j*pi)),3)))
# 2. Example 13.6
h=lambda z: 1/(mp.sqrt(z-1)*mp.sqrt(z-2)); f=lambda x: (1j/pi)*(x+1)/x*h(C(x,mp.mpf(10)**-25)); m1=h(C(0)); mass=mp.quad(f,[1,1.5,2]); beta=mp.quad(lambda x: f(x)/(0-x),[1,1.5,2]); com=mp.quad(lambda x: f(x)*x,[1,1.5,2])
print("Ex. 13.6: m/h(0)=%s, total mass %s, a_1=%s (4/7=%s), a_2=%s"%(mp.nstr(m1/h(C(0)),5),mp.nstr(m1+mass,8),mp.nstr(m1/beta,10),mp.nstr(mp.mpf(4)/7,10),mp.nstr(com/(m1+mass),10)))
# 3. law (13.2) and a_j(L Z)=L(a_j(Z)) for random point masses; Example 13.5
def bal(x,mm,j): b=sum(mm[k]/(x[j]-x[k]) for k in range(len(x)) if k!=j and x[k]!=mp.inf); return x[j]+mm[j]/b
w=0
for _ in range(200):
    n=random.randint(2,5); x=[rnd() for _ in range(n)]; mm=[rnd() for _ in range(n)]; a=rnd(3); L=lambda z: 1/(z-a)
    y=[L(t) for t in x]+[C(0)]; mL=mm+[-sum(mm)]   # the mass at infinity goes to 0
    w=max(w,max(abs(bal(y,mL,j)-L(bal(x,mm,j)))/(1+abs(L(bal(x,mm,j)))) for j in range(n)))
    cm=sum(s*t for s,t in zip(mm,x))/sum(mm); w=max(w,abs(bal(y,mL,n)-L(cm))/(1+abs(L(cm))))
print("law a_j(LZ)=L(a_j(Z)), also for infinity (centre of mass): largest relative error",mp.nstr(w,3))
om=mp.expjpi(mp.mpf(2)/3)
for m1,m2 in ((om,C(1)),(1/om,C(1)),(C(2,1),C(1))): print("Ex. 13.5: m1/m2=%s: a_1=%s a_2=%s a_3=%s"%(mp.nstr(m1/m2,4),mp.nstr(-m1/m2,5),mp.nstr(1+m2/m1,5),mp.nstr(m2/(m1+m2),5)))
# 4. Section 13.5: F_1(h(z))=F_0(z)/h'(z), F_0=m/z+k z (odd), balance point at h(0)
for _ in range(3):
    p=rnd(2)+2; eta=.2*abs(p)**2*mp.expj(random.uniform(0,6)); m=C(.7); k=rnd(); H=lambda z: z+eta/(z-p); dH=lambda z: 1-eta/(z-p)**2
    N=64; r=mp.mpf('.01'); z0=lambda zeta: mp.findroot(lambda z: H(z)-zeta,(zeta-H(0))/dH(0))
    b=sum((lambda zz: (m/zz+k*zz)/dH(zz))(z0(H(0)+r*mp.expjpi(mp.mpf(2)*q/N))) for q in range(N))/N
    print("Sec. 13.5: a_1(Z_1) from the Laurent series minus formula: %s"%mp.nstr(abs(H(0)+m/b-(-eta/p+p**3/eta*(1-eta/p**2)**2)),3))
# 5. Example 13.1(i): change of the truncated integral for r in the middle of the interval
for l in (3,5,7):
    rho=mp.mpf(16)**-l; al=mp.mpf(8)**-l; r=rho*(1+al/2); v=mp.quad(lambda t: (1/(r*mp.expj(t)))*1j*r*mp.expj(t)/(pi*1j*r*mp.expj(t)),[-al,al]); print("Ex. 13.1: l=%d: |change| = %s, 2^{l+1}/pi = %s"%(l,mp.nstr(abs(v),6),mp.nstr(2**(l+1)/pi,6)))
