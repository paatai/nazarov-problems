# Curated by Paata Ivanisvili
# X = unit disc, x_0 = 0 -> oo, one more end p = r. Claim: V(r) has the real diameter [-1/(r(1-r^2)), (3-4E/K)/(r(1-r^2))], E, K complete elliptic integrals, modulus r.
# Test 1: the vertical slit map Q of the double cover: dQ = [1/(z-r)+z/(1-rz)+g]dz/sqrt(z(z-r)(1-rz)), g from the period; imaginary along |z|=1, period 0.
# Test 2: Loewner support points for several r.
import numpy as np
from scipy.special import ellipk,ellipe
from scipy.integrate import quad
from loewner_V import support
import jax.numpy as jnp
for r in (0.3,0.5,0.7):
    K=ellipk(r*r); E=ellipe(r*r); lo=-1/(r*(1-r*r)); hi=(3-4*E/K)/(r*(1-r*r))
    J0=quad(lambda t:1/abs(1-r*np.exp(1j*t)),0,2*np.pi)[0]; J1=quad(lambda t:(np.exp(1j*t)/(1-r*np.exp(1j*t))).real/abs(1-r*np.exp(1j*t)),0,2*np.pi)[0]
    g=-2*J1/J0; kap=r/(1-r*r)+g-(1-2*r*r)/(2*r*(1-r*r))
    p=jnp.array([r+0j]); a=support([-1.0+0j],p,starts=2)[1][0]; b=support([1.0+0j],p,starts=2)[1][0]; c=support([-1j],p,starts=2)[1][0]
    print('r=%.1f  formula [%.6f, %.6f]  period computation %.6f  Loewner: %.5f, %.5f; top point %.4f%+.4fi (centre %.4f, radius %.4f)'%(r,lo,hi,2*kap,a.real,b.real,c.real,c.imag,(lo+hi)/2,(hi-lo)/2))
