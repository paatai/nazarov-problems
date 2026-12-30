# Curated by Paata Ivanisvili
# Theorem E: (c) reduced energy under a change of the welding, (d) first variation under motions. Direct quadrature.
import numpy as np
# (c): Q = f(unit disc), f(y) = y + 0.3 y^2 + 0.05i y^3, atom m at x_j = f(0), other charges beta outside of Q.
f = lambda y: y+0.3*y**2+0.05j*y**3
df = lambda y: 1+0.6*y+0.15j*y**2
m = 0.8; beta = [(2+1j, 0.7), (-1.5+0.1j, 1.1), (0.4-1.9j, 0.35)]
n = 512; th = 2*np.pi*np.arange(n)/n; a = np.exp(1j*th); fa = f(a)
quot = np.empty((n, n), complex)
A, B = np.meshgrid(a, a, indexing='ij'); FA, FB = np.meshgrid(fa, fa, indexing='ij')
with np.errstate(all='ignore'): quot = (FA-FB)/(A-B)
quot[np.arange(n), np.arange(n)] = df(a)
logq = np.log(np.abs(quot))
def D(y0):
    x = f(y0); xj = f(0)
    rho = m*(1-(1-abs(y0)**2)/np.abs(a-y0)**2)              # density of eta_x with respect to dtheta/2pi (parameter circle)
    rk = np.fft.fft(rho)/n; k = np.fft.fftfreq(n, 1/n)
    self_ = -np.sum(np.abs(rk[1:])**2/(2*np.abs(k[1:]))) + rho @ logq @ rho/n**2
    P = sum(q*np.log(np.abs(fa-w)) for w, q in beta)
    lin = 2*np.mean(P*rho)
    atom = 2*m*(sum(q*np.log(abs(x-w)) for w, q in beta)+np.mean(np.log(np.abs(x-fa))*rho)-sum(q*np.log(abs(xj-w)) for w, q in beta))
    r = lambda y: abs(df(y))*(1-abs(y)**2)
    return atom+lin+self_, -m**2*np.log(r(y0)/r(0))
for y0 in (0.4+0.2j, -0.5j, 0.05):
    d, g = D(y0); print("(c) y0 =", y0, " energy difference %.12f   -m^2 log(r(x)/r(x_j)) %.12f" % (d, g))

# (d): one atom, two intervals (as in balance_check.py), motion h with h real or complex; derivative of E by differences.
N = 300; t, wt = np.polynomial.legendre.leggauss(N); t = (t+1)*np.pi/4; wt = wt*np.pi/4
def nodes(x, a1, b1, a2, b2):
    T, G, I = [], [], []
    for i, (p, b, p_, b_) in enumerate(((a1, b1, a2, b2), (a2, b2, a1, b1))):
        s = p+(b-p)*np.sin(t)**2; g = np.tan(t)*np.sqrt((s-p_)/(s-b_))/(np.pi*np.abs(s-x))
        T.append(s); G.append(g*wt*abs(b-p)*2*np.sin(t)*np.cos(t))
    return np.concatenate(T), np.concatenate(G)
x, a1, b1, a2, b2 = 0.1, 0.7, 2, -1, -1.6
s, q = nodes(x, a1, b1, a2, b2); m1 = np.sqrt((x-a1)*(x-a2)/((x-b1)*(x-b2)))
h = lambda z: (0.3+0.4j)*np.exp(-(z-0.5)**2)+0.2*z*np.exp(-z**2/4)        # entire on the real line; smooth, decays
pts = np.concatenate([[x], s]).astype(complex); mass = np.concatenate([[m1], q]); hh = h(pts)
Z, W = np.meshgrid(pts, pts, indexing='ij'); H1, H2 = np.meshgrid(hh, hh, indexing='ij')
with np.errstate(all='ignore'): G = (H1-H2)/(Z-W)
eps = 1e-6; dh = (h(pts+eps)-h(pts-eps))/(2*eps)
G[np.arange(len(pts)), np.arange(len(pts))] = dh; G[0, 0] = 0             # the diagonal belongs to the density, not to the atom
der = (mass @ G @ mass).real
c = m1/2*(1/(x-a1)-1/(x-b1)+1/(x-a2)-1/(x-b2))
F2 = lambda z, skip: np.prod([1/(z-w) for w in (b1, b2) if w != skip])*(z-a1)*(z-a2)/(z-x)**2
rhs = (2*m1*c*h(np.array(x))+sum(F2(b, b)*h(np.array(b)) for b in (b1, b2))).real
print("(d) double integral %.10f   sum 2 m c h(x) + sum r_a h(a) %.10f" % (der, rhs))
