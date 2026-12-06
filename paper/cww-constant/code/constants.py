"""Ball-arithmetic (python-flint arb, 128 bits) evaluation of the explicit constants quoted in the paper.
Phi(x) = int_x^inf exp(-y^2/2) dy = sqrt(pi/2) erfc(x/sqrt2).   usage: python3 constants.py"""
from flint import arb, ctx
ctx.prec = 128
SQ2 = arb(2).sqrt()
S3 = arb(3).sqrt()


def Phi(x):
    return (arb.pi() / 2).sqrt() * (arb(x) / SQ2).erfc()


cL, cU = arb('1.286112477243'), arb('1.286114748407')
lam = 1 - arb(2) ** -21
print('Phi(0) = sqrt(pi/2)              =', Phi(0).str(20))
print('Phi(1)                           =', Phi(1).str(20))
print('Phi(sqrt3)                       =', Phi(S3).str(20))
print('1/(2 Phi(1))       [old lower]   =', (1 / (2 * Phi(1))).str(20))
print('1/(4 Phi(sqrt3))   [old upper]   =', (1 / (4 * Phi(S3))).str(20))
print('exp(-3/2)/Phi(sqrt3) [CWW upper] =', ((-arb(3) / 2).exp() / Phi(S3)).str(20))
print('B(sqrt3) = c Phi(sqrt3) lies in  [%s, %s]' % ((cL * Phi(S3)).str(15), (cU * Phi(S3)).str(15)))
err = arb(2) ** -21 * cU * (-arb(1) / 2).exp() / lam
print('2^-21 c_W e^(-1/2) / lam  (c_W <= 1.286114748407) =', err.str(15), ' < 3.72e-7:', bool(err < arb('3.72e-7')))
print('dilation cost c (1-lam) sqrt3 e^(-3/2)/Phi(sqrt3) at c = 1.2861124774 =',
      (arb('1.2861124774') * (1 - lam) * S3 * (-arb(3) / 2).exp() / Phi(S3)).str(10))
