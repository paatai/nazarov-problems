# Curated by Paata Ivanisvili
# the formal error (11.6), exact Laurent polynomials
from fractions import Fraction as F
import numpy as np
from formal import Eser, SIN, L
from onestep import kap
S2=SIN*SIN
class Wbar:   # wbar = sin^2(th) * Q(th), exact Laurent polynomials, summed over orders M+2..Kmax
    def __init__(s,X,eps,Kmax):
        E=Eser(X,[F(0),F(1),kap],Kmax); s.q={}
        for j,p in enumerate(E):
            odd=L({k:v for k,v in p.d.items() if k%2})
            if not odd.d: continue
            q=odd.divsin().divsin()
            for k,v in q.d.items(): s.q[k]=s.q.get(k,0)+eps**j*complex(float(v[0]),float(v[1]))
    def __call__(s,th,s2):  # s2 = sin^2 th supplied accurately
        Z=np.exp(1j*th); return s2*sum(c*Z**k for k,c in s.q.items())
