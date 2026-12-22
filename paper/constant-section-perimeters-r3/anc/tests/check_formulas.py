# Curated by Paata Ivanisvili
"""Floating point checks (no part of the proof), written from the text of the paper only.
1. The formulas (4.5)-(4.7) against the definitions (4.2), (4.3) of G and L, for random (rho,x), random symmetric Q and random functions A.
2. Proposition 4.1 for a smooth star body without further symmetry.
3. The left sides of (6.3) at random points, with the worst function A between the planar bounds."""
import os, numpy as np
from numpy.polynomial import polynomial as Po
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
rows = lambda fn: [l.split() for l in open(os.path.join(HERE, '..', fn)) if l.strip() and l[0] != '#']
C = {}
for a, v in rows('certificate.txt'):
    k, _, j = a.partition('_'); C.setdefault(k, {})[int(j or 0)] = int(v)/2**22
C = {k: np.array([v.get(i, 0.) for i in range(max(v) + 1)]) for k, v in C.items()}
c2 = C['c2'][0]; MJ = [(m, j) for m in (0, 1, 3) for j in (1, 2)]
val = lambda name, y: Po.polyval(np.exp(y) - 1, C[name])                                  # multiplier as a function of y = log rho (complex y allowed)
def ddy(name, y, k=1):                                                                    # k-th derivative with respect to y, exact: (rho d/drho)^k
    p = Po.Polynomial(C[name])(Po.Polynomial([-1., 1.])).coef                             # polynomial in rho
    for _ in range(k): p = np.arange(len(p))*p
    return Po.polyval(np.exp(y), p)
P = lambda X: (X/(1 + X), (X/(1 + X))**2, 1 - (1 + X)**-.5)
w0 = lambda y: .5*(np.exp(y)*(np.exp(y) - 1) - 2*val('F', y)*(np.exp(y) - 1) - val('nud', y)*(np.exp(y) - 1)**2)
u0 = lambda y: w0(y) + 2*val('F', y)*(np.exp(y) - 1) - .5*val('nuq', y)*(np.exp(y) - 1)**2
Phi = lambda y, X: u0(y) + sum(val('phi%d' % (j + 1), y)*P(X)[j] for j in range(3))
Th = lambda y, X: w0(y) + sum(val('th%d' % (j + 1), y)*P(X)[j] for j in range(3))
h_ = 1e-30; cs = lambda f, *z: [np.imag(f(*[t + 1j*h_*(i == k) for i, t in enumerate(z)]))/h_ for k in range(len(z))]      # derivatives by complex steps

def Gsum(y, a, b):                                                                        # the functions under the total derivatives in (4.2)
    s = np.sqrt(1 + a*a)
    return -np.exp(y)*a + val('h1', y)*a*(1/s - 1) + val('h3', y)*a*(s**-3 - 1) + sum(val('h%d%d' % mj, y)*a*s**-mj[0]*b**(2*mj[1]) for mj in MJ)
def G_def(y, a, b, qtt, qnt, qnn, trQ, Qvv, det):                                         # (4.2) with (3.3), (3.4) and the formula for G_F
    r = np.exp(y); s = np.sqrt(1 + a*a); X = a*a + b*b
    E = r*(b*b*(2 + 3*a*a)/s + (1 + b*b)/s**3*qtt - 2*a*b*(1/s + s**-3)*qnt - det/s**3)
    Gy, Ga, Gb = cs(Gsum, y + 0*a, a, b)
    F, F1, F2 = val('F', y), ddy('F', y), ddy('F', y, 2)
    GF = (F2 + 3*F1)*a*a*b*b - F1*a*a - 2*F - 4*F1*a*b*qnt + F1*a*a*qnn + 2*F*((1 + X)*trQ - Qvv) - 2*F*det
    return c2*(r*s - 1) - E + Gy*a + Ga*(1 + a*a - qtt) + Gb*(a*b - qnt) + GF
