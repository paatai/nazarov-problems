"""Paper audit 1, confirmation round (version 3, revision 1): the upper endpoint of my own C_4 enclosure to 10 digits
(audit_normalise.py prints it with %.4f, which rounds to nearest), and the later uses of C_4 with the new quoted bound."""
import runpy
import io
import contextlib
from mpmath import iv, mpf

with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('audit_normalise.py')
bound = ns['bound']
C4, _ = bound(4, '0.01', '2.65')
print("my C_4 enclosure at s = 2.65: [%s, %s]" % (mpf(C4.a), mpf(C4.b)))
print("upper endpoint <= 357.5727: %s ; <= 357.5728: %s ; <= 357.6: %s"
      % (mpf(C4.b) <= mpf('357.5727'), mpf(C4.b) <= mpf('357.5728'), mpf(C4.b) <= mpf('357.6')))
for G, g, name in (('1.37e-4', '3.8e-7', '(b), lambda_0 = 2/5'), ('7.0e-5', '1.95e-7', '(c), lambda_0 = 1/2')):
    G, g = iv.mpf(G), iv.mpf(g)
    print("Theorem 1.5%s: Gamma/357.5728 >= %.6e, Gamma/357.6 >= %.6e (>= gamma = %s: %s) ; 357.6*gamma = %.6e < Gamma: %s"
          % (name, mpf((G / iv.mpf('357.5728')).a), mpf((G / iv.mpf('357.6')).a), mpf(g.a),
             mpf((G / iv.mpf('357.6')).a) >= mpf(g.b), mpf((iv.mpf('357.6') * g).b), mpf((iv.mpf('357.6') * g).b) < mpf(G.a)))
