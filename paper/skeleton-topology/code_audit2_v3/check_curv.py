"""Test of Remark 2.7 (floating point, evidence only): densities p = prod |z-c_i|^(2 a_i) |F|^2 with a_i > 0 and polynomials F, so that
log p is subharmonic, and p = max(|F_1|^2, |F_2|^2).  Checked: -d/dt v(t) at 0 minus p(0)/2 > 0, by quadrature of (2.6) for s_0 = 1."""
import numpy as np
rng=np.random.default_rng(7); x,w=np.polynomial.legendre.leggauss(60)
def grid(rs):
    b=np.unique(np.concatenate([[0],rs,[1]])); R=np.concatenate([(v-u)/2*x+(u+v)/2 for u,v in zip(b,b[1:])]); W=np.concatenate([(v-u)/2*w for u,v in zip(b,b[1:])])
    t=2*np.pi*(np.arange(360)+.5)/360; z=R[:,None]*np.exp(1j*t); return z,(W*R)[:,None]*np.ones(360)*2*np.pi/360
low=9
for k in range(400):
    m=rng.integers(1,4); c=np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m)); a=rng.choice([.1,.5,.9,1.7],m)
    F=rng.normal(size=rng.integers(1,8))+1j*rng.normal(size=1); z,dA=grid(abs(c))
    if k%4==0: F2=rng.normal(size=5)+0j; dens=lambda u: np.maximum(abs(np.polyval(F,u))**2,abs(np.polyval(F2,u))**2)
    else: dens=lambda u: np.prod([abs(u-ci)**(2*ai) for ci,ai in zip(c,a)],axis=0)*abs(np.polyval(F,u))**2
    # make it nearly extremal in a third of the cases: weight that grows towards the sink
    if k%3==0: s=rng.random()*1.4; d0=dens; dens=lambda u,d0=d0,s=s: d0(u)*abs(1.02-u)**(-2*s)
    p=dens(z); J=((2-(1/z+z).real)*p*dA).sum()/np.pi; A=(p*dA).sum()/np.pi; low=min(low,(J-.5*dens(np.array([0j]))[0])/A)
print('400 densities: min of (-v_t(0) - p(0)/2)/(area/pi) = %.4f > 0'%low); assert low>0