def L_def(y, v, Q, A, psi, Dop):                                                          # (4.3); Q: 2x2 matrix, v: vector, A: values at the nodes psi
    r = np.exp(y); T = r - 1; X = v@v; tau = np.array([np.cos(psi), np.sin(psi)]); n = np.array([-np.sin(psi), np.cos(psi)])
    trQ, det, Qvv = np.trace(Q), np.linalg.det(Q), v@Q@v
    G = G_def(y, v@tau, v@n, (tau*(Q@tau)).sum(0), (n*(Q@tau)).sum(0), (n*(Q@n)).sum(0), trQ, Qvv, det)
    F = val('F', y); (Fy, FX), (Ty, TX) = cs(Phi, y, X), cs(Th, y, X); f, t = Phi(y, X), Th(y, X)
    return (T*G.mean() + .5*(Dop(G)*A).mean() - F*((2*r - 1)*X - r*(X*trQ - Qvv)) + Fy*X + 2*FX*(X + X*X - Qvv) + f*(2 + X - trQ)
            + (2*t + Ty + 2*(1 + X)*TX)*(X*trQ - Qvv) + t*trQ - 2*(t + X*TX)*det)
def Dop_factory(N):                                                                       # |D| on functions of period pi given at psi_j = (j+1/2) pi/N
    f = np.abs(np.fft.fftfreq(N, 1/N))*2
    return lambda g: np.real(np.fft.ifft(np.fft.fft(g)*f))
def gl(rho, x, psi):                                                                      # (4.5), (4.6) as printed
    y = np.log(rho); T = rho - 1; X = x*x; c, s_ = np.cos(psi), np.sin(psi); a2 = X*c*c; s = np.sqrt(1 + a2)
    ka = {1: c*c/(s*(1 + s)), 3: c*c*(1 + s + s*s)/(s**3*(1 + s))}; F, F1, F2 = val('F', y), ddy('F', y), ddy('F', y, 2)
    g0 = -rho*(s_**2*(2 + 3*a2)/s + 2*c*c) + c2*rho*c*c/(1 + s) + (F2 + 3*F1)*X*s_**2*c*c - F1*c*c
    al = rho*(ka[3] - s_**2/s**3); be = -2*rho*s_*c*(1/s + s**-3) + 4*F1*s_*c; ga = F1*c*c
    for m in (1, 3):
        h, h1 = val('h%d' % m, y), ddy('h%d' % m, y); g0 = g0 - (h1*a2*ka[m] + h*(s*s*ka[m] + m*c*c*s**-m)); al = al + h*(ka[m] + m*c*c*s**(-m - 2))
    for m, j in MJ:
        h, h1 = val('h%d%d' % (m, j), y), ddy('h%d%d' % (m, j), y)
        g0 = g0 + X**(j - 1)*s_**(2*j)*(h1*a2*s**-m + h*(s**(2 - m) + (2*j - m)*a2*s**-m)); al = al - h*X**(j - 1)*s_**(2*j)*(s**-m - m*a2*s**(-m - 2))
        be = be + 2*j*h*X**(j - 1)*s_**(2*j - 1)*c*s**-m
    g = dict(g0=g0, g11=al*c*c - be*s_*c + ga*s_**2, g22=al*s_**2 + be*s_*c + ga*c*c, g12=al*s_*c + .5*be*(c*c - s_**2) - ga*s_*c, gd=-rho*ka[3])
    (Fy, FX), (Ty, TX) = cs(Phi, y, X), cs(Th, y, X); f, t = (Phi(y, X) - u0(y))/X, (Th(y, X) - w0(y))/X
    l = dict(l0=Fy + Phi(y, X) + 2*(1 + X)*FX + 2*f - (2*rho - 1)*F, l11=-2*FX - f + t, l22=(2*T + rho)*F + 2*Th(y, X) + Ty + 2*(1 + X)*TX - f + t, ld=-2*(t + TX))
    return g, l

