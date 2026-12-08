"""Single-point example: H_mu(0,t) = 0 for all t but rho_0 != 0 (evidence that the hypothesis
'rho_x vanishes on (0,eps)' in A2 cannot simply be dropped for general phi in F).

phi = 1_[0,1) + (1/4) 1_[0,2)  (phi in F with b = 2; not admissible).  Mellin transform
M(s) = int_0^2 phi(u) u^{s-1} du = (1 + 2^{s-2})/s, zero at s = 2 + i*gamma, gamma = pi/ln 2.
mu on R: density 1 on (0,inf), density 1 + cos(gamma ln|y|) on (-inf,0).  Then rho_0 = r cos(gamma ln r) dr != 0
and H_mu(0,t) = Re(t^s M(s)) = 0.  (mu is of course not phi-symmetric at other points.)
"""
import mpmath as mp

mp.mp.dps = 30
gamma = mp.pi / mp.log(2)


def phi(u):
    return (1 if u < 1 else 0) + (mp.mpf(1) / 4 if u < 2 else 0)


def H0(t):
    # H(0,t) = int (0-y) phi(|y|/t) dmu(y) = int_0^inf r phi(r/t) [ (1+cos(gamma ln r)) - 1 ] dr
    f = lambda r: r * mp.cos(gamma * mp.log(r))
    return mp.mpf(5) / 4 * mp.quad(f, [0, t]) + mp.mpf(1) / 4 * mp.quad(f, [t, 2 * t])


def control(t):
    # rho_0((0,t)) = int_0^t r cos(gamma ln r) dr (the Mattila quantity at x=0), generally nonzero
    return mp.quad(lambda r: r * mp.cos(gamma * mp.log(r)), [0, t])


for t in [mp.mpf('0.37'), mp.mpf('1'), mp.mpf('2.9'), mp.mpf('11.3')]:
    print(f"t={mp.nstr(t, 4)}:  H(0,t)={mp.nstr(H0(t), 6)}   rho_0((0,t))={mp.nstr(control(t), 6)}")
