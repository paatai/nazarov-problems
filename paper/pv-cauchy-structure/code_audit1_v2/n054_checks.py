# Curated by Paata Ivanisvili
# Paper audit 1, N054 (paper/pv-cauchy-structure, version 2, Section 11). Numerical checks (not needed for the proofs):
#  (1) formula (11.1) for a purely atomic measure (finite number of atoms, C(nu) not zero);
#  (2) Remark 11.3(c): Cauchy transform, vanishing principal value on the segment and at the atoms, total mass sqrt(2);
#  (3) Remark 11.3(b): Cauchy transform inside/outside, principal value on the circle and at 0;
#  (4) Remark 10.2 / 11.3(a): residue e/(ab), and size of the density times the maximal function near an end point.
import mpmath as mp, random
mp.mp.dps=20
random.seed(3)
z=[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(6)]; m=[mp.mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(6)]
C=[sum(m[k]/(z[j]-z[k]) for k in range(6) if k!=j) for j in range(6)]
p=mp.mpc(0.37,-1.21); F=sum(m[j]/(p-z[j]) for j in range(6))
print('(1)',mp.nstr(abs(F**2-sum(m[j]**2/(p-z[j])**2 for j in range(6))-2*sum(C[j]*m[j]/(p-z[j]) for j in range(6))),5))
g=lambda t: -mp.sqrt(2)/mp.pi*mp.sqrt(1-t*t)/(1+t*t)
def CT(w): return 1/(w-1)+1/(w+1)+mp.quad(lambda t:g(t)/(w-1j*t),[-1,-0.5,0,0.5,1])
w=mp.mpc(0.8,0.3); print('(2) CT:',mp.nstr(CT(w),10),mp.nstr(mp.sqrt(2)*mp.sqrt(w*w+1)/(w*w-1),10),' mass',mp.nstr(2+mp.quad(g,[-1,0,1]),12))
def pv(t0):
    h=lambda t:(g(t)-g(t0))/(1j*(t0-t))
    return 1/(1j*t0-1)+1/(1j*t0+1)+mp.quad(h,[-1,t0,1])+g(t0)/1j*mp.log((1+t0)/(1-t0))
print('    pv on the segment:',[mp.nstr(abs(pv(mp.mpf(t))),4) for t in ('0.1','0.5','0.9')],' at the atom 1:',mp.nstr(abs(mp.mpf(1)/2+mp.quad(lambda t:g(t)/(1-1j*t),[-1,0,1])),4))
c=mp.mpf(3); circ=lambda th:c+mp.expj(th)
def CT3(w): return 1/w+mp.quad(lambda th:mp.expj(th)*1j/(circ(th)*(w-circ(th)))/(mp.pi*1j),mp.linspace(0,2*mp.pi,9))
print('(3) outside*z, inside*z:',mp.nstr(CT3(mp.mpc(1,2))*mp.mpc(1,2),8),mp.nstr(CT3(mp.mpc(3.2,0.1))*mp.mpc(3.2,0.1),8),' pv at 0:',mp.nstr(abs(mp.quad(lambda th:mp.expj(th)*1j/(circ(th)*(0-circ(th)))/(mp.pi*1j),mp.linspace(0,2*mp.pi,9))),4))
a,b,e=mp.mpf(1),mp.mpf(2),mp.mpf('0.6')
rt=lambda z: mp.sqrt(z-a)*mp.sqrt(z+a)*mp.sqrt(z-b)*mp.sqrt(z+b)
f=lambda z:(z*z-e)/(z*rt(z))
eps=mp.mpf('1e-8'); r=eps*1j; print('(4) residue at 0:',mp.nstr(f(r)*r,10),' e/(ab)=',mp.nstr(e/(a*b),10))
dens=lambda x:-mp.im(f(mp.mpc(x,'1e-15')))/mp.pi
mass=e/(a*b)+2*mp.quad(dens,[a,1.2,1.8,b]); print('    mass',mp.nstr(mass,8),' density positive:',all(dens(mp.mpf(x))>0 for x in ('1.05','1.5','1.95')))
def Cr(x,rr):
    tot=(e/(a*b))/x-mp.quad(lambda t:dens(t)/(-(x+t)),[a,1.2,1.8,b])*(-1)*(-1)*(-1)
    s=mp.mpf(0)
    if x-rr>a: s+=mp.quad(lambda t:dens(t)/(x-t),[a,(a+x-rr)/2,x-rr])
    if x+rr<b: s+=mp.quad(lambda t:dens(t)/(x-t),[x+rr,(x+rr+b)/2,b])
    return tot+s
for d in ('1e-2','1e-3','1e-4'):
    d=mp.mpf(d); x=a+d; print('    d=',mp.nstr(d,3),' C_d nu*sqrt(d)=',mp.nstr(Cr(x,d)*mp.sqrt(d),6),' density*sqrt(d)=',mp.nstr(dens(x)*mp.sqrt(d),6))