# ------------------------------------------------------------------ 1
N = 128; psi = (np.arange(N) + .5)*np.pi/N; Dop = Dop_factory(N); worst = 0
for _ in range(200):
    rho, x, om = rng.uniform(.577, 1.211), rng.uniform(.05, 1.7), rng.uniform(0, 6.3); y = np.log(rho); T = rho - 1; X = x*x
    B = rng.normal(size=(2, 2)); Q = B + B.T; A = sum(rng.normal()*np.cos(2*m*psi + rng.uniform(0, 6)) for m in range(6))
    g, l = gl(rho, x, psi); Nn = lambda f: .5*(Dop(f)*A).mean()
    dd, dq = val('nud', y), val('nuq', y); f = {k: T*g['g' + k].mean() + Nn(g['g' + k]) for k in ('0', '11', '22', '12', 'd')}
    L0 = (c2 - dd - dq)*T*T + X*(l['l0'] + f['0']); L2 = dd*T*T + X*(l['ld'] + f['d'])
    L11, L22, L12 = .5*dq*T*T + X*(l['l11'] + f['11']), .5*dq*T*T + X*(l['l22'] + f['22']), X*f['12']
    new = L0 + L11*Q[0, 0] + L22*Q[1, 1] + 2*L12*Q[0, 1] + L2*np.linalg.det(Q)
    worst = max(worst, abs(new - L_def(y, np.array([x, 0.]), Q, A, psi, Dop)))
print('1. (4.7) against (4.2), (4.3): largest difference in 200 random cases %.1e' % worst)

# ------------------------------------------------------------------ 2
A_ = rng.normal(size=(7, 3)); A_ /= np.linalg.norm(A_, axis=1)[:, None]; d_ = np.array([2, 2, 4, 4, 6, 6, 4]); c_ = np.array([.12, -.15, .10, -.12, .08, -.07, .05])*2.2
Y = lambda z: (c_*(z@A_.T)**d_).sum(-1); Y1 = lambda z: (c_*d_*(z@A_.T)**(d_ - 1))@A_
Y2 = lambda z: np.einsum('...j,ja,jb->...ab', c_*d_*(d_ - 1)*(z@A_.T)**(d_ - 2), A_, A_)
nt, nf = 40, 80; zt, wt = np.polynomial.legendre.leggauss(nt); ph = np.arange(nf)*2*np.pi/nf; Z, Ph = np.meshgrid(zt, ph, indexing='ij'); W = (np.repeat(wt[:, None], nf, 1)*2*np.pi/nf).ravel()
sn = np.sqrt(1 - Z**2); U = np.stack([sn*np.cos(Ph), sn*np.sin(Ph), Z], -1).reshape(-1, 3); e1 = np.stack([-np.sin(Ph), np.cos(Ph), 0*Ph], -1).reshape(-1, 3); e2 = np.cross(U, e1)
y = Y(U); rho = np.exp(y); gr = Y1(U); xg = (gr*U).sum(1); H = Y2(U); Hf = lambda p, q: np.einsum('ij,ijk,ik->i', p, H, q) - xg*(p*q).sum(1)
v = np.stack([(gr*e1).sum(1), (gr*e2).sum(1)], 1); HH = np.stack([np.stack([Hf(e1, e1), Hf(e1, e2)], 1), np.stack([Hf(e1, e2), Hf(e2, e2)], 1)], 1); QQ = np.eye(2)[None] + v[:, :, None]*v[:, None, :] - HH
nr = 60; xr, wr = np.polynomial.legendre.leggauss(nr); r = (xr + 1)*np.pi/4; wr = wr*np.pi/4; N = 64; psi = (np.arange(N) + .5)*np.pi/N; Dop = Dop_factory(N)
Ath = np.zeros((len(U), N))
for k in range(N):
    e = np.cos(psi[k])*e1 + np.sin(psi[k])*e2
    for sg in (1, -1): Ath[:, k] += ((np.exp(Y(np.cos(r)[None, :, None]*U[:, None, :] + sg*np.sin(r)[None, :, None]*e[:, None, :])) - rho[:, None])/np.sin(r)*wr).sum(1)
