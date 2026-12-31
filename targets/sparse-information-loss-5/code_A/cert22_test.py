# Curated by Paata Ivanisvili
# End-to-end test of (3.4) of constructor_A4.md for n = m = 2: f = random sums of Gaussians (heat formula, numerical integration in s), V arbitrary;
# I_t is computed from the coordinate-free formula (3.2), without the frame and without the reduction (4.3).
import numpy as np
rng = np.random.default_rng(1)
phi = np.polynomial.Polynomial([1000, 38, 340, -164]); psi = np.polynomial.Polynomial([237, 215, -847, 543]); eta = np.polynomial.Polynomial([0, 382, 269, -360])
def fun(d, pol, P, V):
    """value, gradient (P,V), Hessian of |F|^d pol(P/|F|) by exact formulas"""
    F = np.concatenate([[P], V]); R = np.sqrt(F@F); c = P/R; n1 = len(F); e = np.zeros(n1); e[0] = 1; w = F/R
    f, f1, f2 = pol(c), pol.deriv()(c), pol.deriv(2)(c); dc = (e-c*w)/R
    H_c = (-np.outer(w, e)-np.outer(e, w)+3*c*np.outer(w, w)-c*np.eye(n1))/R**2
    g = R**(d-1)*d*w*f+R**d*f1*dc
    HR = d*R**(d-2)*(np.eye(n1)+(d-2)*np.outer(w, w))
    H = HR*f+R**(d-1)*d*f1*(np.outer(w, dc)+np.outer(dc, w))+R**d*(f2*np.outer(dc, dc)+f1*H_c)
    return R**d*f, g, H
s = np.exp(np.linspace(np.log(1e-3), np.log(1e5), 1500)); ds = s*np.gradient(np.log(s))
def data():
    k = rng.integers(1, 6); Y = rng.normal(size=(k, 2))*10**rng.uniform(-1, 1); v0 = 10**rng.uniform(-3, 1, size=k); a = 10**rng.uniform(-2, 2, size=k); t = 1.0
    sv = s[:, None]+v0[None, :]; r2 = (Y**2).sum(1)[None, :]; G = a/(4*np.pi*sv)*np.exp(-r2/(4*sv)); u = G.sum(1)
    du = np.stack([(G*Y[:, i]/(2*sv)).sum(1) for i in range(2)])                                                    # x = 0
    d2 = np.array([[(G*(Y[:, i]*Y[:, j]/(4*sv**2)-(i == j)/(2*sv))).sum(1) for j in range(2)] for i in range(2)])
    g = s**-0.5*np.exp(-t*t/(4*s)); kk = t/2*s**-1.5*np.exp(-t*t/(4*s)); I = lambda f: (f*ds).sum(-1)
    P = I(kk*u*u); Pt = I(kk*(1/t-t/(2*s))*u*u); gP = np.array([I(kk*2*u*du[i]) for i in range(2)])
    D = -np.array([[I(g*(2*du[i]*du[j]+2*u*d2[i, j])) for j in range(2)] for i in range(2)]); Q = 2*I(g*(du**2).sum(0)); S = 2*I(kk*(du**2).sum(0))
    return t, P, Pt, gP, D, Q, S
worst = 1e9; tr = 0
for it in range(3000):
    t, P, Pt, gP, D, Q, S = data(); tr = max(tr, abs(Pt+np.trace(D)+Q)*t/P)
    th = rng.uniform(0, np.pi/2); an = rng.uniform(0, 2*np.pi); V = P*np.tan(th)*np.array([np.cos(an), np.sin(an)])
    f, g, H = fun(0.5, phi, P, V); y, gy, _ = fun(-1.5, psi, P, V); h, gh, _ = fun(-0.5, eta, P, V); dv = np.trace(D)
    gPsi = gy[0]*gP+D@gy[1:]
    I = g[0]*Q-h*(Q-t*S)-t*Q*(gh[0]*Pt+gh[1:]@gP)+t*(H[0, 0]*(gP@gP-Pt*dv)+(H[1:, 1:]*(np.outer(gP, gP)-Pt*D)).sum()+H[0, 1:]@(D@gP-dv*gP)-y*(dv**2-(D**2).sum())-gPsi@(V*dv-D@V))
    R = np.sqrt(P*P+V@V); ref = R**-0.5*Q+t*R**-1.5*(Pt**2+gP@gP+(D**2).sum()); worst = min(worst, I/ref)
print('trace relation %.1e, minimum of I_t/(|F|^(-1/2)Q+t|F|^(-3/2)|DF|^2) over 3000 samples: %.4g' % (tr, worst))
