# Curated by Paata Ivanisvili
# Paper audit 1. Section 6.3 (lower bound of Theorem 3), with the printed parameters s, kappa, rho, x_0, x_1, b, for f = F:
#   exact gradient of U_F from G = e^{(z-s)^2/2} J, J = Phi(b-z+s)-Phi(-(z-s)); ascending curves from the segment sigma.
#   Checks: errors e_1,e_2 of (6.3) <= min(1,s)/10 in Q'; curves stay in Q'; |X| >= R for t in [t_1,t_2]; flux (6.4) >= pi/2; area >= e^{-T}.
import numpy as np
from scipy.special import wofz
from scipy.integrate import solve_ivp, quad
phi = lambda z: np.exp(-z*z/2)/np.sqrt(2*np.pi)
def tail(z):                                                       # Phi(-z) for Re z > 0
    return 0.5*np.exp(-z*z/2)*wofz(1j*z/np.sqrt(2))
print("   R      T        s      max err/min(1,s)   flux    curves in Q'   min |X| at t_1  / R   log(area)+T")
for R in (2., 5., 20., 100.):
    for T in (1., np.sqrt(R*R/np.log(R)), R*R/np.log(R)):
        s = 8*R/T; k = min(1, s)/(70*(1+s)); rho = 2+np.sqrt(4+2*np.log(1/k)); x0 = s+rho; x1 = x0+2*R+2*s+4; b = x1-s+rho
        def q(z):                                                  # J'/J
            J = 1-tail(z-s)-tail(b-z+s); return (phi(z-s)-phi(b-z+s))/J
        def asc(x, y):                                             # grad U_F, F = (z-x1)/x1 * G
            z = x+1j*y; w = 1/(z-x1)+(z-s)+q(z); return w.real-x, -w.imag-y
        gx, gy = np.meshgrid(np.linspace(x0-1.5, x1+1.5, 4001), np.linspace(-1.5, 1.5, 41)); err = abs(q(gx+1j*gy)).max()/min(1, s)
        r0 = 1/(4*(1+s)); d = r0/2; t1 = R/(.9*s); t2 = t1+1
        flux = quad(lambda Y: -asc(x1-d, Y)[0], -d, d)[0]
        inside = True; mx = np.inf
        for Y0 in np.linspace(-d, d, 9):
            S = solve_ivp(lambda t, u: asc(u[0], u[1]), (0, t2), [x1-d, Y0], rtol=1e-9, atol=1e-11, dense_output=True)
            X = S.y[0]-x1; inside &= bool((S.y[0] >= x0-1.5).all() and (abs(S.y[1]) <= 1).all() and (np.diff(X) < 0).all()); mx = min(mx, abs(S.sol(t1)[0]-x1)/R)
        area = flux*(np.exp(-2*t1)-np.exp(-2*t2))/2
        print("%6.0f %8.2f %8.3f   %.4f             %.3f    %s           %.3f              %.3f" % (R, T, s, err, flux, inside, mx, np.log(area)+T))
