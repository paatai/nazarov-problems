# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  Theorem 1: mu(p) (bessel_remez.py) against e_0 = 1/2 - (p/4) log(e/(2p)); the two sides of (3.1);
the quotient (mu - e_0)/(p l)^2, l = (1/2) log(e/(2p)); and x_1/sqrt(2p)."""
import sys
from flint import arb
from bessel_remez import Approx

for a in sys.argv[2:]:
    p = arb(a).mid()
    A = Approx(p, int(sys.argv[1]))
    R = A.run()
    lo, hi = A.spread(80)
    mu = R * p.gamma() * (arb.pi() * p / 2).sin() / arb.pi()
    l = (1 - (2 * p).log()) / 2
    e0 = arb(1) / 2 - p * l / 2
    d = mu - e0
    print(f"p={a}: mu={mu.str(24, radius=False)} mu-e0={float(d):.6e}  (3.1): {float(-1.25*p*p*l):.2e} <= . <= {float(46*p*p*l*l):.2e}  (mu-e0)/(pl)^2={float(d/(p*l)**2):.6f}"
          f"  (1/2)(2p/e)^(p/2)-mu over p^2 l: {float((((p/2)*((2*p).log()-1)).exp()/2-mu)/(p*p*l)):.5f}  x1/sqrt(2p)={float(A.xs[1]/(2*p).sqrt()):.8f} spread[{lo:.0e},{hi:.0e}]", flush=True)