left = sum(W[i]*L_def(y[i], v[i], QQ[i], Ath[i], psi, Dop) for i in range(len(U)))
t = (np.arange(128) + .5)*2*np.pi/128; pt = np.cos(t)[None, :, None]*e1[:, None, :] + np.sin(t)[None, :, None]*e2[:, None, :]; tg = -np.sin(t)[None, :, None]*e1[:, None, :] + np.cos(t)[None, :, None]*e2[:, None, :]
per = (np.exp(Y(pt))*np.sqrt(1 + (Y1(pt)*tg).sum(-1)**2)).sum(1)*2*np.pi/128
Gm = np.clip(U@U.T, -1, 1); w = rho - 1; Pm, Pl = np.ones_like(Gm), Gm.copy(); k_ = (W@w)/(4*np.pi)/(2*np.pi) + 0*w; dk = 0*w; lam = 2*np.pi; chk = (W@w)/(4*np.pi) + 0*w
for l in range(2, 35):
    Pm, Pl = Pl, ((2*l - 1)*Gm*Pl - (l - 1)*Pm)/l
    if l % 2 == 0: lam *= -(l - 1)/l; c = (2*l + 1)/(4*np.pi)*(Pl@(W*w)); k_ += c/lam; dk -= l*(l + 1)*c/lam; chk += c
right = W@(per*(c2*k_ - dk)) - 2*np.pi*c2*(W@k_)
print('2. Proposition 4.1 (rho between %.2f and %.2f, max X = %.2f, truncation error of rho %.0e): %.9f = %.9f' % (rho.min(), rho.max(), (v**2).sum(1).max(), abs(chk - w).max(), left, right))

# ------------------------------------------------------------------ 3
R = np.array([[float(t) for t in q] for q in rows('lower_table.txt')]); MU = np.array([float(q[0]) for q in rows('mu_table.txt')])
gx, gw = np.polynomial.legendre.leggauss(60); M0 = np.sqrt(np.pi**2/4 - 1)
def logD(mu, a): t = (gx + 1)*np.pi/4; z = np.outer(a, (gx + 1)/2); return np.log(2*mu*(np.exp(mu*np.cos(t))*np.cos(t)*gw).sum()*np.pi/4 + 2*(np.sinh(mu*z/np.sqrt(1 + z*z))*gw).sum(1)*a/2)
def xmax(rho):
    if rho <= 1: return np.sqrt(rho**2/.577**2 - 1)
    h = np.sqrt(np.pi**2/4 - rho**2); lo, hi = 0, np.pi/2
    for _ in range(60): m = (lo + hi)/2; lo, hi = (m, hi) if m + np.cos(m) < np.pi/2/h else (lo, m)
    return np.sqrt(rho**2/max(.577, (rho**-2 + (h*np.sin(lo))**-2)**-.5)**2 - 1)
N = 256; psi = (np.arange(N) + .5)*np.pi/N; Dop = Dop_factory(N); om = np.arange(181)*np.pi/180; mins = [9., 9., 9.]; neg = 0
for t in range(4000):
    rho = rng.uniform(.578, M0); x = xmax(rho)*(rng.uniform(.02, 1) if t % 4 else 1); i = np.searchsorted(R[:, 1], rho); T = rho - 1; X = x*x; y = np.log(rho)
    de = np.maximum(MU[i]*np.pi - 2*rho*logD(MU[i], x*np.abs(np.cos(psi))) - R[i, 3] - R[i, 4]*(rho - R[i, 2]), 0); g, l = gl(rho, x, psi); D = {k: Dop(f) for k, f in g.items()}
    S = lambda f: .5*(np.maximum(-f, 0)*de).mean(-1); dd, dq = val('nud', y), val('nuq', y); c, s, sc = np.cos(om)[:, None]**2, np.sin(om)[:, None]**2, np.sin(2*om)[:, None]
    q0 = (c2 - dd - dq)*T*T/X + l['l0'] + T*g['g0'].mean() - S(D['g0']); qd = dd*T*T/X + l['ld'] + T*g['gd'].mean() - S(D['gd'])
    q1 = .5*dq*T*T/X + (c*(l['l11'] + T*g['g11'].mean()) + s*(l['l22'] + T*g['g22'].mean()))[:, 0] - S(c*D['g11'] + s*D['g22'] + sc*D['g12'])
    mins = [min(a, b) for a, b in zip(mins, (q0, q1.min(), qd))]
print('3. left sides of (6.3) at 4000 random points: smallest values %.4f (needed %.4f), %.4f, %.4f (needed 0)' % (mins[0], 2**-9, mins[1], mins[2]))
