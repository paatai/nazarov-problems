# Curated by Paata Ivanisvili
# Paper audit 1. Section 5.2: the model P_lambda(w) = e^w (1+2 e^{3w} cos(r w + i lambda)), r = 2^{-1/10}.
# (1) Lemma 5.2: x_s, x_b, nu, y'(0) and the inequalities (5.2), (5.3) on a grid.
# (2) Lemma 5.3: ascending curves of log|P_lambda| - (Im w)^2/g^2: height of the inner separatrix, side and point of exit, time against (1/6)log(1/|y-y~|).
#     The heights y~ for |lambda| = lambda_0 lie OUTSIDE |y| <= lambda_0/4, and the exit point of the ascending separatrix is needed for them, too.
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
r = 2**-.1
u0 = lambda x: 1+2*np.exp(3*x)*np.cos(r*x); u1 = lambda x: 1+np.exp(3*x)*(8*np.cos(r*x)-2*r*np.sin(r*x))
xs = brentq(u1, 1.3, np.pi/2/r); xb = brentq(u0, np.pi/2/r, np.pi/r-1e-9); b0 = np.exp(3*xs)*np.cos(r*xs)
nu = (7+(32+2*r*r)*b0)/(1+2*b0); yp = -(1+8*b0)/(r*(1+2*b0))
print("(1) x_s = %.5f (> 1.32), x_b = %.5f, nu = %.4f in [7,17], y'(0) = %.4f in [%.4f,%.4f]" % (xs, xb, nu, yp, -4/r, -1/r))
P = lambda w, l: np.exp(w)*(1+2*np.exp(3*w)*np.cos(r*w+1j*l))
dP = lambda w, l: np.exp(w)*(1+2*np.exp(3*w)*(4*np.cos(r*w+1j*l)-r*np.sin(r*w+1j*l)))
x, y = np.meshgrid(np.linspace(xs, xs+30, 1201), np.concatenate([np.linspace(1e-4, 2, 800), np.linspace(2, 40, 400)]))
w = x+1j*y; D = 2*np.cos(r*w)+np.exp(-3*w); q = 4-(2*r*np.sin(r*w)+3*np.exp(-3*w))/D
print("    min of |.|^2 V_y/(sh ch) = %.3f (paper: >= 2.9);  min V_y/tanh(ry) = %.3f (>= 0.7)" % ((abs(D)**2*(-q.imag)/(np.sinh(r*y)*np.cosh(r*y))).min(), (-q.imag/np.tanh(r*y)).min()))
y1 = np.concatenate([np.linspace(1e-3, 3, 3000), np.linspace(3, 60, 3000)]); w = xs+1j*y1; D = 2*np.cos(r*w)+np.exp(-3*w); q = 4-(2*r*np.sin(r*w)+3*np.exp(-3*w))/D
print("    min of Q/sh^2 on x = x_s: %.3f (paper: >= 14)" % (abs(D)**2*q.real/np.sinh(r*y1)**2).min())
g = 60.; l0 = .009; X1 = 5.; Y1 = 3.
def field(t, z, l, sgn=1):
    w = z[0]+1j*z[1]; v = dP(w, l)/P(w, l); return [sgn*v.real, sgn*(-v.imag-2*z[1]/g**2)]
def saddle(l):
    z = np.array([xs, 0.])
    for _ in range(60):
        F = np.array(field(0, z, l)); h = 1e-6; J = np.array([(np.array(field(0, z+h*e, l))-np.array(field(0, z-h*e, l)))/2/h for e in np.eye(2)]).T; z = z-np.linalg.solve(J, F)
    return z, J
top = lambda t, z, *a: abs(z[1])-Y1
top.terminal = True
left = lambda t, z, *a: z[0]+X1
left.terminal = True
print("(2) lambda      y~ (inner separatrix at Re w = -X1)   -y~/lambda   exit of the ascending separatrices (upper, lower)")
for l in (-l0, -l0/2, 0, l0/2, l0):
    s, J = saddle(l); ev, V = np.linalg.eigh((J+J.T)/2); stab = V[:, 0]; unst = V[:, 1]
    d = stab if stab[0] < 0 else -stab
    S = solve_ivp(field, (0, 60), s+1e-6*d, args=(l, -1), events=left, rtol=1e-11, atol=1e-13); yt = S.y[1, -1]
    ex = []
    for sg in (1, -1):
        e = unst*np.sign(unst[1])*sg; T = solve_ivp(field, (0, 80), s+1e-6*e, args=(l,), events=top, rtol=1e-11, atol=1e-13); ex.append(T.y[:, -1])
    print("   %+.4f   %+.6f   %s   Re = %.3f (Im %+.1f), Re = %.3f (Im %+.1f)" % (l, yt, "%.3f" % (-yt/l) if l else "  -  ", ex[0][0], ex[0][1], ex[1][0], ex[1][1]))
    if abs(yt) <= l0/4 or True:
        rows = []
        for dist in (1e-2, 1e-4, 1e-6, 1e-8):
            for sg in (1, -1):
                T = solve_ivp(field, (0, 80), [-X1, yt+sg*dist], args=(l,), events=top, rtol=1e-12, atol=1e-14); z = T.y[:, -1]
                assert np.sign(z[1]) == sg and xs-.1 <= z[0]; rows.append(T.t[-1]-np.log(1/dist)/6)
        print("        time in the box minus (1/6) log(1/|y-y~|): between %.2f and %.2f" % (min(rows), max(rows)))
