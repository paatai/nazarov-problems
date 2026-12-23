# Curated by Paata Ivanisvili
# Proposition 4.1 and the identities (3.7), (3.8) for a body without further symmetry
from own_definitions import *
import re
src=open(ANC+'../../../targets/central-section-perimeters-3/code_blind_A4/identity_check.py').read()
i=src.index('PI=np.pi'); j=src.index("tot=pair(-ro*"); ns={'np':np}; exec('from scipy.special import sph_harm_y, eval_legendre\n'+src[i:j],ns)   # my own body, quadrature, A_theta, spectral pairing
g=lambda n: ns[n]
yy=np.log(g('rho')); XX=g('XX'); Qee,Q22,Qex,dQ=g('Qee'),g('Q22'),g('Qex'),g('dQ'); tr=Qee+Q22; Qvv=XX*Qee; W=g('W'); one=np.ones(g('NP'))
col=lambda t: t[:,None]*one; G=kern(col(yy),g('q'),g('p'),g('Qtt'),g('Qtu'),g('Quu'),col(dQ),col(tr),col(Qvv),col(XX))
t1=g('pair')(G); t3,t4,t5=local(yy,XX,tr,Qvv,dQ); rhs=c2*g('PER')-g('LAP')
print('int L = %.9f   right side of Proposition 4.1 = %.9f'%((W*(t1+t3+t4+t5)).sum(),rhs)); print('(3.7): %.1e  (3.8): %.1e   (relative)'%(abs((W*t4).sum())/(W*abs(t4)).sum(),abs((W*t5).sum())/(W*abs(t5)).sum()))
