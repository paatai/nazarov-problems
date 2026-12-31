# Curated by Paata Ivanisvili : small checks for Sections 9 to 11 (audit 1 of N054, Paper II)
import numpy as np, cmath
from scipy.integrate import quad
# (10.4): one-sided limits of a Cauchy transform at a point of a curved arc, density d
arc=lambda s:s+0.35j*s*s; ds=lambda s:abs(1+0.7j*s); den=lambda s:(1.3-0.4j)*np.cos(s)+0.2*s
s0=0.4; x=arc(s0); tau=(1+0.7j*s0)/abs(1+0.7j*s0)
def C(z): f=lambda s:den(s)*ds(s)/(z-arc(s)); return quad(lambda s:f(s).real,-1,1,points=[s0],limit=4000)[0]+1j*quad(lambda s:f(s).imag,-1,1,points=[s0],limit=4000)[0]
def PV(r):
    f=lambda s:den(s)*ds(s)/(x-arc(s)); 
    from scipy.optimize import brentq
    a=brentq(lambda s:abs(arc(s)-x)-r,-1,s0); b=brentq(lambda s:abs(arc(s)-x)-r,s0,1); return sum(quad(lambda s:f(s).real,*I,limit=2000)[0]+1j*quad(lambda s:f(s).imag,*I,limit=2000)[0] for I in ((-1,a),(b,1)))
pv=PV(1e-4); q=np.pi*1j*den(s0)/tau; h=1e-3
print('(10.4) left  side: error',abs(C(x+1j*tau*h)-(pv-q)),'  right side: error',abs(C(x-1j*tau*h)-(pv+q)))
# Lemma 11.2(b): h_c and the mass of the last term
m=0.3-0.2j; nu=lambda z:m/z+0.4/z**2
for c in (10,100,1000):
    v=quad(lambda t:abs(c*nu(c+np.sin(t))),-np.pi/2,np.pi/2)[0]/np.pi
    g=[abs(abs(-c/cmath.sqrt((z-c)**2-1))-1) for z in (0,1,1j,-1-1j)]; print(f'(11.2) c={c}: last term {v:.5f} -> |m|={abs(m):.5f};  max ||h_c|-1| on |z|<=1.5: {max(g):.4f}')
# Proposition 9.1: the constant for |s|,|t| <= 1/6
print('(9.1) sum of the two terms at 1/6:',(1/6)/(5/6)+(1/6)/((5/6)**2),'<= 1/2')
# Lemma 8.2: |s+it| + 3e < 4 for e = 1/20, rectangle within 5e of its boundary
e=1/20; print('(8.2) 2 sqrt 2 + 3e =',2*2**.5+3*e,'; 1.1 sqrt 2 + 5e =',1.1*2**.5+5*e,'< 2; distance to 0 >=',1-5*e)
