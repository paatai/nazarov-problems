"""d = 3. Exact order of the tilt error: ||Z^{inf,(a)} - Z^inf||_2^2 = 2 (E_0 e^{G A} - E_0 e^{G A^(a)}), A^(a) = int v(X_r + a r) dr.
E_0 e^{G A^(a)} = 1 + w'(0), w'' + (G v - |a|^2/4) w = -G v r sinh(|a|r/2)/(|a|r/2), w(0)=0, w'(2R) = -(|a|/2) w(2R)."""
import numpy as np
from scipy.integrate import solve_ivp
R = (3/(4*np.pi))**(1/3); g3 = 8.64168
v = lambda r: 1-0.75*(r/R)+(r/R)**3/16
def M(G, a):
    q = a/2
    f = lambda r, y: [y[1], -(G*v(r)-q*q)*y[0], y[3], -(G*v(r)-q*q)*y[2]-G*v(r)*(np.sinh(q*r)/q if q > 0 else r)]
    y = solve_ivp(f, [0, 2*R], [0, 1, 0, 0], rtol=1e-12, atol=1e-14).y[:, -1]
    return 1-(y[3]+q*y[2])/(y[1]+q*y[0])
for fr in (0.05, 0.3, 0.8):
    G = fr*g3; M0 = M(G, 0.0)
    print(f"G/gamma_3={fr} E e^(GA)={M0:.5f}  2(M0-M_a)/|a|:", '  '.join(f"{a:g}:{2*(M0-M(G,a))/a:.4f}" for a in (1, .3, .1, .03, .01, .003)), ' G/(4 pi)=', round(G/(4*np.pi), 4))
