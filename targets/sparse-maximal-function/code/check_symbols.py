# Curated by Paata Ivanisvili
# Illustration, NOT used in the proof.  Section 3, (S2)/(S3): with zeta = xi+eta, S = |xi|+|eta|+|zeta|,
#   m = (symbol of D) - (symbol of D^flat) vanishes on the lines xi=0, eta=0, zeta=0; |m| S^3/|xi eta zeta| stays bounded.
import numpy as np
a = 2**-.5
def symbols(xi, et):
    ze = xi+et; S = abs(xi)+abs(et)+abs(ze)
    D = -1j*(ze+xi)/np.sqrt(xi**2+ze**2)
    Pfg = 2*(et*ze+abs(et*ze))/S**2; Pgf = 2*(xi*ze+abs(xi*ze))/S**2; bp = 2*(-xi*et+abs(xi*et))*(-1j*np.sign(et))/S**2
    Df = -1j*np.sign(ze)*(Pfg+2*a*Pgf)-bp
    return D, Df, S, ze
t = np.linspace(0, 2*np.pi, 200001)[1:]+1e-7; xi, et = np.cos(t), np.sin(t)
D, Df, S, ze = symbols(xi, et); m = D-Df
print('max |m| = %.4f,  max |m| S^3/|xi eta zeta| = %.4f' % (abs(m).max(), np.max(abs(m)*S**3/abs(xi*et*ze))))
e = 1e-9; w = 0
for x, y in ((e, 1), (e, -1), (-e, 1), (-e, -1), (1, e), (1, -e), (-1, e), (-1, -e), (1, -1+e), (1, -1-e), (-1, 1+e), (-1, 1-e)):
    D, Df, S, ze = symbols(np.array([float(x)]), np.array([float(y)])); w = max(w, abs(D-Df)[0])
print('largest |m| at distance 1e-9 from the three lines: %.1e' % w)
