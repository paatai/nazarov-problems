# Curated by Paata Ivanisvili
# A line of critical zeros: F0 = sin x sinh y (critical zeros a_j = pi j on y=0; this is the local form of Im T_N), source g = cos(k x) sgn(y) F0.
# Even solution W of Lap W = g with growth <= e^{|y|} and W(a_j)=0:  W = A(y) sin((1+k)x) + B(y) sin((1-k)x).
# Decomposition W = psi F0 - grad F0 . V  with V2(x,0) = cos(kx)/(k(1+k)(2+k)), i.e. displacement ~ 1/(2k) >> cell size, |V2'| <= 1/2.
import numpy as np
def AB(k, y):
    s = np.abs(y); a = 1/(1-(1+k)**2); b = 1/(1-(1-k)**2)
    c = .5*a/(1+k); A = .5*a*np.sinh(s)+c*np.exp(-(1+k)*s)
    B = .5*b*(np.sinh(s)-np.sinh((1-k)*s)/(1-k))+c*np.cosh((1-k)*s)
    return A, B, c
for k in (.5, .1, .01, .001):
    h = 1e-3; y = np.array([.3, .9, 2.0]); x = .7
    W = lambda x, y: AB(k, y)[0]*np.sin((1+k)*x)+AB(k, y)[1]*np.sin((1-k)*x)
    F = lambda x, y: np.sin(x)*np.sinh(y)
    lap = (W(x+h, y)+W(x-h, y)+W(x, y+h)+W(x, y-h)-4*W(x, y))/h**2
    res = np.max(np.abs(lap-np.cos(k*x)*F(x, y))/np.abs(F(x, y)))
    c = AB(k, np.array(0.))[2]; j = np.arange(0, 2000); aj = np.pi*j
    kink = (W(x, h)-W(x, 0))/h   # W even and C^1: derivative at y=0 must vanish
    X = np.linspace(-40/k**.5, 40/k**.5, 4001); Y = np.linspace(-6, 6, 241); XX, YY = np.meshgrid(X, Y, indexing='ij')
    A, B, _ = AB(k, YY); eta = 1.0; r1 = A-c*np.cosh(YY)*eta; r2 = B-c*np.cosh(YY)*eta
    sh = np.where(np.abs(YY) < 1e-12, 1, np.sinh(YY)); V2 = -2*c*np.cos(k*XX); V1 = -np.sin(k*XX)*(r1-r2)/sh; psi = (r1+r2)*np.cos(k*XX)/sh
    V1[np.abs(YY) < 1e-12] = 0; psi[np.abs(YY) < 1e-12] = 0
    err = np.max(np.abs(psi*F(XX, YY)-(np.cos(XX)*np.sinh(YY)*V1+np.sin(XX)*np.cosh(YY)*V2)-W(XX, YY))/np.exp(np.abs(YY)))
    dV = max(np.max(np.abs(np.diff(V1, axis=0)))/(X[1]-X[0]), np.max(np.abs(np.diff(V1, axis=1)))/(Y[1]-Y[0]), np.max(np.abs(np.diff(V2, axis=0)))/(X[1]-X[0]))
    print(f'k={k}: rel. residual Lap W-g {res:.1e}; kink {kink:.1e}; max|W(a_j)| {np.max(np.abs(W(aj,0.))):.1e}; identity error {err:.1e}; '
          f'max|V2|={np.max(np.abs(V2)):.3g}, max|DV|={dV:.3g}, max|psi| (|y|<=6)={np.max(np.abs(psi)):.3g}')
